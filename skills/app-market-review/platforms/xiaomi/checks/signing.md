# 检查项: 签名与加固

## 检查目标
确保 APK 签名正确，无 debug 签名发布，准备测试账号。

## 检查方法

1. 检查 `app/build.gradle` 中的 `signingConfigs` 配置
2. 检查 keystore 是否存在
3. 检查 gradle.properties 是否有硬编码密码
4. 检查 `android:debuggable` 在 release build 中是否 false
5. 检查是否误提交了 `.keystore` / `.jks` 文件

## 小米特定规则

- ✅ 签名证书使用 RSA + SHA256
- ✅ 包名与签名证书包名一致
- ⚠️ 推荐使用小米应用加固服务（非强制）
- ❌ 禁止 debug 签名发布
- ❌ 禁止 APK 内嵌其他 APK
- **首次提审必须提供有效测试账号**（用户名+密码）

## 通过标准
- ✅ release keystore 签名
- ✅ keystore 凭据不在代码中硬编码
- ✅ `android:debuggable="false"` in release
- ✅ 首次提交附测试账号

## 违规示例
- ❌ debug keystore 发版 → 驳回
- ❌ keystore 密码在 build.gradle 中 → 安全审查驳回
- ❌ 缺测试账号 → 驳回

## 修改建议
- debug 签名 → `keytool -genkey` 生成 release keystore
- 硬编码密码 → 改为环境变量
- 缺测试账号 → 准备一组可登录的有效测试账号

## 平台政策依据
- [小米应用签名要求](https://dev.mi.com/distribute/doc/details?pId=1321)
