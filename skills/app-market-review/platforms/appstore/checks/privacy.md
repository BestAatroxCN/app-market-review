# 检查项: 隐私声明

## 检查目标
确保 App 的隐私清单（PrivacyInfo.xcprivacy）与 ASC App Privacy 问卷一致，且覆盖所有第三方 SDK。

## 检查方法

### iOS 原生项目
1. 检查 `PrivacyInfo.xcprivacy` 是否存在（Xcode 15+ 必须）
2. 读取 `Podfile` / `Package.resolved` / `Cartfile`，列出第三方 SDK
3. 比对 [Apple 常用 SDK 隐私清单要求](https://developer.apple.com/support/third-party-SDK-requirements/)，检查哪些 SDK 必须自带 privacy manifest
4. 检查 `PrivacyInfo.xcprivacy` 中是否声明了所有 Required Reason API 的使用理由
5. 检查是否声明了所有实际收集的数据类型

### Flutter 项目
1. 检查 `ios/Runner/PrivacyInfo.xcprivacy` 是否存在
2. 读取 `pubspec.yaml` 的 dependencies，列出使用的插件
3. 对每个可能访问隐私数据的插件（camera/image_picker/location/contacts 等），确认 `PrivacyInfo.xcprivacy` 中声明了对应数据类型
4. 读取 `ios/Podfile`，检查引入的原生 pod 库
5. 检查代码中对敏感 API 的调用（用 grep 搜索 `NSUserTrackingUsageDescription`、`requestTrackingAuthorization` 等）

## 通过标准
- ✅ `PrivacyInfo.xcprivacy` 文件存在
- ✅ 所有第三方 SDK 的隐私影响已声明
- ✅ Required Reason API 都标注了使用理由
- ✅ 收集的数据类型与实际代码使用一致

## 违规示例
- ❌ 缺少 `PrivacyInfo.xcprivacy` 文件 → 直接拒审（5.1.1）
- ❌ 使用了 Firebase Analytics 但未声明 → 拒审
- ❌ 声明了"不收集位置"但代码调用了 `CLLocationManager` → 拒审
- ⚠️ `PrivacyInfo.xcprivacy` 声明了某些数据类型但 ASC 隐私问卷未对应勾选 → 退回修改

## 修改建议
- 缺文件 → Xcode 中新建 PrivacyInfo.xcprivacy（File → New → App Privacy）
- 缺 SDK 声明 → 添加到 `NSPrivacyTrackingDomains` / `NSPrivacyCollectedDataTypes`
- 三方不一致 → 逐一核对 ASC 隐私问卷 vs `PrivacyInfo.xcprivacy` vs 实际代码

## 平台政策依据
- Guideline 5.1.1 - Data Collection and Storage
- [Privacy Manifest Files 文档](https://developer.apple.com/documentation/bundleresources/privacy_manifest_files)
