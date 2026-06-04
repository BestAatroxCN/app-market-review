# 检查项: 广告与追踪

## 小米差异

- OAID 合规要求同华为
- 小米有自有的 **MSA（移动安全联盟）** OAID 体系
- 广告 SDK 应接入小米 MSA OAID 而非第三方 OAID
- 开屏广告 ≤ 5 秒 + 可跳过（同华为）
- 禁止诱导点击（同华为）

## 华为对比
华为用 HMS OAID，小米用 MSA OAID。需要检查代码中是否使用了正确的 OAID 获取方式。

其他检查逻辑参考华为 ad-tracking.md。

## 平台政策依据
- [小米广告审核要求](https://dev.mi.com/distribute/doc/details?pId=1321)
