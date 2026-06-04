# 检查项: 权限声明

## 检查目标
检查 AndroidManifest.xml 权限声明合规。vivo 相对宽松，但危险权限仍需动态申请。

## 检查方法

### Android 原生项目
1. 读取 `app/src/main/AndroidManifest.xml`，列出所有 `uses-permission`
2. 扫描 Java/Kotlin 源码，检查每个权限的实际使用
3. 特别关注危险权限

### Flutter 项目
1. 读取 `android/app/src/main/AndroidManifest.xml`
2. 读取 `pubspec.yaml` 检查权限相关插件
3. 搜索 `lib/` 下的 permission_handler / camera / location 等调用

## vivo 特定规则

| 权限 | vivo 要求 | 与华为差异 |
| --- | --- | --- |
| `READ_CONTACTS` | 非通讯录/社交通讯类不建议，合理性说明可通过 | 华为：直接禁止 |
| `READ_SMS` / `SEND_SMS` | 非短信/验证码类 App 禁止 | 同华为 |
| `READ_PHONE_STATE` | 推荐 OAID，未硬禁 | 华为：非通话类硬禁 |
| 危险权限 | 必须运行时动态申请 | 同华为 |
| 冗余权限 | 允许少量但应精简 | 比华为宽松 |

## 通过标准
- ✅ 每个声明的权限在代码中有使用
- ✅ 非短信类 App 不声明 READ_SMS/SEND_SMS
- ✅ 危险权限有运行时动态申请
- ✅ 推荐接入 OAID

## 违规示例
- ❌ 工具 App 声明 READ_SMS/SEND_SMS → 驳回
- ❌ 危险权限未运行时申请 → 退回
- ⚠️ READ_CONTACTS 在非社交 App → 需提供合理性说明

## 修改建议
- 删除未使用权限
- 危险权限 → 运行时申请 + 预授权说明

## 平台政策依据
- [vivo 应用权限审核要求](https://dev.vivo.com.cn/documentCenter/doc/35)
