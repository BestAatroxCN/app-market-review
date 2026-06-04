# 检查项: 加密合规

## 检查目标
检查 `ITSAppUsesNonExemptEncryption` 声明是否在 `Info.plist` 中存在，以及如果 App 使用了加密，是否正确申报。

## 检查方法

1. 读取 `Info.plist`，检查是否存在 `ITSAppUsesNonExemptEncryption`
2. 如果该 key 不存在 → ❌ 不通过（审核必拒，2026 年实际案例）
3. 如果值为 `true` → 检查是否涉及以下场景：
   - 使用 `HTTPS` / `SSL` — 属于豁免范畴，但仍需在 ASC 网页问卷中勾选"豁免"
   - 使用非标准加密算法 — 可能需要 BIS ERN
   - 使用第三方加密库（OpenSSL / CryptoSwift）→ 必须在 ASC 问卷中如实回答
   - 传输数据用端到端加密
4. 如果值为 `false` 且属实 → ✅ 通过

## 通过标准
- ✅ `Info.plist` 中存在 `ITSAppUsesNonExemptEncryption` key
- ✅ 值为 `false` 的情况属实（App 确实不使用任何加密）→ 上传 ASC 时在"Export Compliance"弹窗勾 No
- ✅ 值为 `true` 且豁免 → ASC 问卷已答完 + 弹窗勾 Yes → Exempt
- ⚠️ 值为 `true` 且非豁免 → BIS ERN 已申请 + 弹窗勾 Yes → Registered

## 违规示例
- ❌ `Info.plist` 中完全没有这个 key → 上传 ASC 无弹窗提示，但在提审中会被退回
- ❌ 值设为 `false` 但 App 使用了 HTTPS 通信 → 不准确声明
- ⚠️ 值设为 `true` 但未在 ASC 问卷中说明豁免理由 → 审核中可能被问询

## 修改建议
- 缺 key → 在 `Info.plist` 中添加：
  ```xml
  <key>ITSAppUsesNonExemptEncryption</key>
  <false/>
  ```
- 大部分 App 只需设为 `false` 即可（用了 HTTPS 但仍属豁免）
- 加密库 → 值改为 `true`，上传时 ASC 弹窗如实回答

## 平台政策依据
- Guideline 5.5 - Legal - Export Compliance
- [Apple Export Compliance 文档](https://developer.apple.com/documentation/security/complying_with_encryption_export_regulations)
