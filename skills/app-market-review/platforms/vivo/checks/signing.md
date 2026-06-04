# 检查项: 签名与加固

## vivo 差异（关键）

- **APK 强制要求使用 vivo 应用加固服务**（华为是推荐，vivo 是强制）
- 未加固的 APK 无法通过审核
- 签名证书使用 RSA + SHA256
- 禁止 debug 签名

## 华为对比
华为推荐加固，vivo **强制**加固。如果项目使用各平台统一打包流程，需要为 vivo 额外添加加固步骤。

## 修改建议
上线 vivo 商店前，先用 vivo 加固服务加固 APK：`vivo 开放平台 → 应用加固 → 上传 APK → 下载加固包 → 签名 → 上传`

## 平台政策依据
- [vivo 应用加固要求](https://dev.vivo.com.cn/documentCenter/doc/35)
