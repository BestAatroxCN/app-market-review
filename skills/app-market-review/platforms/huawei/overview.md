# 华为应用市场 — 审核概览

## 官方资源
- [华为应用市场审核政策](https://developer.huawei.com/consumer/cn/doc/app/50104)
- [华为开发者联盟](https://developer.huawei.com/consumer/cn/)
- [AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)

## 审核核心要点

1. **资质要求** — 企业开发者需营业执照，个人开发者限部分品类
2. **内容合规** — 政治敏感内容零容忍，涉黄/涉赌/涉毒一票否决
3. **权限管理** — 禁止裸权限，必须动态申请；禁止滥用后台权限
4. **隐私保护** — 必须有隐私政策链接；首次启动弹窗获取用户同意
5. **支付合规** — 数字内容必须走华为支付 IAP
6. **广告合规** — OAID 必须合规使用；禁止诱导点击广告
7. **应用质量** — 不崩溃、不卡顿、功能完整

## 审核流程

```
注册开发者 → 提交应用 → 等待审核（1-3 工作日）→ 通过/驳回
```

## 检查项列表

| # | 检查项 | 文件 | 严重性 |
| --- | --- | --- | --- |
| 1 | 开发者资质 | `checks/qualification.md` | 🔴 必过 |
| 2 | 权限声明 | `checks/permissions.md` | 🔴 必过 |
| 3 | 隐私合规 | `checks/privacy.md` | 🔴 必过 |
| 4 | 内容合规 | `checks/content.md` | 🔴 必过 |
| 5 | 元数据合规 | `checks/metadata.md` | 🟡 重要 |
| 6 | 支付合规 | `checks/payments.md` | 🔴 必过 |
| 7 | 广告与追踪 | `checks/ad-tracking.md` | 🟡 重要 |
| 8 | 签名与加固 | `checks/signing.md` | 🔴 必过 |
