# 项目类型检测（project-detection.md）

检测当前工作目录下的项目类型。

## 检测逻辑

按顺序检测，匹配第一个就停：

### 1. Flutter 项目
**特征文件：** `pubspec.yaml`，且内容含 `flutter` 依赖声明（`sdk: flutter` 或 `depends on flutter:` 类字样）

**支持的目标市场：**
- iOS → App Store（通过 `ios/` 子目录）
- Android → 华为 + 小米 + vivo + OPPO（通过 `android/` 子目录）

**检测到的文件路径：**
- iOS 相关：`ios/Runner/Info.plist`, `ios/Podfile`, `ios/Runner/PrivacyInfo.xcprivacy`
- Android 相关：`android/app/build.gradle`, `android/app/src/main/AndroidManifest.xml`, `android/build.gradle`
- 权限代码主要在 `lib/` 下的 `.dart` 文件中

### 2. iOS 原生项目
**特征文件：** `.xcodeproj` 或 `.xcworkspace`（且不为 Flutter 项目）

**支持的目标市场：** Apple App Store

**检测到的文件路径：**
- `*.xcodeproj/project.pbxproj`
- `Info.plist`（可能在 `<项目名>/` 下）
- `Podfile` / `Package.resolved` / `Cartfile`
- `PrivacyInfo.xcprivacy`
- 源码通常在 `<项目名>/` 下的 `.swift` / `.m` 文件中

### 3. Android 原生项目
**特征文件：** `build.gradle` 或 `build.gradle.kts`（且不为 Flutter 项目，即没有平级 `pubspec.yaml`）

**支持的目标市场：** 华为 + 小米 + vivo + OPPO

**检测到的文件路径：**
- `app/build.gradle`
- `app/src/main/AndroidManifest.xml`
- `build.gradle`（根级）
- `settings.gradle`
- `gradle.properties`
- 源码通常在 `app/src/main/java/` 下的 `.java` / `.kt` 文件中
- 资源文件在 `app/src/main/res/`

## 执行方法

1. 用 `ls` 检查当前目录下是否存在上述特征文件
2. 用 `grep` 在 `pubspec.yaml` 中确认 flutter 依赖（如果是 Flutter 候选）
3. 告知用户检测结果，格式：
   ```
   检测到 Flutter 项目，支持 iOS（App Store）+ Android（华为/小米/vivo/OPPO）
   ```
   或
   ```
   检测到 iOS 原生项目，支持 App Store
   ```
4. 如果多个特征文件同时存在（如项目根有 `pubspec.yaml` 又有独立 `.xcodeproj`），优先判定 Flutter

## 边界情况

- **空目录：** 告诉用户"当前目录未检测到可识别的项目，请进入到项目根目录"
- **Mono 仓库（多个子项目）：** 询问用户要审查哪个子项目
- **非移动端项目（Web/Server）：** 告诉用户"当前项目不包含 iOS/Android 移动端代码，本 skill 仅支持移动应用上架审查"
