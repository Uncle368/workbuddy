---
name: workbuddy-open-platform-publisher
display_name: "开放平台上架助手（Uncle368）"
display_name_en: "Open Platform Publisher by Uncle368"
description: 将方法、角色或外部服务打包并上架到 WorkBuddy 开放平台，覆盖 Skill、专家、连接器三类资产的规范自查与提交流程。
description_zh: 按 WorkBuddy 开放平台官方规范，生成并自查 Skill、专家、连接器资产包，协助完成实名认证、字段校验、打包与上架。
description_en: Package and publish Skills, Experts, and Connectors to the WorkBuddy Open Platform with official-spec validation and submission checklists.
examples_zh:
- "帮我把这套周报流程打包成可上架的 WorkBuddy Skill"
- "检查我的专家包是否符合开放平台的字段规范"
- "我要把内部 API 做成连接器上架，需要哪些文件和认证配置？"
examples_en:
- "Package this weekly-report workflow as a publishable WorkBuddy Skill"
- "Check whether my expert package meets the Open Platform field rules"
- "What files and auth config do I need to publish my API as a Connector?"
version: 1.0.0
author: "Uncle368"
---

# 开放平台上架助手（Uncle368）

帮助用户把已有的工作方法、行业角色或外部服务，按 WorkBuddy 开放平台（open.workbuddy.cn）的官方规范打包、自查并提交上架。

## 何时使用

- 用户说「我想在 WorkBuddy 开放平台发布技能 / 专家 / 连接器」
- 用户提供了一段流程、提示词、角色设定或 API/CLI，希望做成可上架资产
- 用户提交 zip 后解析失败，或审核被驳回，需要定位结构/字段问题

## 工作流程

### 第 1 步：确认前置条件

先核对开放平台账号状态，未完成则无法解锁发布入口：

1. 已完成实名认证（个人 / 企业 / 其他组织机构三选一），详见 @references/onboarding-checklist.md
2. 已在「设置 → 开发者信息」补齐头像、全平台唯一昵称（2–20 字）、简介（20–120 字）、至少一项联系方式，且信息审核通过
3. 明确资产所属主体：个人主体仅适合 Skill、专家、连接器；Buddy 应用、硬件接入、分享 SDK 等需企业认证

### 第 2 步：资产选型

| 用户手上有什么 | 推荐资产 | 关键约束 |
|---|---|---|
| 稳定的操作步骤、提示词、脚本或模板 | Skill | 一个 `SKILL.md` 必填，其余目录可选 |
| 明确的职业角色、判断力与推荐提问 | 专家 / 专家团 | 中文简介 40–50 字、3 个标签、3 条推荐提问、512×512 头像 |
| 现成的 HTTP API 或 CLI 工具 | 连接器 | MCP+Skill 或 CLI+Skill 二选一，认证方式三选一且不可混用 |

不确定时优先推荐 Skill：结构最简单、个人主体即可、审核成本最低。

### 第 3 步：生成资产包

按所选类型读取对应规范并生成完整目录与文件：

- Skill → @references/skill-spec.md，字段模板见 @templates/skill-frontmatter.md
- 专家 / 专家团 → @references/expert-spec.md
- 连接器 → @references/connector-spec.md

生成时必须遵守的安全底线：

- 包内**严禁**出现任何真实 Token、API Key、私钥、证书；需要用户凭证时一律用 `${VAR}` 占位配表单声明
- 双语字段（中英文展示名、简介、示例）都要填写完整，不要留 TODO 或占位文本
- 保持顶层目录名与 `name` / `source` 标识一致

### 第 4 步：本地自查

运行校验脚本，修复所有报错后再提交：

```bash
python scripts/validate_package.py <资产包目录>
```

脚本会检查目录结构、frontmatter / JSON 必填字段、字数与数量约束、凭证占位与明文密钥风险。

### 第 5 步：打包与提交

1. 将资产目录整体压缩为 zip，**zip 内第一层应为 `{asset-name}/` 目录**，不要把目录内文件直接散在压缩包根目录
2. 在开放平台对应入口提交：
   - Skill：技能市场右上角「添加技能」→「创建技能」，或提交 zip 包
   - 专家：「我的专家」→「创建专家」/「创建专家团」
   - 连接器：打包提交至 WorkBuddy 团队审核
3. 审核通过后：Skill / 专家直接上架；**连接器先转为「待发布」，需手动点击发布才会上架**
4. 已上线资产更新时递增 `version` 后重新提交审核；`source`、专家标识等身份字段一经确定不要修改

## 常见失败排查

- **zip 解析失败**：按 @references/skill-spec.md 或 @references/expert-spec.md 核对目录层级与必填字段；仍失败可邮件联系 openworkbuddy@tencent.com
- **发布入口不解锁**：几乎都是开发者信息未补齐或信息审核未通过
- **权限/审核驳回**：Scope 或工具权限超出业务实际需要；专家包不可自行声明 tools；连接器 OAuth 回调域名未加白
- **标识冲突**：应用名与端标识全平台唯一，冲突需提交归属证明申诉

## 参考文档

- @references/onboarding-checklist.md — 实名认证、开发者信息、审核通知与发布流程
- @references/skill-spec.md — Skill 包结构与 frontmatter 字段表
- @references/expert-spec.md — 专家包结构、plugin.json 字段、头像与分类规范
- @references/connector-spec.md — 连接器接入方案、认证模式、版本兼容与提交检查清单
