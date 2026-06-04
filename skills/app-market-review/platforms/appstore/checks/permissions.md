# 检查项: 权限声明

## 检查目标
检查 `Info.plist` 中的权限描述字符串是否完整且与实际代码使用一致。

## 检查方法

### iOS 原生项目
1. 读取 `Info.plist` 中的所有 `NSXxxUsageDescription` key 列表
2. 扫描源码目录（`.swift` / `.m` / `.mm`），搜索对应 API 调用：
   - 相机 → `AVCaptureDevice` / `UIImagePickerController`
   - 相册 → `PHPhotoLibrary` / `UIImagePickerController`
   - 定位 → `CLLocationManager`
   - 麦克风 → `AVAudioRecorder` / `AVCaptureDevice`
   - 通讯录 → `CNContactStore`
   - 日历 → `EKEventStore`
   - 提醒 → `EKReminder`
   - 蓝牙 → `CBCentralManager`
   - 健康 → `HKHealthStore`
   - HomeKit → `HMHomeManager`
   - Siri → `INIntent`
   - 语音识别 → `SFSpeechRecognizer`
   - 人脸识别 → `FaceID` / `LAContext`
   - 媒体资料库 → `MPMediaLibrary`
   - 运动与健身 → `CMMotionActivityManager`
3. 交叉核对：每个 `Info.plist` 声明的权限是否在代码中使用 / 每个代码中使用的隐私 API 是否在 `Info.plist` 中有对应声明

### Flutter 项目
1. 读取 `ios/Runner/Info.plist` 中的 `NSXxxUsageDescription`
2. 读取 `pubspec.yaml`，检查是否依赖了 privacy-sensitive 插件
3. 在 `lib/` 下搜索 Dart 代码中对隐私 API 的调用（permission_handler / image_picker / location / camera 等插件的使用）
4. 搜索原生插件的 podspec / Android 端权限声明交叉核对

## 通过标准
- ✅ 每个使用的隐私 API 在 `Info.plist` 中有对应的 `NSXxxUsageDescription`
- ✅ 每个 `NSXxxUsageDescription` 的文案有意义（不是占位文字如 "We need access"）
- ✅ `Info.plist` 中没有声明未使用的权限

## 违规示例
- ❌ 使用了相机但 `Info.plist` 缺 `NSCameraUsageDescription` → 崩溃或拒审（5.1.1）
- ❌ `NSPhotoLibraryUsageDescription` 为 "xxx" 或空 → 拒审
- ⚠️ 声明了 `NSMicrophoneUsageDescription` 但代码无麦克风调用 → 退回修改

## 修改建议
- 缺描述 → 在 `Info.plist` 中添加对应 key，value 格式："[App名] 需要使用[功能]以便[用途]"
- 文案无效 → 改成有意义的描述（例如："需要访问您的相机以扫描二维码"）
- 多余声明 → 删除未使用的 `NSXxxUsageDescription`

## 平台政策依据
- Guideline 5.1.1 - Data Collection and Storage
- [Cocoa Keys 文档](https://developer.apple.com/documentation/bundleresources/information_property_list/protected_resources)
