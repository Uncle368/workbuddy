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

## 2.5 首个免费 Skill 的直接操作（实测流程）

目标：先让 `workbuddy-open-platform-publisher` 以**免费模式**过审，拿到第 1 个过审记录，为后续开通收款与切换付费解锁条件。

入口：https://open.workbuddy.cn/ → **技能市场 → 右上角【添加技能】→【创建技能】**，进入三步向导。

### Step 1 配置技能
- 上传 `dist/workbuddy-open-platform-publisher.zip`（首层目录 `workbuddy-open-platform-publisher/`，6 个文件，11,986 bytes）。
- **实测踩坑**：`display_name` 在同类型资产中必须全局唯一。首次提交「开放平台上架助手」被驳回：`该名称"开放平台上架助手"已被使用，请修改 SKILL.md 中的 display_name（需在同类型资产中保持唯一）后重新提交`。已改为 `开放平台上架助手（Uncle368）` / `Open Platform Publisher by Uncle368`，`name` 与 `version` 不变。

### Step 2 确认信息
- 平台自动解析能力包并生成 `os_` 开头的技能 ID（本次为 `os_834a4502b92942c8`）；「市场展示名称」等解析项**不可修改**，仅供核对。
- **市场展示分类 \***：选「开发工具 / 开发者工具 / 编程开发」中最接近的一项。
- **头像（可重新上传）**：512×512px、≤500KB、仅 JPG/PNG；可用 `dist/skill-avatar.png`（5,896 bytes）。
- **服务类目 \***：至少 1 个、至多 5 个；建议只选 1–2 个精准类目（开发者服务 / 效率工具）。
- **技能简介 / 示例提示词**：按 `SKILL.md` frontmatter 原值填写，不要改写成营销话术：
  - `description_zh`：按 WorkBuddy 开放平台官方规范，生成并自查 Skill、专家、连接器资产包，协助完成实名认证、字段校验、打包与上架。
  - `examples_zh`：见 `SKILL.md` 的 3 条中文示例。

### Step 3 提交
- 收费模式选**免费**（不填价格、不选买断/订阅），勾选协议后提交审核。
- 等待安全扫描 + AI 审核 + 人工抽检；若提示 zip 解析失败，对照 `references/skill-spec.md` 检查目录与必填字段，仍失败可邮件 `openworkbuddy@tencent.com`。
- 过审后记录审核通过状态，再进入「收入变现」完成微信签约，把该 Skill 切换为付费（买断/订阅二选一，发布后不可更改）。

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
