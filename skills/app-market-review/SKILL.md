---
name: app-market-review
description: 多平台应用市场审核——自动检测项目类型(Flutter/iOS/Android)，加载对应平台的审核规则包，跑全量自动审查并输出逐项修改建议。覆盖 Apple App Store、华为应用市场、小米应用商店、vivo 应用商店、OPPO 软件商店。当用户提到"上架审查"、"应用市场审核"、"App Store 审核"、"华为审核"、"小米审核"、"vivo审核"、"OPPO审核"、"提审前检查"、"应用商店合规"、"打包上架"、"上线审核"、"能不能上架"、"审核清单"、"审核自检"、"各平台审核差异"等场景时触发。
---
# app-market-review

多平台应用市场审核框架。自动检测项目类型，按需加载平台规则包，多平台并行审查，输出逐项修改建议。

## 核心原则

**先诊后修。** 先快速扫描确定适用项 → 只读适用检查项 → 并行多平台 → 输出报告 → 用户选修复。

**最终提审由人在后台亲手操作。** 本 skill 只负责审查和建议，不替用户点任何提交按钮。

**按需加载，拒绝全读。** 10+ 个 checks/*.md 文件，每个 200-400 行，全读浪费 3000+ tokens 且与当前项目无关。必须先 triage（快速预检），确认哪些检查项适用，只读适用的。

## 三阶段审查流程

### 阶段 0: 快速预检 Triage（5-15 tokens）

**这是关键步骤——在深入读任何 checks/*.md 之前必须先做。**

1. 执行 `project-detection.md` 判项目类型
2. 读 `platforms/<平台>/overview.md`（仅 overview，不读 checks 文件）了解该平台有哪些检查项
3. 扫描项目文件做快速预检（grep 关键字即可），判断每个检查项是否适用：

| 预检信号 | 适用检查项 | 不适用跳过的条件 |
| --- | --- | --- |
| 含 `NSXxxUsageDescription` / `uses-permission` / `permission_handler` | 权限声明 | 无任何权限声明 → 标记 ⚠️ 缺失 |
| 含 `pubspec.yaml` 依赖 camera/location/contacts 等 | 隐私声明 | — |
| 含 `Stripe` / `Alipay` / `WeChatPay` / 价格/会员相关代码 | 内购/支付合规 | 无任何支付相关代码 → 跳过 |
| 项目含 `.entitlements` / `UIBackgroundModes` / Android Capability 声明 | 能力声明 | 无能力声明 → 跳过 |
| 元数据关键字 gated（始终检查，只不过无文件就标记"请先在后台填写"）| 元数据合规 | — |
| 含 `ITSAppUsesNonExemptEncryption` 或使用 https 网络 | 加密合规 | iOS 跳过则必不过 |
| 含 build.gradle signingConfigs / Xcode 签名引用 | 签名与构建 | — |
| 含广告 SDK（GDT/Pangle/Sigmob/AdMob）| 广告与追踪 | 无广告 SDK → 跳过 |
| 含 WebView / 外部 URL | 内容合规 | 无 WebView → 跳过 |
| Android main/ 含 `REQUEST_INSTALL_PACKAGES` / `SYSTEM_ALERT_WINDOW` | 权限声明（安卓额外） | — |

4. 向用户报告预检结果，格式：
   ```
   [平台名] 预检: 适用 N 项检查，跳过 M 项（原因: 无内购/无广告SDK/无WebView...）
   ```
   然后只读适用的 checks/*.md 文件。

### 阶段 1: 多平台并行审查

**如果目标市场 ≥ 2 个且平台间无依赖（所有市场都是独立的），并行启动审查。**

每个平台审查流程：
1. 按阶段 0 预检结果，只读该平台适用的 checks/*.md
2. 逐适用项扫描项目文件 → 判定 ✅/⚠️/❌
3. 记录文件路径、行号、违规描述、修改建议
4. 将结果写入临时审查笔记

多平台全部完成后，汇总到报告。

### 阶段 2: 输出报告 + 修复

使用 `templates/review-report.md` 模板输出报告。报告顶部设"跨平台冲突"节。

报告保存后告诉用户"报告已保存，告诉我哪些项要修"。

## 项目目录约定

所有审核产出统一放在 `<项目根>/app-review/`：
```
app-review/
├── reports/              # 审查报告
├── metadata/             # 各平台元信息备份
└── credentials.md        # 凭据存放路径提醒（不存真实凭据）
```

## 这个 skill 怎么用

| 用户场景 | 读这个文件 |
| --- | --- |
| 审查我的 App / 上架检查 | 执行本文件 → 三阶段流程 |
| 只看某个平台要求 | `platforms/<平台>/overview.md` |
| 某个具体检查项怎么修 | `platforms/<平台>/checks/<检查项>.md` |
| 完整发版流程 | 先走三阶段审查，再读 `workflow.md` |

## 内部资源索引

- 审查工作流：`workflow.md`
- 项目类型检测：`project-detection.md`
- 平台规则包：`platforms/<平台>/overview.md` → `platforms/<平台>/checks/*.md`
- 通用检查脚本：`scripts/`
- 报告模板：`templates/review-report.md`

## 关键安全边界

- 最终"提交审核"由用户在对应平台后台亲手操作
- 凭据文件绝不进仓库
- 如果用户项目代码含硬编码密钥/AKID/SK，审查报告必须标红
