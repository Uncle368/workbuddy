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

## 2.5 首个免费 Skill 的直接操作（冷启动）

目标：先让 `workbuddy-open-platform-publisher` 以**免费模式**过审，拿到第 1 个过审记录，为后续开通收款与切换付费解锁条件。

1. 登录 https://open.workbuddy.cn/，确认「设置 → 认证信息」已通过实名认证，且「设置 → 开发者信息」已审核通过（否则发布入口不解锁）。
2. 进入 **技能市场 → 右上角【添加技能】→【创建技能】**，跳转进入对话创建流程。
3. 上传 `dist/workbuddy-open-platform-publisher.zip`（首层目录 `workbuddy-open-platform-publisher/`，6 个文件，11,970 bytes），并粘贴以下提示词：

```text
请按 WorkBuddy 开放平台 Skill 规范，帮我以免费模式创建并上架这个技能：
- 技能标识：workbuddy-open-platform-publisher
- 中文展示名：开放平台上架助手（Uncle368）
- 英文展示名：Open Platform Publisher by Uncle368
- 作者：Uncle368
- 版本：1.0.0
- 收费模式：免费
- 附件：workbuddy-open-platform-publisher.zip
请直接解析 zip 包创建技能，保持 name、author、version 及 SKILL.md frontmatter 原样，不要改写身份字段。
```

4. 若页面还有额外表单字段，按 `SKILL.md` frontmatter 原值填写：
   - 简介：`description_zh` / `description_en`
   - 「试试这样用」：`examples_zh` / `examples_en`（各 3 条）
   - 收费模式：**免费**（先拿过审记录；微信签约后可在后台切换为付费并定价）
5. 提交后等待安全扫描 + AI 审核 + 人工抽检；若提示 zip 解析失败，对照 `references/skill-spec.md` 检查目录与必填字段，仍失败可邮件 `openworkbuddy@tencent.com`。
6. 过审后记录审核通过状态，再进入「收入变现」完成微信签约，把该 Skill 切换为付费（买断/订阅二选一，发布后不可更改）。

## 3. 分别提交

| 资产 | 入口 | 审核后动作 |
|---|---|---|
| 开放平台上架助手（Uncle368）（Skill） | 技能市场「添加技能 → 创建技能」或上传 zip | 过审后可先免费上架，签约开通收款后再切换付费并定价 |
| 阿达（专家） | 「我的专家 → 创建专家」或上传 zip | 过审后切换付费专家（买断或订阅） |
| 资产包校验器（连接器） | 打包提交至 WorkBuddy 团队审核 | 审核通过后为「待发布」，**需手动点击发布**才上架；正式公网分发前需先部署 HTTPS MCP 或发布 npm 包 |

## 4. 开通收款与定价

至少 1 个技能或专家过审后，按后台指引填写收款资料、完成微信签约；再把免费模式切换为付费，选择一次性买断或按月订阅并填写价格（选定后不可更改）。收入数据可在后台查看，结算后提现至微信。

## 5. 迭代

收集用户驳回与踩坑反馈 → 更新 `references/` 或 Agent 提示词 → 递增 `version` → 重新运行校验与打包 → 提交更新审核。不要修改 `name`、`source` 等身份标识。
