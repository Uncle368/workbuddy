# 连接器包规范

来源：https://open.workbuddy.cn/docs/connector

## 接入方案二选一

一个 Connector 只能选择一种，不可混合：

| 维度 | MCP + Skill（推荐） | CLI + Skill |
|---|---|---|
| 适用场景 | 接入 API 服务、私有工具 | 接入已有 CLI 工具 |
| 连接方式 | MCP 协议（HTTP / SSE / stdio） | 命令行执行 |
| 认证管理 | 无需认证 / `token` 表单 / `server-side` OAuth | WorkBuddy 调度 `auth`/`status`/`unAuth`，CLI 自行持久化凭证 |
| Skill 必要性 | 可选（MCP 自带工具描述） | 强烈推荐（CLI 无标准描述） |

## 包结构

```
your-connector/
├── connector-meta.json
├── mcp.json 或 cli.json
├── token-schema.json        # 仅 auth_mode: "token" 时需要
├── icon.svg 或 icon.png
└── skills/
    └── {skill-name}/
        └── SKILL.md
```

## connector-meta.json 关键字段

```json
{
  "name": "QQ邮箱",
  "name_zh": "QQ邮箱",
  "name_en": "QQ Mail",
  "description": "Send, search, and organize your QQ Mail inbox.",
  "description_zh": "收发、搜索和整理 QQ 邮件。",
  "description_en": "Send, search, and organize your QQ Mail inbox.",
  "source": "qq-mail",
  "type": "mcp",
  "auth_mode": "token",
  "version": "1.0.0",
  "minWorkbuddyVersion": "4.23.0",
  "examples_zh": ["找出最近两周来自 hr@company.com 的所有邮件"],
  "examples_en": ["Find all emails from hr@company.com in the last two weeks"]
}
```

| 字段 | 必填 | 规范 |
|---|---|---|
| `source` | 是 | 全局唯一标识，仅小写字母、数字、连字符（kebab-case） |
| `name` | 是 | 建议 2–20 字符；`name_zh` 可选优先展示，`name_en` 必填 |
| `description` / `_zh` / `_en` | 是 | 建议 20–100 字符，说明核心功能 |
| `examples_zh` / `_en` | 是 | 各 2–5 条使用示例 |
| `type` | CLI 方案必填 | `"mcp"`（默认）或 `"cli"` |
| `auth_mode` | 可选 | 省略＝无需认证 / `"token"` / `"server-side"`，一个连接器只能选一种 |
| `minWorkbuddyVersion` | 条件 | 用到带版本标记字段时必须声明，取所涉特性的最高版本 |

## mcp.json 要点

- `mcpServers` 中**只能配置一个 Server**（系统只读取第一个），多个服务请拆成多个连接器
- 远程地址须 HTTPS，`type` 为 `sse` 或 `streamableHttp`
- stdio 用 `command` / `args` / `env`；`runtime.type` 目前仅支持 `"node"`（v5.0.0+），可配 `npmRegistry`
- 凭证注入统一用 `${VAR_NAME}` 占位：stdio 写在 `env`，HTTP 写在 `headers` 或 `url`

## 认证方式

| 方式 | 适用 | 要求 |
|---|---|---|
| 省略 `auth_mode` | 公开只读服务 | 无需凭证 |
| `"token"` | 静态 API Key / Access Token | 提供 `token-schema.json`（含 `title`、`description`、`fields`；敏感字段 `type: "password"` 并配 `docUrl`），`minWorkbuddyVersion` ≥ `4.23.0` |
| `"server-side"` | 有 OAuth 的服务 | 在 `connector-meta.json` 填 `server_auth`，服务端加白 `WorkBuddy Connector` / `CodeBuddy` 及 5 条约定域名，支持动态注册 |

## 常用字段最低版本速查

| 特性 | 最低客户端版本 |
|---|---|
| `type: "cli"`、`auth_mode: "server-side"`、基础字段 | ≤ 4.20.0 |
| `CliConfig.runtime` / `env`、`authWaitForExit` | 4.22.0 |
| `minWorkbuddyVersion` / `maxWorkbuddyVersion` | 4.22.12 |
| `mcpServers[].cwd` / `disabledTools` | 4.22.15 |
| `auth_mode: "token"` + `token-schema.json` | 4.23.0 |
| `name_zh` / `name_en`、`examples_zh` / `examples_en`、`server_auth` | 4.24.0 |
| `CliConfig.authDeviceFlow`、`runtime.type: "python"`、`mcpServers[].runtime` | 5.0.0 |
| `name_map` / `description_map` | 5.2.0 |

## 提交检查清单

- `source` 为 kebab-case 且全局唯一；中英文描述与示例齐全；图标清晰
- 包内**无任何真实 Token / 密钥 / 证书**
- MCP Server 稳定可访问；`mcp.json` 仅一个 Server；远程地址 HTTPS
- token 模式：每个 `${VAR}` 对应 `token-schema.json` 的 `fields[].key`，已用真实凭证验证连接与工具调用
- OAuth 模式：服务端加白与动态注册端点已完成
- CLI 模式：支持 macOS 与 Linux；`init`/`auth`/`unAuth`/`status` 全平台测试通过；`auth` 10 秒内输出完整 `https://` URL；`status` 10 秒内返回且 exit code 0 表示已认证
- 审核通过后转为「待发布」，**需手动点击发布**才上架市场；更新时递增 `version` 重新提交
