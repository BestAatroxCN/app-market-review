# 检查项: 权限声明

## 检查目标
检查 AndroidManifest.xml 权限声明合规。OPPO 与小米接近，比华为宽松。

## 检查方法

### Android 原生项目
1. 读取 `app/src/main/AndroidManifest.xml`，列出所有 `uses-permission`
2. 扫描 Java/Kotlin 源码，检查每个权限的实际使用
3. 特别关注危险权限

### Flutter 项目
1. 读取 `android/app/src/main/AndroidManifest.xml`
2. 读取 `pubspec.yaml` 检查权限相关插件
3. 搜索 `lib/` 下的 permission_handler / camera / location 等调用

## OPPO 特定规则

| 权限 | OPPO 要求 |
| --- | --- |
| `READ_CONTACTS` | 非通讯录/社交通讯类不建议，可提供合理性说明 |
| `READ_SMS` / `SEND_SMS` | 非短信类 App 禁止 |
| `READ_PHONE_STATE` | 推荐 OAID，未硬禁 |
| 危险权限 | 必须运行时动态申请 |
| 冗余权限 | 最多允许 5 个 |

## 通过标准
- ✅ 每个声明的权限在代码中有使用
- ✅ 非短信类 App 不声明 READ_SMS/SEND_SMS
- ✅ 危险权限有运行时动态申请
- ✅ 冗余权限 ≤ 5 个

## 违规示例
- ❌ 工具 App 声明 READ_SMS/SEND_SMS → 驳回
- ❌ 危险权限未运行时申请 → 退回

## 修改建议
- 删除未使用权限
- 危险权限 → 运行时申请 + 预授权说明
- `READ_PHONE_STATE` → 推荐改用 OAID

## 平台政策依据
- [OPPO 应用权限审核要求](https://open.oppomobile.com/new/developmentDoc/info?id=101)
