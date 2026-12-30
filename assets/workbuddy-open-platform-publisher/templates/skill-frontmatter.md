# SKILL.md frontmatter 模板

复制以下内容到 `{skill-name}/SKILL.md` 顶部，替换全部占位后再提交：

```markdown
---
name: your-skill-name
display_name: 中文展示名称
display_name_en: English Display Name
description: 一句话描述用途和触发词，说明什么时候该用这个技能
description_zh: 简短中文介绍，展示在技能详情页
description_en: A brief English introduction shown on the detail page
examples_zh:
- "用户会说的第一句话"
- "用户会说的第二句话"
- "用户会说的第三句话"
examples_en:
- "First example prompt"
- "Second example prompt"
- "Third example prompt"
version: 1.0.0
author: "你的开发者昵称或合作方名称"
---

# 技能标题

## 何时使用
当用户提出 XX 类需求时启用本技能。

## 工作流程
1. 明确输入与约束
2. 按步骤执行
3. 输出交付物并自查

## 参考
- @references/xxx.md
```
