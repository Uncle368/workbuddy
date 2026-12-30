# 专家 / 专家团包规范

来源：https://open.workbuddy.cn/docs/expert

## 基础结构

```
my-expert/
├── .codebuddy-plugin/
│   └── plugin.json
├── avatars/
│   └── expert.png
├── agents/
│   └── my-expert.md
└── README.md
```

## plugin.json 必填与硬约束

| 字段 | 说明 |
|---|---|
| `name` | 专家唯一标识，小写字母 + 连字符 |
| `expertType` | `"agent"` 或 `"team"` |
| `version` | 语义化版本，如 `1.0.0` |
| `description` | 英文简短描述 |
| `author` | `{ "name": "...", "email": "..." }` |
| `agents` | Agent 文件路径列表，如 `["./agents/my-expert.md"]` |
| `agentName` | 主 Agent 名，对应 `agents/` 下文件名（不含 `.md`） |
| `displayName` / `profession` | `{ "en": "...", "zh": "..." }` |
| `displayDescription` | 中英双语，**中文严格 40–50 字** |
| `avatar` | 相对路径，如 `avatars/expert.png` |
| `categoryId` | 行业分类 ID，见下表 |
| `defaultInitPrompt` | `{ "zh": "...", "en": "..." }`，**必须与 `quickPrompts` 第一条一致** |
| `plugin` | 与 `name` 一致 |
| `tags` | **固定 3 个** `{ "en", "zh" }` 标签 |
| `quickPrompts` | **固定 3 条** `{ "en", "zh" }` 推荐提问 |

`team` 类型另需 `teamInfo`: `{ "leadAgent": "主理人", "memberAgents": ["成员A", "..."] }`。

## Agent 定义文件

`agents/*.md` 使用 YAML frontmatter + 系统提示词正文。frontmatter 必填 `name`（与文件名一致）、`description`（英文）、`displayName`（en/zh）、`profession`（en/zh）；可选 `maxTurns`（默认 50）、`skills`。

**开发者不可自行添加 `tools`**：工具权限由系统统一分配（Read / Write / Grep / Glob / Bash / WebSearch / WebFetch / AgentTool / SendMessage）。

## 头像规范

PNG（推荐）或 JPG，512×512 px 正方形，单张 ≤ 500KB，统一漫画/插画风格，专业自然，符合角色定位且不含违规内容，放 `avatars/` 下。

## 行业分类 categoryId

`01-ProductDesign` 产品设计 · `02-Engineering` 技术工程 · `03-GameSpatial` 游戏空间 · `04-DataAI` 数据智能 · `05-MarketingGrowth` 营销增长 · `06-ContentCreative` 内容创意 · `07-SalesCommerce` 销售商务 · `08-FinanceInvestment` 金融投资 · `09-OperationsHR` 运营人力 · `10-ProjectQuality` 项目质量 · `11-SecurityCompliance` 法务安全 · `12-IndustryConsultant` 行业顾问 · `13-TencentZone` 腾讯专家（限腾讯内部） · `14-WorldWise` 全球发展 · `15-Education` 教育学习

## 可选依赖声明

仅当专家必须调用外部 MCP 或连接器时，在 `plugin.json` 声明 `dependencies`：

```json
{
  "dependencies": {
    "mcpServers": "./.mcp.json",
    "connectors": ["tencent-docs", "feishu"]
  }
}
```

`connectors` 数组元素可写成字符串数组表示候选组（任选其一）。MCP 服务器可在 `.mcp.json` 中通过 `x-workbuddy` 声明展示名、描述、图标与 `auth.type`（`oauth` / `token` / `none`）；token 模式用 `${VAR}` 占位并配 `tokenSchema`，**包内严禁硬编码真实密钥**。

官方模板：https://codebuddy-platform-1258344699.cos.ap-beijing.myqcloud.com/open/static/files/design-experts.zip
