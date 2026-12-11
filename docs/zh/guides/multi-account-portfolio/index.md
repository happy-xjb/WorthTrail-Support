[HTML](https://worthtrail.app/zh/guides/multi-account-portfolio/)

# 把不同券商和基金平台的资产汇总到一处

可以把不同券商的股票、基金平台的份额、银行存款和贷款放在同一个总览里。账户标签标记每笔资产放在哪里，系统按主币种汇总市值。你决定何时更新持仓数量或补录交易。

## 按账户建立视图

- 创建一个账户标签组，为每个券商、银行或基金平台设置标签。每笔持仓和结算现金只录一次，贷款单独记在负债里。
- 同一只 ETF 在两个券商持有且成本不同，可以分成两笔持仓，各自加标签。通过 MCP 建仓时，先核对已有同代码持仓，再决定是否允许重复代码。
- 选择主币种，在总览看资产和负债，再按账户标签查看各组。自己两个现金账户之间的划转可以记作一笔关联转账。

## 两个账户怎么核对

把美元 ETF 和美元现金标记为「券商 A」，人民币基金和现金标记为「平台 B」。汇总用同一主币种，单笔仍能核对原币份额和成本。加入定存和未还贷款后，可查看家庭净资产。让 AI 先用 `list_tags` 找到账户标签组，再用 `get_allocation` 查看各账户的资产、负债和净额。

## 常见问题

### 券商里的新成交会自动出现吗？

你需要录入或导入成交。自动更新行情会重估已录入的持仓。可选的私人 iCloud 同步则在自己的 Apple 设备之间同步 WorthTrail 账本。

### 有没有单独查询券商账户的工具？

账户视图由标签组、持仓 ID 和现金账户 ID 组成。MCP 可以查询这些数据及分组汇总，没有券商登录接口。

本文按 WorthTrail 1.4.69 核对，适用于 iOS/iPadOS 17 及以上和 macOS 14 及以上。

## 延伸阅读

- [看清股票基金持仓、成本与交易盈亏](https://worthtrail.app/zh/guides/investment-performance/)
- [不绑定银行卡，如何在本机管理资产](https://worthtrail.app/zh/guides/no-bank-login-net-worth-tracker/)
- [让 AI 帮你记一笔股票或基金交易](https://worthtrail.app/zh/guides/ai-investment-tracker/)
- [资产、收益与历史快照](https://worthtrail.app/zh/mcp/tools/portfolio/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-11
