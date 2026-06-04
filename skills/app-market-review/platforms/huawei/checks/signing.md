# 检查项: 签名与加固

## 检查目标
确保 APK/AAB 签名正确，无污染签名，建议使用华为加固。

## 检查方法

1. 检查 `android/app/build.gradle` 中的 `signingConfigs` 配置
2. 检查 keystore 是否存在（提醒用户检查是否过期）
3. 检查是否在版本控制中误提交了 `.keystore` / `.jks` 文件
4. 检查 `gradle.properties` 中是否有硬编码的签名密码（❌不推荐）
5. 检查是否有 `android:debuggable="true"` 在 release build 中

### 华为特定要求

- ✅ 签名证书建议使用 RSA + SHA256 算法
- ✅ 应用包名必须与签名证书的包名一致
- ⚠️ 华为推荐使用 HMS 应用加固服务（非强制但极大降低被篡改风险）
- ❌ 禁止使用 debug 签名发布
- ❌ 禁止在 APK 中内嵌其他 APK（套壳）

## 通过标准
- ✅ 使用 release keystore 签名
- ✅ keystore 凭据不在代码中硬编码
- ✅ release build 中 `android:debuggable="false"`
- ✅ 包名与 keystore 匹配

## 违规示例
- ❌ 用 debug keystore 发版 → 驳回
- ❌ keystore 密码写在 `build.gradle` 里且提交到了 git → 驳回（安全审查）
- ❌ `android:debuggable="true"` 在 release → 驳回

## 修改建议
- debug 签名 → 生成本地 release keystore：`keytool -genkey ...`
- 硬编码密码 → 改为环境变量读取或 gradle.properties（确保不提交 git）
- debuggable true → 在 release build type 中改为 false

## 平台政策依据
- [华为应用签名要求](https://developer.huawei.com/consumer/cn/doc/app/50104)
