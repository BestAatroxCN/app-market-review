# 检查项: 权限声明

## 检查目标
检查 AndroidManifest.xml 中的权限声明是否合规，无裸权限滥用。

## 检查方法

### Android 原生项目
1. 读取 `app/src/main/AndroidManifest.xml`，列出所有 `uses-permission`
2. 扫描 Java/Kotlin 源码，检查每个权限是否在代码中有实际使用
3. 特别关注高风险权限：`CAMERA` / `RECORD_AUDIO` / `READ_CONTACTS` / `ACCESS_FINE_LOCATION` / `READ_PHONE_STATE` / `READ_SMS` / `SEND_SMS`

### Flutter 项目
1. 读取 `android/app/src/main/AndroidManifest.xml` 中的 `uses-permission`
2. 读取 `pubspec.yaml` 检查权限相关插件
3. 搜索 `lib/` 下的 permission_handler / camera / location 等调用
4. 检查 AndroidManifest.xml 中是否有裸权声明（同名权限但无代码使用）

## 华为特定规则

华为比标准 Android 审核更严格：

| 权限 | 华为要求 | 违规后果 |
| --- | --- | --- |
| `READ_PHONE_STATE` | 非通话/安全类 App 禁申请，应用内读取 IMEI 必须改为 OAID | 驳回 |
| `READ_CONTACTS` | 非通讯录/社交通讯类 App 禁申请 | 驳回 |
| `READ_SMS` / `SEND_SMS` | 非短信/验证码类 App 禁申请 | 驳回 |
| `ACCESS_BACKGROUND_LOCATION` | 必须提供充分理由 | 退回 |
| `REQUEST_INSTALL_PACKAGES` | 非应用商店类 App 禁止 | 驳回 |
| `SYSTEM_ALERT_WINDOW` | 非悬浮窗类工具 App 禁止 | 驳回 |
| 所有危险权限 | 必须运行时动态申请，且弹窗前有预授权说明 | 驳回 |

## 通过标准
- ✅ 每个声明的权限在代码中有使用
- ✅ 无华为禁用的权限
- ✅ 危险权限有动态申请逻辑
- ✅ 无多余权限声明
- ✅ 接入 OAID SDK（用 `com.huawei.hms:ads-identifier`）替代 IMEI 读取

## 违规示例
- ❌ 普通工具 App 声明 `READ_CONTACTS` → 驳回
- ❌ 声明了 `READ_PHONE_STATE` 获取 IMEI → 驳回，改用 OAID
- ❌ 在 Manifest 声明了 CAMERA 但运行时无 `requestPermissions` → 应用详情页无权限提示
- ⚠️ 声明的权限数量过多（>15 个）→ 华为人工审核可能要求逐项解释

## 修改建议
- 删除未使用的权限声明
- `READ_PHONE_STATE` → 替换为 OAID SDK
- 危险权限 → 确保代码中有运行时申请 + 预授权说明弹窗
- 精简权限，只保留必要的

## 平台政策依据
- [华为应用权限审核要求](https://developer.huawei.com/consumer/cn/doc/app/50104)
