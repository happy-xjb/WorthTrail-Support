[HTML](https://worthtrail.app/guides/multi-account-portfolio/)

# See holdings across brokers alongside cash and debt

You can track several brokers, a fund platform, deposits and a mortgage together without connecting any of those accounts. Account tags preserve where each position belongs. Market quotes and FX rates value the holdings you record.

## Set up an account view

- Create a tag group for accounts and a tag for each brokerage, bank or fund platform. Record each holding and settlement balance once. Add liabilities separately.
- Tag positions and cash with the corresponding account. If the same ETF is held at two brokers with different costs, keep two tagged positions. In MCP, check existing matches before choosing to allow a duplicate symbol.
- Choose your reporting currency. Review assets and liabilities in the overview, then compare account groups. Transfers between your tracked cash accounts can be recorded as one linked transfer.

## Example with two brokers

Place a USD ETF and its USD balance under Broker A. Tag a CNY fund and its cash under Broker B. The portfolio values both in your base currency. Add your deposit and outstanding loan to see household net worth. Use `list_tags` and `get_allocation` with the account tag group to read each group’s assets, liabilities and net value.

## Frequently asked questions

### Will my broker’s new trades appear automatically?

You record or import the trades. Automatic price updates change valuations. Optional private iCloud sync carries your WorthTrail data across your devices.

### Is there a separate brokerage-account connection tool?

Use account tags and the IDs of holdings and cash accounts. MCP can list these and their allocation. It does not log in to brokers.

Verified with WorthTrail 1.4.69 for iOS/iPadOS 17+ and macOS 14+.

## Related guides

- [Understand what changed your holdings and your returns](https://worthtrail.app/guides/investment-performance/)
- [Keep a personal investment ledger without linking your bank](https://worthtrail.app/guides/no-bank-login-net-worth-tracker/)
- [Record stock and fund trades with an AI assistant](https://worthtrail.app/guides/ai-investment-tracker/)
- [Portfolio, performance and snapshots](https://worthtrail.app/mcp/tools/portfolio/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
