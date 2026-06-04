# Apple App Store — 审核概览

## 官方资源
- [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) — 审核准则全文，本检查项的最高依据
- [App Store Connect 帮助](https://help.apple.com/app-store-connect/)
- [App Store Connect API](https://developer.apple.com/documentation/appstoreconnectapi)

## 审核核心要点

App Store 审核围绕六大维度：

1. **安全**（Guideline 1.x）— 不含令人反感的内容、不造成人身伤害
2. **性能**（Guideline 2.x）— 完整功能、不崩溃、元数据准确
3. **商业**（Guideline 3.x）— 内购走 Apple IAP、订阅透明、不引导外部支付
4. **设计**（Guideline 4.x）— 最低 OS 版本、Apple 设计规范
5. **法律**（Guideline 5.x）— 隐私政策、加密合规、知识产权
6. **其他**（Guideline 5.x）— 开发者行为规范

## 审核流程

```
Xcode Archive → Upload to ASC → Prepare Metadata → Submit for Review → In Review (~24-48h) → Approved/Rejected
```

## 检查项列表

| # | 检查项 | 文件 | 严重性 |
| --- | --- | --- | --- |
| 1 | 隐私声明 | `checks/privacy.md` | 🔴 必过 |
| 2 | 权限声明 | `checks/permissions.md` | 🔴 必过 |
| 3 | 元数据合规 | `checks/metadata.md` | 🟡 重要 |
| 4 | 内购合规 | `checks/iap.md` | 🔴 必过 |
| 5 | 能力声明 | `checks/capabilities.md` | 🟡 重要 |
| 6 | UI 合规 | `checks/ui-compliance.md` | 🟡 重要 |
| 7 | 加密合规 | `checks/export-compliance.md` | 🔴 必过 |
| 8 | 签名和构建 | `checks/signing.md` | 🔴 必过 |

🔴 必过 = 不通过大概率直接拒审
🟡 重要 = 不通过可能导致拒审或退回修改
