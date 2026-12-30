#!/usr/bin/env python3
"""Validate WorkBuddy Open Platform asset packages (Skill / Expert / Connector).

Usage:
    python scripts/validate_package.py <package-dir> [--type auto|skill|expert|connector] [--zip out.zip]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import struct
import sys
import zipfile
from pathlib import Path

CATEGORIES = {
    "01-ProductDesign", "02-Engineering", "03-GameSpatial", "04-DataAI",
    "05-MarketingGrowth", "06-ContentCreative", "07-SalesCommerce",
    "08-FinanceInvestment", "09-OperationsHR", "10-ProjectQuality",
    "11-SecurityCompliance", "12-IndustryConsultant", "13-TencentZone",
    "14-WorldWise", "15-Education",
}

SKILL_FIELDS = [
    "name", "display_name", "display_name_en", "description",
    "description_zh", "description_en", "version", "author",
]

EXPERT_FIELDS = [
    "name", "expertType", "version", "description", "author", "agents",
    "agentName", "displayName", "profession", "displayDescription",
    "avatar", "categoryId", "defaultInitPrompt", "plugin", "tags", "quickPrompts",
]

CONNECTOR_FIELDS = [
    "name", "name_en", "description", "description_zh", "description_en",
    "source", "examples_zh", "examples_en",
]

SECRET_PATTERNS = [
    re.compile(r"(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})"),
    re.compile(r"(?:api[_-]?key|access[_-]?token|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}", re.I),
]

TEXT_EXT = {".md", ".json", ".py", ".js", ".ts", ".sh", ".yaml", ".yml", ".txt", ".svg"}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def print(self, name: str) -> None:
        print(f"== {name} ==")
        for w in self.warnings:
            print(f"  [WARN] {w}")
        for e in self.errors:
            print(f"  [FAIL] {e}")
        if not self.errors:
            print("  [PASS] 校验通过")
        print()


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    result: dict[str, str] = {}
    current_key: str | None = None
    for line in parts[1].strip().splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if m:
            current_key = m.group(1)
            result[current_key] = m.group(2).strip().strip('"').strip("'")
        elif current_key and line.strip().startswith("- "):
            result[current_key] += "\n" + line.strip()
    return result


def detect_type(root: Path) -> str:
    if (root / "SKILL.md").is_file():
        return "skill"
    if (root / ".codebuddy-plugin" / "plugin.json").is_file():
        return "expert"
    if (root / "connector-meta.json").is_file():
        return "connector"
    return "unknown"


def scan_secrets(root: Path, rep: Report) -> None:
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_EXT:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except Exception:
            continue
        clean = re.sub(r"\$\{[A-Za-z0-9_]+\}", "", text)
        for pat in SECRET_PATTERNS:
            if pat.search(clean):
                rep.error(f"疑似硬编码密钥: {path.relative_to(root)}")


def check_skill(root: Path, rep: Report) -> None:
    skill_md = root / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    for key in SKILL_FIELDS:
        if not fm.get(key):
            rep.error(f"SKILL.md frontmatter 缺少必填字段: {key}")
    if fm.get("name") and fm["name"] != root.name:
        rep.error(f"SKILL.md name ({fm['name']}) 与目录名 ({root.name}) 不一致")
    for ref in re.findall(r"@((?:references|scripts|templates)/[A-Za-z0-9_./-]+)", text):
        if not (root / ref).exists():
            rep.error(f"引用的资源不存在: @{ref}")
    if "[TODO" in text:
        rep.error("SKILL.md 仍包含 [TODO] 占位")


def png_size(path: Path) -> tuple[int, int] | None:
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n" or len(data) < 24:
        return None
    return struct.unpack(">II", data[16:24])


def check_expert(root: Path, rep: Report) -> None:
    meta_path = root / ".codebuddy-plugin" / "plugin.json"
    try:
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
    except Exception as exc:
        rep.error(f"plugin.json 解析失败: {exc}")
        return
    for key in EXPERT_FIELDS:
        if key not in meta or meta[key] in (None, "", []):
            rep.error(f"plugin.json 缺少必填字段: {key}")
    if meta.get("categoryId") and meta["categoryId"] not in CATEGORIES:
        rep.error(f"categoryId 无效: {meta['categoryId']}")
    zh_desc = (meta.get("displayDescription") or {}).get("zh", "")
    if not (40 <= len(zh_desc) <= 50):
        rep.error(f"displayDescription.zh 须 40-50 字，当前 {len(zh_desc)} 字")
    if len(meta.get("tags") or []) != 3:
        rep.error("tags 必须固定 3 个")
    prompts = meta.get("quickPrompts") or []
    if len(prompts) != 3:
        rep.error("quickPrompts 必须固定 3 条")
    init = meta.get("defaultInitPrompt") or {}
    if prompts and (init.get("zh") != prompts[0].get("zh") or init.get("en") != prompts[0].get("en")):
        rep.error("defaultInitPrompt 必须与 quickPrompts[0] 完全一致")
    if meta.get("plugin") and meta["plugin"] != meta.get("name"):
        rep.error("plugin 字段必须与 name 一致")
    avatar_rel = meta.get("avatar")
    if avatar_rel:
        avatar = root / avatar_rel
        if not avatar.is_file():
            rep.error(f"头像文件不存在: {avatar_rel}")
        else:
            if avatar.stat().st_size > 500 * 1024:
                rep.error("头像超过 500KB")
            if avatar.suffix.lower() == ".png":
                size = png_size(avatar)
                if size != (512, 512):
                    rep.error(f"PNG 头像须为 512x512，当前 {size}")
    for agent_rel in meta.get("agents") or []:
        agent_path = root / agent_rel
        if not agent_path.is_file():
            rep.error(f"Agent 文件不存在: {agent_rel}")
            continue
        fm = parse_frontmatter(agent_path.read_text(encoding="utf-8"))
        for key in ("name", "description", "displayName", "profession"):
            if key not in fm:
                rep.error(f"{agent_rel} frontmatter 缺少必填字段: {key}")
        if "tools" in fm:
            rep.error(f"{agent_rel} 不可自行声明 tools，工具权限由系统统一分配")


def check_connector(root: Path, rep: Report) -> None:
    try:
        meta = json.loads((root / "connector-meta.json").read_text(encoding="utf-8"))
    except Exception as exc:
        rep.error(f"connector-meta.json 解析失败: {exc}")
        return
    for key in CONNECTOR_FIELDS:
        if key not in meta or meta[key] in (None, "", []):
            rep.error(f"connector-meta.json 缺少必填字段: {key}")
    source = meta.get("source", "")
    if source and not re.fullmatch(r"[a-z0-9-]+", source):
        rep.error(f"source 须为小写字母/数字/连字符: {source}")
    for key in ("examples_zh", "examples_en"):
        items = meta.get(key) or []
        if not (2 <= len(items) <= 5):
            rep.error(f"{key} 建议 2-5 条，当前 {len(items)} 条")
    has_mcp = (root / "mcp.json").is_file()
    has_cli = (root / "cli.json").is_file()
    if has_mcp == has_cli:
        rep.error("mcp.json 与 cli.json 必须且只能存在一个")
    if meta.get("type") == "cli" and not has_cli:
        rep.error("type 为 cli 时必须提供 cli.json")
    if has_mcp:
        try:
            mcp = json.loads((root / "mcp.json").read_text(encoding="utf-8"))
            servers = mcp.get("mcpServers") or {}
            if len(servers) != 1:
                rep.error(f"mcpServers 只能配置一个 Server，当前 {len(servers)} 个")
            cfg = next(iter(servers.values()), {})
            if cfg.get("type") in ("sse", "streamableHttp") and not str(cfg.get("url", "")).startswith("https://"):
                rep.error("远程 MCP 地址必须使用 HTTPS")
        except Exception as exc:
            rep.error(f"mcp.json 解析失败: {exc}")
    if not ((root / "icon.svg").is_file() or (root / "icon.png").is_file()):
        rep.error("缺少 icon.svg 或 icon.png")
    skills = list((root / "skills").glob("*/SKILL.md")) if (root / "skills").is_dir() else []
    if not skills:
        rep.warn("未提供 skills/*/SKILL.md（MCP 方案可选，CLI 方案强烈推荐）")
    auth_mode = meta.get("auth_mode")
    if auth_mode == "token":
        schema_path = root / "token-schema.json"
        if not schema_path.is_file():
            rep.error("auth_mode 为 token 时必须提供 token-schema.json")
        else:
            try:
                schema = json.loads(schema_path.read_text(encoding="utf-8"))
                for key in ("title", "description", "fields"):
                    if key not in schema:
                        rep.error(f"token-schema.json 缺少必填字段: {key}")
                keys = {f.get("key") for f in schema.get("fields") or []}
                if has_mcp:
                    raw = (root / "mcp.json").read_text(encoding="utf-8")
                    for var in set(re.findall(r"\$\{([A-Za-z0-9_]+)\}", raw)):
                        if var not in keys:
                            rep.error(f"mcp.json 中的 ${{{var}}} 未在 token-schema.json 声明")
            except Exception as exc:
                rep.error(f"token-schema.json 解析失败: {exc}")
        ver = str(meta.get("minWorkbuddyVersion") or "0.0.0")
        nums = [int(x) for x in ver.split(".")[:3] if x.isdigit()]
        if len(nums) == 3 and tuple(nums) < (4, 23, 0):
            rep.error("token 模式需声明 minWorkbuddyVersion >= 4.23.0")
    if auth_mode == "server-side" and not meta.get("server_auth"):
        rep.error("auth_mode 为 server-side 时必须在 connector-meta.json 提供 server_auth")


def make_zip(root: Path, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in root.rglob("*"):
            if path.is_file():
                zf.write(path, Path(root.name) / path.relative_to(root))
    print(f"已打包: {out} ({out.stat().st_size} bytes)")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("package_dir")
    parser.add_argument("--type", choices=["auto", "skill", "expert", "connector"], default="auto")
    parser.add_argument("--zip", help="输出 zip 路径")
    args = parser.parse_args()

    root = Path(args.package_dir).resolve()
    if not root.is_dir():
        print(f"目录不存在: {root}")
        return 2
    kind = detect_type(root) if args.type == "auto" else args.type
    rep = Report()
    scan_secrets(root, rep)
    if kind == "skill":
        check_skill(root, rep)
    elif kind == "expert":
        check_expert(root, rep)
    elif kind == "connector":
        check_connector(root, rep)
    else:
        rep.error("无法识别资产类型：需存在 SKILL.md / .codebuddy-plugin/plugin.json / connector-meta.json")
    rep.print(f"{root.name} [{kind}]")
    if args.zip and not rep.errors:
        make_zip(root, Path(args.zip))
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
