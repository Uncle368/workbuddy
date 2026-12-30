# Skill 包规范

来源：https://open.workbuddy.cn/docs/skill

## 市场展示

- 入口：WorkBuddy 左侧菜单「专家·技能·连接器」→「技能」→ 技能市场
- 用户点击技能右上角「+」安装，随后可在对话中调用
- 创建入口：市场右上角「添加技能」→「创建技能」，进入对话补全提示词；也支持在开放平台提交 zip 包

## 基础结构

```
{skill-name}/
├── SKILL.md              # 技能定义（必须）
├── references/           # 参考资料（可选）
│   ├── api-spec.md
│   └── examples.md
├── scripts/              # 可执行脚本（可选）
│   ├── fetch-data.js
│   └── transform.py
└── templates/            # 模板文件（可选）
    └── report.sh
```

- `references/`：补充知识文档，AI 执行技能时读取作为上下文；在 SKILL.md 中用 `@references/xxx.md` 引用
- `scripts/`：AI 通过 Bash 工具执行的脚本，在 SKILL.md 中声明调用命令与参数
- `templates/`：可复用的模板脚本或配置文件

## SKILL.md 格式

YAML frontmatter + Markdown 正文：

```markdown
---
name: your-skill-name
display_name: 展示名称
display_name_en: English Display Name
description: 一句话描述技能能力，写清用途和触发词
description_zh: 简短中文介绍
description_en: A Brief English Introduction
examples_zh:
- "案例 1"
- "案例 2"
- "案例 3"
examples_en:
- "example 1"
- "example 2"
- "example 3"
version: 1.0.0
author: "合作方名称"
---

# 技能指令正文

当用户需要做 XX 时，按以下步骤执行：
1. ...
2. ...
3. ...
```

## Frontmatter 字段表

| 字段 | 必填 | 说明 |
|---|---|---|
| `name` | 是 | 技能标识，建议 kebab-case，与目录名一致 |
| `display_name` | 是 | 市场上展示的中文名称 |
| `display_name_en` | 是 | 切英文版时的展示名称 |
| `description` | 是 | 写清用途和触发词 |
| `description_zh` | 是 | 简短中文介绍，展示在详情页 |
| `description_en` | 是 | 简短英文介绍，展示在详情页 |
| `allowed-tools` | 否 | 工具白名单（逗号分隔） |
| `version` | 是 | 语义化版本号，如 `1.0.0` |
| `examples_zh` | 否 | 中文使用案例，展示在详情页「试试这样用」 |
| `examples_en` | 否 | 英文使用案例，展示在详情页「试试这样用」 |
| `author` | 是 | 合作方名称 / 开发者名称 |

## 解析失败常见原因

1. 压缩包根目录直接是 `SKILL.md`，缺少 `{skill-name}/` 这一层目录
2. frontmatter 缺少必填字段，或 YAML 缩进/引号不合法
3. `@references/xxx.md` 引用了不存在的文件
4. 文件名或目录包含不兼容字符；建议仅用小写字母、数字和连字符
5. 包内混入密钥或无关大文件

仍无法确定时，邮件联系 openworkbuddy@tencent.com，或扫描开放平台首页下方二维码加入社群。
