# 检查项: 元数据合规

## 检查目标
检查 App Store Connect 元数据（App 名称 / 副标题 / 描述 / 关键词 / What's New）合规。

## 检查方法

1. 如果项目已建立 `<项目名>-appstoreconnect/metadata/` 目录，读取其中的文案
2. 否则，从以下来源推断当前元数据：
   - 应用名称：从 `Info.plist` 的 `CFBundleDisplayName` / `CFBundleName`
   - 描述：从 README 或产品文档
   - 不做猜测，没有就告诉用户"请先在 ASC 后台填写元数据后我帮你审"

## 检查规则

### App Name（30 字符限制）
- ✅ 长度 ≤ 30 字符
- ❌ 不能包含 "for Apple" / "WeChat Helper" / "Facebook" 等蹭品牌词汇（4.3 / 5.2.1）
- ❌ 不能包含价格信息（"Free" / "Best Deal" 等）
- ⚠️ 中国区 App Name 需与 ICP 备案名称一致

### Subtitle（30 字符限制）
- ✅ 长度 ≤ 30 字符
- ✅ 用于说明 App 核心卖点，而非重复 Name

### Description（4000 字符限制）
- ✅ 长度 ≤ 4000 字符
- ❌ 不能包含无关 App 名称列表（SEO 堆砌）
- ❌ 不能包含诱导评论内容
- ✅ 末尾应附 Privacy Policy URL + Terms of Use URL

### Keywords（100 字符限制）
- ✅ 长度 ≤ 100 字符
- ✅ 逗号分隔，无空格
- ❌ 不能用他人商标/App 名作为关键词

### What's New（4000 字符限制）
- ✅ 不能为空
- ✅ 首版可写 "Welcome to [App Name]"
- ✅ 真实描述用户可感知的变化

## 通过标准
- ✅ 所有字段长度合规
- ✅ App Name 不蹭品牌
- ✅ Description 末尾含法律链接
- ✅ Keywords 格式正确

## 违规示例
- ❌ Name 为 "WeChat for Business" → Guideline 5.2.1 知识产权
- ❌ Keywords 为 "微信,WeChat,淘宝,Taobao" → 蹭流量拒审
- ❌ Description 为空或全是 emoji → 拒审
- ⚠️ What's New 写 "修复若干"（只有三个字）→ 退回

## 修改建议
- 超长 → 精简到限制以内
- 蹭品牌 → 去掉第三方品牌名，用通用词替代
- 缺法律链接 → 在 Description 末尾补上 Privacy Policy + ToS URL

## 平台政策依据
- Guideline 2.3 - Accurate Metadata
- Guideline 4.3 - Spam
- Guideline 5.2.1 - Intellectual Property
