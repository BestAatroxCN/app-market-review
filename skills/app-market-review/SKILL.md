---
name: app-market-review
description: 多平台应用市场审核——自动检测项目类型(Flutter/iOS/Android)，加载对应平台的审核规则包，跑全量自动审查并输出逐项修改建议。覆盖 Apple App Store、华为应用市场、小米应用商店、vivo 应用商店、OPPO 软件商店。当用户提到"上架审查"、"应用市场审核"、"App Store 审核"、"华为审核"、"小米审核"、"vivo审核"、"OPPO审核"、"提审前检查"、"应用商店合规"、"打包上架"、"上线审核"、"能不能上架"、"审核清单"、"审核自检"、"各平台审核差异"等场景时触发。
---
# app-market-review

多平台应用市场审核框架。自动检测项目类型，加载对应平台规则包，跑全量审查，输出逐项修改建议。

## 核心原则

**审查先行，修复在后。** 先跑完全量自动扫描，输出一份完整报告（按平台分组，每项标注状态和建议），再让用户选择逐项或批量修复。

**最终提审由人在后台亲手操作。** 本 skill 只负责准备材料、推送数据、生成审核所需资料。提交按钮永远由人点。

**规则包是活的。** 各平台审核政策会变，`platforms/<平台>/overview.md` 里的关键链接指向官方文档。如果审查结果和用户认知不一致，优先读官方最新文档确认。

## 项目目录约定

所有审核产出统一放在 `<项目根>/app-review/`：
```
app-review/
├── reports/              # 审查报告
│   ├── 2024-XX-XX_full.md
│   └── ...
├── metadata/             # 各平台元信息备份
│   ├── appstore/
│   ├── huawei/
│   └── ...
├── screenshots/          # 截图规格参考
└── credentials.md        # 各平台凭据存放路径提醒（不存真实凭据）
```

## 这个 skill 怎么用

SKILL.md 是入口路由，**不要一次读完所有文件**。根据用户当前需求读对应文件：

| 用户场景 | 读这个文件 |
| --- | --- |
| 审查我的 App / 上架检查 / 提交前自检 / "我的 App 能不能上架 X 市场" | 先执行 `project-detection.md` 判项目类型，再执行 `workflow.md` |
| 只看某个平台需要什么 / "华为市场有什么要求" | `platforms/<平台>/overview.md` |
| 某个具体检查项怎么修 / "这项不通过怎么办" | `platforms/<平台>/checks/<检查项>.md` |
| 完整发版流程 / "端到端上架" | `workflow.md`（全流程） |
| 项目类型判定怎么做的 | `project-detection.md` |

如果用户一次请求涉及多平台审查（"帮我看看能不能上 App Store 和华为"），按 workflow.md 流程执行，每个平台独立跑全量扫描。每次只处理 1–2 个平台，避免上下文爆掉。

## 内部资源索引

- 审查工作流（自动扫描→报告→修复）：`workflow.md`
- 项目类型检测：`project-detection.md`
- 平台规则包：`platforms/<平台>/overview.md` → `platforms/<平台>/checks/*.md`
- 通用检查脚本：`scripts/`
- 报告模板：`templates/review-report.md`
- 规则包模板（新增平台时参考）：`platforms/_template/`

## 凭据约定

**绝对不入库。** 各平台凭据放用户家目录：
```
~/.app-market-credentials/
├── appstore/            # ASC API Key (.p8 + config.json)
├── huawei/              # 华为开发者凭证
├── xiaomi/              # 小米开发者凭证
├── vivo/                # vivo 开发者凭证
└── oppo/                # OPPO 开发者凭证
```

仓库 `.gitignore` 已拦截 `.p8 / .p12 / .keystore / .jks / .mobileprovision / .pem / config.json / .env*`。

## 关键安全边界

- 最终"提交审核"由用户在对应平台后台亲手操作
- 凭据文件绝不进仓库
- 生成的 metadata / 截图不包含敏感用户数据
- 如果用户项目代码含硬编码密钥/AKID/SK，审查报告里必须标红风险
