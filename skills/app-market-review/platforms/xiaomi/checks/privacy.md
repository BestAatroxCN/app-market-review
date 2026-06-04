# 检查项: 隐私合规

## 小米差异（关键）

**隐私政策 URL 必须国内可访问。** 小米审核在国内网络环境下测试，如果隐私政策放在 GitHub Pages 且因墙无法访问 → 驳回。

- ✅ 推荐放 Gitee Pages、阿里云 OSS、腾讯云 COS 等国内 CDN
- ✅ 隐私政策 URL 不能是 .docx / .pdf 下载链接，必须是可在线查看的网页
- ⚠️ 如果 App 的隐私政策页面含 Google Analytics 等被墙脚本 → 可能加载超时被驳回

其他检查逻辑与华为一致，参考华为 privacy.md。

## 华为对比
华为对中国区 App 也有"隐私政策必须可访问"的要求，但小米在这点上执行更严格（审核环境在国内，被墙必驳回）。

## 平台政策依据
- [小米隐私保护审核要求](https://dev.mi.com/distribute/doc/details?pId=1321)
