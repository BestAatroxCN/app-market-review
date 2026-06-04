# 检查项: 签名和构建

## 检查目标
确保 App 签名配置正确，能正常 Archive 打包。

## 检查方法

### iOS 原生项目
1. 检查 Team ID / Bundle ID 是否在 Xcode 项目中配置
2. 检查 Provisioning Profile 是否匹配 Entitlements
3. 检查 Signing Certificate 是否有效（未过期、未吊销）
4. 验证 Build Number 是否递增

### Flutter 项目
1. 检查 `ios/Runner.xcodeproj` 或 `ios/Runner.xcworkspace` 中的签名配置
2. 检查 `pubspec.yaml` 的 `version` 格式（如 `1.0.0+1`）
3. 检查 `ios/` 下的 Pod 依赖是否完整安装（`Podfile.lock` 存在）

## 通过标准
- ✅ Bundle ID 已注册（在 Apple Developer Portal）
- ✅ Signing 配置为 "Automatically manage signing" 或手动配了有效的 Profile
- ✅ 签名证书未过期
- ✅ 没有残留的测试/开发证书引用（`CODE_SIGN_STYLE` 配置一致）

## 违规示例
- ❌ 签名证书过期 → Archive 失败
- ❌ Provisioning Profile 与 Bundle ID 不匹配 → Archive 失败
- ❌ Entitlements 声明的 Capability 未在 Developer Portal 启用 → Archive 失败
- ❌ Build Number 未递增 → 上传 ASC 时 "Redundant Binary" 错误

## 常见错误诊断

| 错误信息 | 原因 | 修复 |
| --- | --- | --- |
| "Signing certificate has expired" | 证书过期 | 在 Apple Developer 重新生成 |
| "No profiles for 'com.xxx.xxx' were found" | Bundle ID 未注册或 Profile 未生成 | Xcode → Signing → 勾自动管理 |
| "Provisioning profile doesn't include the X capability" | Entitlements 能力未在 Portal 开启 | Apple Developer Portal 开启对应 Capability |
| "Redundant Binary Upload" | Build Number 重复 | `build-number` +1 |

## 修改建议
- 证书过期 → 去 [developer.apple.com](https://developer.apple.com) 重新生成
- 签名混乱 → 改为 Xcode 自动管理签名
- Build Number 问题 → 在 `Info.plist` 中递增 `CFBundleVersion`

## 平台政策依据
- [Xcode 签名文档](https://developer.apple.com/documentation/xcode/distributing-your-app-to-registered-devices)
