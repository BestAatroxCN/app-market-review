# 检查项: 权限声明

## 检查目标
检查 AndroidManifest.xml 权限声明是否合规。小米比华为略宽松，但仍要求动态申请和无冗余。

## 检查方法

### Android 原生项目
1. 读取 `app/src/main/AndroidManifest.xml`，列出所有 `uses-permission`
2. 扫描 Java/Kotlin 源码，检查每个权限在代码中的实际使用
3. 特别关注危险权限：`CAMERA` / `RECORD_AUDIO` / `READ_CONTACTS` / `ACCESS_FINE_LOCATION` / `READ_PHONE_STATE` / `READ_SMS` / `SEND_SMS`

### Flutter 项目
1. 读取 `android/app/src/main/AndroidManifest.xml`
2. 读取 `pubspec.yaml` 检查权限相关插件
3. 搜索 `lib/` 下的 permission_handler / camera / location 等调用

## 小米特定规则

| 权限 | 小米要求 | 与华为差异 |
| --- | --- | --- |
| `READ_CONTACTS` | 非通讯录类 App **不建议**但非硬禁，需合理说明 | 华为：直接禁止 |
| `READ_PHONE_STATE` | 推荐改用 OAID，未硬禁 | 华为：非通话类 App 硬禁 |
| `READ_SMS` / `SEND_SMS` | 非短信类 App 禁止 | 同华为 |
| 冗余权限 | 最多允许 3 个（华为 0）| 比华为宽松 |
| 所有危险权限 | 必须运行时动态申请 | 同华为 |
| `REQUEST_INSTALL_PACKAGES` | 非应用商店类禁止 | 同华为 |

## 通过标准
- ✅ 每个声明的权限在代码中有使用
- ✅ 无小米禁用的权限
- ✅ 危险权限有动态申请逻辑
- ✅ 冗余权限 ≤ 3 个
- ✅ 接入 MSA OAID 替代 IMEI

## 违规示例
- ❌ 普通工具 App 声明 `READ_SMS` / `SEND_SMS` → 驳回
- ❌ 声明了 CAMERA 但运行时无 `requestPermissions` → 退回
- ⚠️ `READ_CONTACTS` 在非社交 App 中 → 要求说明合理性
- ⚠️ `READ_PHONE_STATE` 获取 IMEI → 要求改用 OAID

## 修改建议
- 删除未使用的权限（超 3 个冗余 → 驳回）
- `READ_PHONE_STATE` → MSA OAID SDK
- 危险权限 → 运行时申请 + 预授权说明

## 平台政策依据
- [小米应用权限审核要求](https://dev.mi.com/distribute/doc/details?pId=1321)
