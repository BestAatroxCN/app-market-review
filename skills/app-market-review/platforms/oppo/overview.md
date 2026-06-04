# OPPO 软件商店 — 审核概览

## 官方资源
- [OPPO 开放平台](https://open.oppomobile.com/)
- [OPPO 软件商店审核规范](https://open.oppomobile.com/new/developmentDoc/info?id=101)

## 与华为/小米/vivo 的关键差异

| 维度 | 华为 | 小米 | vivo | OPPO |
| --- | --- | --- | --- | --- |
| 审核周期 | 1-3 工作日 | 1-2 工作日 | 1-3 工作日 | 1-2 工作日 |
| 支付 IAP | 华为支付 | 小米支付 + 联运 | vivo 支付 | **OPPO 支付 + 联运可选** |
| 应用截图 | ≥ 3 张 | ≥ 2 张 | ≥ 4 张 | ≥ 3 张 |
| 加固 | 推荐 | 推荐 | 强制 | 推荐 |
| 测试账号 | 不强制 | 必须 | 不强制 | **须提供** |

## 检查项列表

| # | 检查项 | 文件 | 关键差异 |
| --- | --- | --- | --- |
| 1 | 开发者资质 | `checks/qualification.md` | 差异小 |
| 2 | 权限声明 | `checks/permissions.md` | 差异小 |
| 3 | 隐私合规 | `checks/privacy.md` | 差异小 |
| 4 | 内容合规 | `checks/content.md` | 差异小 |
| 5 | 元数据合规 | `checks/metadata.md` | 差异小 |
| 6 | 支付合规 | `checks/payments.md` | OPPO 支付 IAP |
| 7 | 广告与追踪 | `checks/ad-tracking.md` | OAID 标准 |
| 8 | 签名与加固 | `checks/signing.md` | 差异小 |

> 与华为/小米/vivo 相同的检查逻辑不赘述，只标注 OPPO 特有差异。
