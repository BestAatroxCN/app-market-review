# 检查项: 签名与加固

## 检查目标
确保 APK 签名正确，准备测试账号。

## 检查方法

1. 检查 `app/build.gradle` 中的 `signingConfigs` 配置
2. 检查 keystore 是否存在
3. 检查 `android:debuggable` 在 release build 中是否 false

## OPPO 特定规则

- √ 签名证书 RSA + SHA256
- √ 包名与签名证书包名一致
- ⚠ 推荐 OPPO 加固服务（非强制）
- ❌ 禁止 debug 签名发布
- 需要提供有效测试账号

## 通过标准
- ✅ release keystore 签名
- ✅ `android:debuggable="false"` in release
- ✅ 首次提交附测试账号

## 违规示例
- ❌ debug keystore 发版 → 驳回
- ❌ keystore 密码硬编码 → 安全审查驳回
- ❌ 缺测试账号 → 退回补充

## 修改建议
- debug 签名 → `keytool -genkey` 生成 release keystore
- 缺测试账号 → 准备有效测试账号

## 平台政策依据
- [OPPO 应用签名要求](https://open.oppomobile.com/new/developmentDoc/info?id=101)
