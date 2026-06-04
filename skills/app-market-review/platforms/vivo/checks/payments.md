# 检查项: 支付合规

## 检查目标
确保数字商品/虚拟服务走 vivo 支付 IAP。

## 检查方法

1. 扫描代码搜索支付关键字：
   - 微信支付 → `WeChatPay` / `WXPay`
   - 支付宝 → `Alipay` / `AliPay`
   - vivo 支付 → vivo IAP SDK
2. 判断商品类型：数字商品 → vivo IAP；实体商品 → 不走 IAP

## vivo 特定规则

- 数字商品必须走 vivo 支付 IAP
- 禁止引导外部网页支付
- 禁止提示"到官网购买更便宜"

## 通过标准
- ✅ 数字商品走 vivo IAP
- ✅ 不引导外部支付
- ✅ 无第三方支付 SDK 处理数字商品

## 违规示例
- ❌ VIP 购买用微信支付 → 驳回
- ❌ 引导网页支付宝 → 驳回

## 修改建议
- 替换为 vivo IAP SDK
- 移除外部支付引导逻辑

## 平台政策依据
- [vivo 应用内支付政策](https://dev.vivo.com.cn/documentCenter/doc/35)
