# 检查项: 内购合规

## 检查目标
确保 App 内购买走 Apple IAP，订阅配置透明，不引导外部支付。

## 检查方法

### iOS 原生项目
1. 扫描源码搜索支付相关关键字：
   - `PKPayment` / `SKPayment` / `SKProduct` — 合法 Apple IAP
   - `Stripe` / `Alipay` / `WeChat Pay` / `PayPal` — 可能违规（除非是实体商品）
   - `openURL` + 支付域名 — 引导外部支付
   - `webView` + 支付页面 — 热更新支付
2. 搜索订阅相关 API：`SKPaymentTransactionObserver` / `StoreKit`
3. 检查 Paywall UI 文件（搜索 "subscription" / "premium" / "pro" / "restore" 关键字）

### Flutter 项目
1. 读取 `pubspec.yaml`，检查是否依赖：
   - `in_app_purchase` / `store_kit` — 合法
   - `stripe` / `flutter_alipay` / `wechat_pay` — 需判断是实体还是数字商品
   - `url_launcher` — 检查是否用于跳转外部支付页
2. 扫描 `lib/` 下的支付/订阅相关代码
3. 搜索 Paywall UI 组件（在 `lib/` 下搜索 "Restore" / "订阅" / "Premium" 等关键字）

## 通过标准
- ✅ 数字商品/服务/订阅走 Apple IAP
- ✅ Paywall 上有 Restore Purchases 按钮
- ✅ Paywall 上订阅周期 + "自动续期"字样清晰可见
- ✅ Paywall 上有可点击的 ToS 和 Privacy Policy 链接
- ✅ 不引导用户到外部网页完成支付
- ✅ 不隐藏真实价格
- ⚠️ 实体商品/服务（外卖、打车、电商）可以不走 IAP，但要确认分类正确

## 违规示例
- ❌ 数字内容（VIP/会员/解锁关卡）用微信支付 → 拒审（3.1.1）
- ❌ Paywall 缺 Restore Purchases 按钮 → 拒审
- ❌ 没有标注订阅会"自动续期" → 拒审
- ❌ 跳转 Safari 打开支付宝付款页 → 拒审
- ⚠️ 订阅 UI 上缺 ToS / Privacy Policy 链接 → 退回

## 修改建议
- 用了第三方支付做数字内容 → 改为 Apple IAP
- 缺 Restore → 加按钮，调用 `SKPaymentQueue.default().restoreCompletedTransactions()`
- 缺自动续期字样 → 在 Paywall 价格下方加 "确认购买后，将从您的 Apple ID 账户扣款。订阅将自动续期，除非在当前订阅期结束前至少 24 小时取消" 等文案
- 引导外部支付 → 移除跳转逻辑

## 平台政策依据
- Guideline 3.1.1 - In-App Purchase
- Guideline 3.1.2 - Subscriptions
