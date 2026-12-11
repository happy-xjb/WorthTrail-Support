[HTML](https://worthtrail.app/guides/investment-performance/)

# Understand what changed your holdings and your returns

WorthTrail shows what you own today and how it performed over time. Opening cost and priced trades support cost-basis reporting. Daily records and cash flows support the earnings calendar and performance curve.

## Read a sale against the remaining holding

Start with 10 shares at a recorded cost of $100 each. Sell four for $110 each with a $2 sale fee. With no other adjustments, the realized gain is $38. Six shares remain. At a quote of $110 their unrealized gain is $60. Later quote changes affect the open six shares.

## Find the figures

- Enter the opening units and cost, then record buys and sells with the actual prices and fees. A quantity-only sale cannot establish a realized gain.
- Open Performance to review the cost breakdown, calendar or period curve. Check that the date range and scope match the question.
- Through MCP ask for `get_cost_basis` for costed holdings and closed results, or `get_daily_earnings` for calendar P&L. Use `get_performance` with `range: 1M` for a monthly view.

## Separate investment return from money added

A deposit raises the account balance. The earnings calculation adjusts for capital flows. A change in net worth can also include liabilities and exchange-rate movements. Check the base currency, price history and reporting period when reconciling figures.

## Frequently asked questions

### Why is a gain missing?

Holdings without a recorded cost can still have a market value. The cost report identifies positions with cost. A period change can be unavailable when there is insufficient history.

Verified with WorthTrail 1.4.69 for iOS/iPadOS 17+ and macOS 14+.

## Related guides

- [See holdings across brokers alongside cash and debt](https://worthtrail.app/guides/multi-account-portfolio/)
- [Record stock and fund trades with an AI assistant](https://worthtrail.app/guides/ai-investment-tracker/)
- [Portfolio, performance and snapshots](https://worthtrail.app/mcp/tools/portfolio/)
- [Investment tracking and MCP release history](https://worthtrail.app/changelog/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
