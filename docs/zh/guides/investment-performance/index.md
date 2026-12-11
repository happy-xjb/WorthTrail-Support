[HTML](https://worthtrail.app/zh/guides/investment-performance/)

# 看清股票基金持仓、成本与交易盈亏

持仓告诉你现在有多少，成本和已成交记录用来计算赚亏。WorthTrail 将卖出的已实现盈亏、剩余持仓的浮动盈亏和按日累计的期间收益分别展示。

## 卖出后还剩多少成本

假设 10 股的单位成本为 100 美元，按每股 110 美元卖出 4 股，卖出手续费 2 美元。在没有其他调整的情况下，这笔已实现收益是 38 美元。剩下 6 股，若报价仍为 110 美元，浮动收益为 60 美元。后续股价影响的是剩余持仓。

## 从账本找到相应数字

- 填好期初份额和成本，按实际成交价、手续费记录买卖。只有数量的卖出记录无法计算该次已实现收益。
- 打开「盈亏表现」，按需要查看成本、收益日历或期间曲线。对比时确认统计范围、日期与币种一致。
- 通过 MCP，`get_cost_basis` 可以查看有成本记录的持仓与已平仓结果；`get_daily_earnings` 查看日历盈亏；`get_performance` 选 `1M` 可查近一个月表现。

## 入金之后为什么净资产和收益不同

新增本金会提高余额，计算期间收益时会调整资金流入流出的影响。净资产还会受到负债和外币折算的影响。与券商核对时，同时检查币种、历史价格是否齐全和报告期间。

## 常见问题

### 为什么有市值却没有盈亏？

没有记录成本的资产可以有市值，但不能据此推算买入成本。成本页会单列有成本的持仓；历史记录不足时，区间变化也可能为空。

本文按 WorthTrail 1.4.69 核对，适用于 iOS/iPadOS 17 及以上和 macOS 14 及以上。

## 延伸阅读

- [把不同券商和基金平台的资产汇总到一处](https://worthtrail.app/zh/guides/multi-account-portfolio/)
- [让 AI 帮你记一笔股票或基金交易](https://worthtrail.app/zh/guides/ai-investment-tracker/)
- [资产、收益与历史快照](https://worthtrail.app/zh/mcp/tools/portfolio/)
- [投资记账与 MCP 更新记录](https://worthtrail.app/zh/changelog/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-11
