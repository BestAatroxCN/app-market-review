# 检查项: 隐私合规

## 检查目标
确保 App 有隐私政策且合规，隐私政策 URL 必须国内可访问。

## 检查方法

### Flutter 项目
- 搜索 `lib/main.dart` 中的初始化逻辑
- 搜索 `showDialog` + "隐私" / "privacy" / "协议" / "同意"
- 检查 `android/app/src/main/res/values/strings.xml` 中是否有隐私政策 URL 配置

### Android 原生项目
- 搜索 `onCreate` 中的隐私弹窗逻辑（`AlertDialog` + "隐私"）
- 检查 `res/values/strings.xml` 中的 URL 配置

## 小米特定规则（关键）

**隐私政策 URL 必须国内可访问。** 小米审核在国内网络环境下测试，GitHub Pages 被墙会导致 URL 不可达 → 直接驳回。

- ✅ 推荐 Gitee Pages、阿里云 OSS、腾讯云 COS 等国内 CDN
- ✅ 隐私政策 URL 必须是可在线查看的网页（非 .docx/.pdf 下载链接）
- ⚠️ 隐私政策页面含 Google Analytics 等被墙脚本 → 加载超时驳回
- ❌ 无用户同意机制（首次启动直接进主界面）→ 驳回

## 通过标准
- ✅ 有隐私政策且 URL 在国内可访问
- ✅ 首次启动弹窗请求用户同意
- ✅ 用户可选择"不同意"并退出
- ✅ 接入 MSA OAID，不使用 IMEI

## 违规示例
- ❌ 隐私政策放 GitHub Pages，小米审核环境无法访问 → 驳回
- ❌ 无首次启动隐私弹窗 → 驳回
- ❌ 弹窗只有"同意"按钮 → 驳回

## 修改建议
- 无隐私政策 → 在 Gitee Pages 创建页面，App 内硬编码 URL
- 无弹窗 → 在 `onCreate` 或 `main.dart` 启动逻辑中弹出《隐私政策》+《用户协议》
- 弹窗缺"不同意" → 添加"退出"选项
- GitHub Pages 不可用 → 迁移到国内 CDN

## 平台政策依据
- [小米隐私保护审核要求](https://dev.mi.com/distribute/doc/details?pId=1321)
- 《个人信息保护法》
