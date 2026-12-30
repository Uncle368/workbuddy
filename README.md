# WorkBuddy 资产工厂 · 从 GitHub 到可变现的技能 / 专家 / 连接器

一套完全原创、按 WorkBuddy 开放平台（open.workbuddy.cn）官方规范构建的资产组合。GitHub 负责版本管理、CI 规范校验与 zip 发布；开放平台负责审核、分发与收款。

## 资产清单

| 资产 | 类型 | 目录 | 变现定位 | 建议定价 |
|---|---|---|---|---|
| 开放平台上架助手 | **付费 Skill** | `assets/workbuddy-open-platform-publisher` | 旗舰付费技能：把工作流/角色/服务打包成合规资产，含三类型官方规范、双语字段与避坑清单 | ¥29 买断 或 ¥19/月 |
| 阿达 · 上架审核顾问 | **付费专家** | `assets/wb-launch-advisor` | 订阅型顾问：逐字段自查资产包、定位驳回原因、给出定价建议 | ¥39 买断 或 ¥19/月 |
| 资产包校验器 | **免费连接器（引流）** | `assets/wb-package-checker` | MCP + Skill 本地校验工具，免费获客并为付费资产导流 | 免费，靠付费资产与自有服务转化 |

> 政策边界：当前开放平台「收入变现」仅支持**付费 Skill 与付费专家**；连接器暂不支持直接售卖，适合做获客入口或为自有 SaaS/API 引流。

## 仓库结构

```
.
├── assets/                       # 三个可提交的资产包
├── scripts/
│   ├── validate_package.py       # 统一规范自查器（Skill / 专家 / 连接器）
│   └── make_avatar.py            # 512×512 专家头像生成器
├── docs/
│   ├── monetization.md           # 变现路径、定价策略与阶段计划
│   └── submission.md             # 逐项上架操作清单
└── .github/workflows/validate.yml # CI：提交即校验并产出可上传 zip
```

## 本地校验与打包

```bash
python scripts/make_avatar.py assets/wb-launch-advisor/avatars/expert.png
python scripts/validate_package.py assets/workbuddy-open-platform-publisher
python scripts/validate_package.py assets/wb-launch-advisor
python scripts/validate_package.py assets/wb-package-checker

# 校验通过后生成可直接上传的 zip（第一层为 {asset-name}/ 目录）
python scripts/validate_package.py assets/workbuddy-open-platform-publisher --zip dist/workbuddy-open-platform-publisher.zip
python scripts/validate_package.py assets/wb-launch-advisor --zip dist/wb-launch-advisor.zip
python scripts/validate_package.py assets/wb-package-checker --zip dist/wb-package-checker.zip
```

## 提交前必改

- `assets/workbuddy-open-platform-publisher/SKILL.md` 的 `author` 改为你的开放平台开发者昵称
- `assets/wb-launch-advisor/.codebuddy-plugin/plugin.json` 的 `author.email` 改为真实邮箱（当前为占位）
- `assets/wb-package-checker/skills/asset-package-checker/SKILL.md` 的 `author` 改为你的昵称
- 完成开放平台实名认证与「设置 → 开发者信息」审核，否则发布入口不解锁

详细步骤见 `docs/submission.md`。

## 合规声明

本仓库所有资产均为原创内容，仅参考开放平台公开官方文档编写；**不含任何市场安装的第三方技能或盗版提示词**，不含真实密钥、令牌或证书。官方政策、服务费与审核时效以开放平台后台实时显示为准，本仓库不作收益承诺。
