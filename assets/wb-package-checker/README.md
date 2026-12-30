# 资产包校验器 · 连接器套件

WorkBuddy 开放平台 **MCP + Skill** 连接器候选套件，定位是免费引流工具：帮开发者在提交前自查技能、专家、连接器包，为付费 Skill / 专家导流。

## 目录

```
wb-package-checker/
├── connector-meta.json
├── mcp.json
├── icon.svg
├── mcp-server.js
├── skills/asset-package-checker/SKILL.md
└── README.md
```

## 本地试跑（零外部依赖）

需要 Node.js 18+ 与 Python 3.8+：

```bash
cd assets/wb-package-checker
node mcp-server.js
```

服务器通过 stdio 接收换行分隔的 JSON-RPC 消息，提供 `validate_asset_package` 工具，内部调用仓库根目录的 `scripts/validate_package.py`，与 GitHub Actions CI 共用同一套校验逻辑。

测试一次调用（在另一个终端或脚本中向 stdin 写入）：

```json
{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"validate_asset_package","arguments":{"package_path":"C:/absolute/path/to/your-package"}}}
```

## 正式上架前需要补齐

1. 当前 `mcp.json` 为本地 stdio 配置（`command: "node"`, `args: ["./mcp-server.js"]`）。面向公网用户上架时，二选一：
   - **发布 npm 包**后用 `npx <your-package>` 启动，配合 `runtime.type: "node"`（v5.0.0+）；
   - **部署为 HTTPS 远程 MCP 服务**，将 `mcp.json` 改为 `type: "streamableHttp"` 与 `https://` 地址。
2. 按官方检查清单核对 `connector-meta.json` 的 `source` 全局唯一性、中英文示例数量与图标规格。
3. 提交审核通过后，还需要在开放平台手动点击「发布」才会上架市场。

> 连接器当前不支持直接售卖，建议作为免费获客入口，与付费 Skill / 专家组合运营。
