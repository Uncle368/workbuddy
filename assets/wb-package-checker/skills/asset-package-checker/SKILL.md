---
name: asset-package-checker
display_name: 资产包自查
display_name_en: Asset Package Check
description: 调用 validate_asset_package 工具，在本地校验 WorkBuddy 开放平台 Skill、专家、连接器资产包
description_zh: 提交前按官方规范自查资产包结构、必填字段、字数约束与密钥风险，输出可执行的修复清单。
description_en: Run local spec validation on WorkBuddy Open Platform asset packages before submission.
examples_zh:
- "检查这个技能目录能不能通过开放平台审核"
- "帮我自查专家包的字段和头像规格"
- "这个连接器包还缺哪些必填文件？"
examples_en:
- "Check whether this Skill directory will pass Open Platform review"
- "Validate the fields and avatar spec of my Expert package"
- "What required files are missing from my Connector package?"
version: 1.0.0
author: "Uncle368"
---

# 资产包自查

## 可用工具

### validate_asset_package - 校验资产包

参数：
- `package_path`（必填）：资产包根目录的绝对路径
- `asset_type`（可选）：`auto` / `skill` / `expert` / `connector`
- `zip_output`（可选）：校验通过时输出 zip 的路径

## 使用说明

1. 用户提供资产包目录后，直接调用 `validate_asset_package` 并传入绝对路径。
2. 工具返回 `[PASS]` 表示通过，`[FAIL]` 表示存在必须修复的问题，`[WARN]` 为建议项。
3. 按 `[FAIL]` 逐条定位到具体文件与字段，给出修复后的值，不要只复述错误。
4. 若用户要求打包，在全部 `[FAIL]` 修复后再次调用并传入 `zip_output`，确保 zip 第一层为 `{asset-name}/` 目录。
5. 校验器仅覆盖结构与规范自查，不替代平台审核；涉及政策与价格时提示以开放平台后台实时显示为准。

## 注意事项

- 绝不向资产包写入真实 Token、API Key 或私钥；校验器会拦截疑似硬编码密钥。
- 开发者信息（头像、昵称、简介、联系方式）未审核通过时，即使资产包通过校验也无法解锁发布入口。
