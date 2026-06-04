# 检查项: 隐私合规

## 检查目标
确保 App 有隐私政策且合规，隐私政策 URL 必须可访问。

## 检查方法

### Flutter 项目
- 搜索 `lib/main.dart` 中的初始化逻辑
- 搜索 `showDialog` + "隐私" / "privacy" / "协议" / "同意"
- 检查 `android/app/src/main/res/values/strings.xml` 中是否有隐私政策 URL 配置

### Android 原生项目
- 搜索 `onCreate` 中的隐私弹窗逻辑（`AlertDialog` + "隐私"）
- 检查 `res/values/strings.xml` 中的 URL 配置

## vivo 特定规则

- ✅ 隐私政策 URL 可访问（国内网络环境）
- ✅ 首次启动弹窗获取用户同意
- ✅ 用户必须有权选择"不同意"并退出
- ❌ 无隐私政策 → 驳回
- ❌ 无用户同意机制 → 驳回

## 通过标准
- ✅ 有隐私政策且 URL 可访问
- ✅ 首次启动弹窗请求用户同意
- ✅ 用户可选择"不同意"并退出

## 违规示例
- ❌ 缺隐私政策 → 驳回
- ❌ 首次启动无弹窗 → 驳回
- ❌ 弹窗只有"同意" → 驳回

## 修改建议
- 无隐私政策 → 创建页面，在 App 内配置 URL
- 无弹窗 → 在 `onCreate` 或 `main.dart` 启动逻辑中添加隐私政策确认弹窗

## 平台政策依据
- [vivo 隐私保护审核要求](https://dev.vivo.com.cn/documentCenter/doc/35)
- 《个人信息保护法》
