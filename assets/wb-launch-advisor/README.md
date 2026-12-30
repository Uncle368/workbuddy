# 阿达 · 开放平台上架审核顾问

WorkBuddy 开放平台付费专家候选包（categoryId: `10-ProjectQuality`）。

## 目录

```
wb-launch-advisor/
├── .codebuddy-plugin/plugin.json
├── avatars/expert.png
├── agents/launch-advisor.md
└── README.md
```

## 提交前检查

1. 确认 `plugin.json` 中 `author.email` 为可接收审核通知的邮箱（当前为 `374945466+Uncle368@users.noreply.github.com`，如需收通知请改为真实邮箱）。
2. 运行校验：`python scripts/validate_package.py assets/wb-launch-advisor`。
3. 打包 zip（第一层目录为 `wb-launch-advisor/`）：`python scripts/validate_package.py assets/wb-launch-advisor --zip dist/wb-launch-advisor.zip`。
4. 在开放平台「我的专家 → 创建专家」提交审核；审核通过后完成微信签约并切换为付费专家。

## 建议定价

- 一次性买断：¥29–49（适合审核自查与固定规范）
- 按月订阅：¥19/月（适合持续跟进平台规则更新）

发布时买断/订阅二选一，确认后不可更改；具体以开放平台后台为准。
