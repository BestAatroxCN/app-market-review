# 检查项: UI 合规

## 检查目标
确保 App UI 符合 Apple 设计规范（最低 OS、Safe Area、暗黑模式、iPad 适配、启动屏）。

## 检查方法

### 通用检查
1. 读取 `Info.plist` 的 `MinimumOSVersion` / `LSMinimumSystemVersion` → 是否合理（通常 ≥ iOS 15）
2. 检查 Launch Screen 是否配置（`UILaunchStoryboardName` 或 launch screen .storyboard）
3. 检查是否声明了 `UIRequiresFullScreen`（iPad 是否强制全屏）
4. 搜索代码中是否使用了已废弃的 API
5. 检查 App Icon 是否齐全：`ios/Runner/Assets.xcassets/AppIcon.appiconset/Contents.json` → 所有尺寸（特别是 1024×1024 store icon）

### Flutter 项目额外检查
1. 检查 `pubspec.yaml` 中 Flutter SDK 版本 → 不应过老
2. 检查 Material Design 组件 → 不符合 iOS 交互习惯但不会直接拒审（可能被要求改进）
3. 检查 Safe Area 适配代码 → `SafeArea` widget / `MediaQuery.of(context).padding`

### iOS 原生额外检查
1. iPad 适配：横竖屏支持 / Split View 适配
2. 检查是否所有 View 适配了 Safe Area（非刘海屏 → 刘海屏不窜位）
3. 暗黑模式适配：是否使用了硬编码颜色而非 Dynamic Color / Color Set

## 通过标准
- ✅ 最低 OS 版本 ≥ iOS 15（2026 年建议）
- ✅ Launch Screen 存在（不能全黑/全白）
- ✅ App Icon 所有尺寸齐全（特别是 1024×1024）
- ✅ Safe Area 适配无溢出
- ⚠️ iPad 运行无布局异常（声明支持 iPad 的话）

## 违规示例
- ❌ 最低 OS 版本设为 iOS 9.0（不再被 Xcode 16 支持）→ 打包失败
- ❌ 缺 1024×1024 App Icon → 上传 ASC 时被拒
- ❌ Launch Screen 全黑 → 拒审（2.5.4）
- ❌ iPad 上只支持竖屏且布局窜位 → 拒审
- ⚠️ 刘海屏下有按钮被遮挡 → 体验差，可能被要求改

## 修改建议
- 最低版本 → `MinimumOSVersion` 设为 15.0 或更新
- Launch Screen → Xcode 中新建 Launch Screen.storyboard，至少放一个 App Icon 或 Logo
- 缺 App Icon → Xcode Assets.xcassets 中补全所有尺寸
- Safe Area → Flutter 用 `SafeArea` widget，SwiftUI 原生自动处理，UIKit 用 `safeAreaLayoutGuide`

## 平台政策依据
- Guideline 4.0 - Design
- Guideline 2.5.4 - Background Modes
