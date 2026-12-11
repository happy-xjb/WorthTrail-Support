[HTML](https://worthtrail.app/guides/ai-investment-tracker/)

# Record stock and fund trades with an AI assistant

Tell a connected assistant what you bought or sold. WorthTrail finds the effect on your investment journal and returns a preview. You decide whether to record it. The resulting holding sits alongside your cash, deposits and debts in net worth.

## Start with the contract note

For a stock purchase you need the holding, trade date and number of shares. Include the fill price and commission to track cost. For a mutual fund, use the confirmed units and dealing NAV on the confirmation. An amount debited from your bank alone may include a fee or cover an order still awaiting allocation.

## From a sentence to a recorded trade

- Enable Agent Access in WorthTrail and connect your client. Ask it to list positions. Match the symbol, currency and account tag. If this is a new holding, establish its opening position first.
- For an existing USD position, try “Record my June 2 purchase of 10 shares at $125, with a $1 commission. Show me the preview first.” The agent uses `record_buy` with your holding ID, quantity, price, fee and date. A linked cash account must be in USD.
- Check the 10-share increase and the fee. With ordinary shares and linked settlement, cash outflow is $1,251. Approve in the conversation. The client repeats the call with the confirmation code. Check the entry with `list_transactions`.

## A fund subscription and redemption

For an existing CNY fund, “Subscribe for 800 confirmed units at NAV 1.25, with a ¥2 fee” maps to `record_buy`. “Redeem 300 units at NAV 1.30, fee ¥1” maps to `record_sell`. Supply the actual execution dates. Review these separately or ask for one batch preview. Selling requires sufficient units on the trade date.

## Frequently asked questions

### Can my assistant read a screenshot?

That depends on the client and the file format. Ask it to extract a draft table and flag unreadable fields. WorthTrail MCP receives structured arguments. The app’s separate on-device screenshot importer creates holdings.

### Does it place a live order?

No. The change updates your personal ledger. Quotes can refresh independently. A broker login and order-routing connection are outside this workflow.

Native transaction batches arrived on Mac in 1.4.64. iPhone and iPad LAN sessions arrived in 1.4.65. Rules checked against 1.4.69.

## Related guides

- [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/)
- [Enter a statement of historical trades in one reviewed batch](https://worthtrail.app/guides/bulk-investment-transactions/)
- [Understand what changed your holdings and your returns](https://worthtrail.app/guides/investment-performance/)
- [Investment transactions and cash](https://worthtrail.app/mcp/tools/transactions/)
- [Investment tracking and MCP release history](https://worthtrail.app/changelog/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
