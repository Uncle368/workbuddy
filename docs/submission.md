# 上架操作清单

## 0. 一次性前置

1. 登录 https://open.workbuddy.cn/ 完成实名认证（个人：身份证 + 实名手机号 + 邮箱 + 人脸核身）。
2. 进入「设置 → 开发者信息」补齐头像（512×512）、全平台唯一昵称（2–20 字）、简介（20–120 字）、联系方式；等待信息审核通过。
3. 确认账号无违规记录。

## 1. 作者信息（已填，可按需调整）

| 文件 | 字段 | 当前值 |
|---|---|---|
| `assets/workbuddy-open-platform-publisher/SKILL.md` | `author` | `Uncle368` |
| `assets/wb-launch-advisor/.codebuddy-plugin/plugin.json` | `author.email` | `374945466+Uncle368@users.noreply.github.com`（GitHub 隐私邮箱，若需接收审核通知请改为真实邮箱） |
| `assets/wb-package-checker/skills/asset-package-checker/SKILL.md` | `author` | `Uncle368` |

> 若你的开放平台开发者昵称不是 `Uncle368`，请同步修改上述两处 `author`，再重新校验与打包。

## 2. 本地校验并打包

```bash
python scripts/make_avatar.py assets/wb-launch-advisor/avatars/expert.png
python scripts/validate_package.py assets/workbuddy-open-platform-publisher --zip dist/workbuddy-open-platform-publisher.zip
python scripts/validate_package.py assets/wb-launch-advisor --zip dist/wb-launch-advisor.zip
python scripts/validate_package.py assets/wb-package-checker --zip dist/wb-package-checker.zip
```

三个命令均应输出 `[PASS]`；zip 内第一层为 `{asset-name}/` 目录。推送到 GitHub 后 CI 也会自动重复该流程并提供 artifact 下载。

## 3. 分别提交

| 资产 | 入口 | 审核后动作 |
|---|---|---|
| 开放平台上架助手（Skill） | 技能市场「添加技能 → 创建技能」或上传 zip | 过审后可先免费上架，签约开通收款后再切换付费并定价 |
| 阿达（专家） | 「我的专家 → 创建专家」或上传 zip | 过审后切换付费专家（买断或订阅） |
| 资产包校验器（连接器） | 打包提交至 WorkBuddy 团队审核 | 审核通过后为「待发布」，**需手动点击发布**才上架；正式公网分发前需先部署 HTTPS MCP 或发布 npm 包 |

## 4. 开通收款与定价

至少 1 个技能或专家过审后，按后台指引填写收款资料、完成微信签约；再把免费模式切换为付费，选择一次性买断或按月订阅并填写价格（选定后不可更改）。收入数据可在后台查看，结算后提现至微信。

## 5. 迭代

收集用户驳回与踩坑反馈 → 更新 `references/` 或 Agent 提示词 → 递增 `version` → 重新运行校验与打包 → 提交更新审核。不要修改 `name`、`source` 等身份标识。
