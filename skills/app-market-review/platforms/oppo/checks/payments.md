# 检查项: 支付合规

## 检查目标
确保数字商品/虚拟服务走 OPPO 支付 IAP（或联运模式）。

## 检查方法

1. 扫描代码搜索支付关键字：微信支付 / 支付宝 / OPPO 支付
2. 判断商品类型：数字商品 → OPPO IAP；实体商品 → 不走 IAP

## OPPO 特定规则

- 数字商品必须走 OPPO 支付 IAP
- OPPO 同时支持联运模式（游戏类可选）
- 禁止引导外部网页支付

## 通过标准
- ✅ 数字商品走 OPPO IAP
- ✅ 不引导外部支付

## 违规示例
- ❌ VIP 购买用微信支付 → 驳回
- ❌ 引导网页支付宝 → 驳回

## 修改建议
- 替换为 OPPO IAP SDK
- 游戏类评估联运模式

## 平台政策依据
- [OPPO 应用内支付政策](https://open.oppomobile.com/new/developmentDoc/info?id=101)
