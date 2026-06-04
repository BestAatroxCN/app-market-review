# 检查项: 签名与加固

## 检查目标
确保 APK 签名正确，vivo 强制要求应用加固。

## 检查方法

1. 检查 `app/build.gradle` 中的 `signingConfigs` 配置
2. 检查 keystore 是否存在
3. 检查 gradle.properties 是否有硬编码密码
4. 检查 `android:debuggable` 在 release build 中是否 false

## vivo 特定规则（关键）

- **APK 强制要求使用 vivo 应用加固服务**（华为推荐，vivo **强制**）
- 未加固的 APK 无法通过审核
- 签名证书 RSA + SHA256
- 禁止 debug 签名发布

## 通过标准
- ✅ release keystore 签名
- ✅ **已通过 vivo 加固服务加固**
- ✅ `android:debuggable="false"` in release

## 违规示例
- ❌ 未加固 → 直接驳回
- ❌ debug keystore 发版 → 驳回

## 修改建议
- 加固：vivo 开放平台 → 应用加固 → 上传 APK → 下载加固包 → 重新签名 → 上传
- debug 签名 → `keytool -genkey` 生成 release keystore

## 平台政策依据
- [vivo 应用加固要求](https://dev.vivo.com.cn/documentCenter/doc/35)
