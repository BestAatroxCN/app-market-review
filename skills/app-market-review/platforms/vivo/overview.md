# vivo 应用商店 — 审核概览

## 官方资源
- [vivo 开放平台](https://dev.vivo.com.cn/)
- [vivo 应用审核规范](https://dev.vivo.com.cn/documentCenter/doc/35)

## 与华为/小米的关键差异

| 维度 | 华为 | 小米 | vivo |
| --- | --- | --- | --- |
| 审核周期 | 1-3 工作日 | 1-2 工作日 | 1-3 工作日 |
| 支付 IAP | 华为支付 | 小米支付 + 联运 | vivo 支付 |
| 权限政策 | 禁通讯录类 | 略宽松 | 相对宽松 |
| 加固 | 推荐华为加固 | 推荐小米加固 | **强制 vivo 加固** |
| 应用截图 | ≥ 3 张 | ≥ 2 张 | **≥ 4 张** |

## 检查项列表

| # | 检查项 | 文件 | 关键差异 |
| --- | --- | --- | --- |
| 1 | 开发者资质 | `checks/qualification.md` | 差异小 |
| 2 | 权限声明 | `checks/permissions.md` | 差异小 |
| 3 | 隐私合规 | `checks/privacy.md` | 差异小 |
| 4 | 内容合规 | `checks/content.md` | 差异小 |
| 5 | 元数据合规 | `checks/metadata.md` | **截图 ≥ 4 张** |
| 6 | 支付合规 | `checks/payments.md` | vivo 支付 IAP |
| 7 | 广告与追踪 | `checks/ad-tracking.md` | OAID 标准 |
| 8 | 签名与加固 | `checks/signing.md` | **强制加固** |

> 与华为/小米相同的检查逻辑不赘述，只标注 vivo 特有差异。执行检查时如遇未覆盖的项，参考华为对应文件。
