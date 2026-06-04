# 检查项: 能力声明

## 检查目标
检查 Xcode Capabilities（Push / iCloud / HealthKit 等）是否合理使用。

## 检查方法

### iOS 原生项目
1. 检查 `project.pbxproj` 中的 entitlements 配置（`CODE_SIGN_ENTITLEMENTS`）
2. 读取 `.entitlements` 文件中的 capabilities 声明
3. 搜索代码中是否实际使用了这些能力
4. 检查 `Info.plist` 中 `UIBackgroundModes`

### Flutter 项目
1. 检查 `ios/Runner/Runner.entitlements` 内容
2. 检查 `ios/Runner/Info.plist` 的 `UIBackgroundModes`
3. 在 `pubspec.yaml` 和 `lib/` 中搜索能力相关的插件使用

## 每个能力的具体检查

| 能力 | 需确认 | 常见滥用 |
| --- | --- | --- |
| Push Notifications | 声明了有后端支持吗？ | 声明 push 但不支持远程推送 → 拒审 |
| Background Modes - audio | 确实是音乐/播客类 App？ | 非音频类 App 声明后台音频 → 拒审 |
| Background Modes - location | 确实是导航/运动类 App？ | 普通 App 声明后台定位 → 拒审 |
| Background Modes - fetch | 必要性合理？ | 声明但不实现 `performFetchWithCompletionHandler` → 拒审 |
| Sign in with Apple | 有第三方登录（微信/QQ/Google）吗？ | 有第三方登录但没提供 Sign in with Apple → 拒审 |
| HealthKit | CareKit 使用？ | 非健康类 App 声明 → 拒审 |
| HomeKit | 智能家居？ | 非智能家居 App 声明 → 拒审 |

## 通过标准
- ✅ 声明的每个 Capability 在代码中有对应实现
- ✅ 后台模式必要性合理
- ✅ 有第三方登录时同时提供 Sign in with Apple

## 违规示例
- ❌ 声明了 `UIBackgroundModes = audio` 但不是音频 App → 拒审（2.5.4）
- ❌ 有微信登录但没有 Sign in with Apple → 拒审（4.8）
- ⚠️ 声明了 `remote-notification` 但没有推送证书 → 功能不可用

## 修改建议
- 多余 Capability → 在 Xcode → Signing & Capabilities 中删除
- 缺 Sign in with Apple → 添加按钮 + 实现 `ASAuthorizationAppleIDProvider`
- 后台模式不匹配 → 只保留 App 真实需要的后台模式

## 平台政策依据
- Guideline 2.5.4 - Background Modes
- Guideline 4.8 - Sign in with Apple
