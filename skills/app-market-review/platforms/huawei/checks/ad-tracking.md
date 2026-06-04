# 检查项: 广告与追踪

## 检查目标
确保广告合规展示，OAID 合规使用。

## 检查方法

1. 检查是否集成了广告 SDK（穿山甲/优量汇/百度/快手/Sigmob 等）
2. 搜索广告相关代码：
   - `com.bytedance` / `pangle` / `sigmob` / `gdt` / `baidu.mobads`
   - `AdView` / `InterstitialAd` / `RewardedVideoAd`
3. 检查 OAID 使用：搜索 `oaid` / `OAID` / `com.huawei.hms.ads.identifier`
4. 检查是否有诱导点击广告的 UI 设计
5. 检查广告是否遮挡功能按钮

### Flutter 项目
- 检查 `pubspec.yaml` 是否依赖了广告 SDK 的 Flutter 插件
- 搜索 `lib/` 下的广告组件

### Android 原生
- 检查 `app/build.gradle` 或 `app/build.gradle.kts` 中的广告 SDK 依赖
- 搜索 `AndroidManifest.xml` 中的广告相关 Activity/Service 声明

## 华为特定规则

- ❌ 必须使用 OAID 而非 IMEI 做广告标识
- ❌ 禁止诱导点击（如假 X 按钮、虚假关闭）
- ❌ 插屏广告禁止突然弹出（必须有明确触发场景）
- ❌ 开屏广告必须 ≤ 5 秒且可以跳过
- ❌ 激励视频不可虚假宣称（看视频不给奖励）
- ❌ 广告不能遮挡核心功能按钮

## 通过标准
- ✅ 集成了 OAID SDK
- ✅ 广告有明确标识
- ✅ 开屏广告可跳过
- ✅ 无诱导点击
- ✅ 激励视频如实兑现

## 违规示例
- ❌ 使用 IMEI 作设备标识 → 驳回
- ❌ 开屏广告 8 秒且无可跳过按钮 → 驳回
- ❌ 假 X 按钮（点击 X 反而跳转广告）→ 驳回
- ❌ 广告遮挡了底部的"提交"按钮 → 退回

## 修改建议
- 接入 OAID → 添加 `com.huawei.hms:ads-identifier` 依赖
- 广告无跳过按钮 → 开屏加"跳过"按钮（倒计时至少 3 秒才出现也可接受）
- 假关闭 → 检查广告 SDK 配置，确保关闭区域不被遮挡

## 平台政策依据
- [华为广告审核要求](https://developer.huawei.com/consumer/cn/doc/app/50104)
