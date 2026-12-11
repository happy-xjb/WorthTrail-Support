[HTML](https://worthtrail.app/guides/bulk-investment-transactions/)

# Enter a statement of historical trades in one reviewed batch

An assistant can read a statement you share, prepare rows and call WorthTrail’s native batch tool. One approval covers 1–100 rows. Use the CSV and on-device screenshot importers when you have a list of current holdings.

## Choose the right starting point

A holdings CSV or screenshot gives you positions, quantities and costs at one point in time. Use Batch Import to map columns or review the locally recognised holdings. A contract note or broker statement has dated fills and cash movements. Give that file to a client that can read it and ask for a dated table. WorthTrail MCP accepts transaction objects. It has no statement-file upload argument.

## Rebuild the ledger in date order

- Start with the opening holdings and cash actually held before the first row. Match currencies and account tags. Check existing history for rows already entered. A current holdings snapshot plus the same historical buys would double-count units.
- Have the client sort by trade time and show units, execution price, fees, currency and settlement account. Keep unrecognised lines aside. Omit a separate commission row if the same fee is already on a trade.
- Send up to 100 rows to `record_batch_transactions`. It understands `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` and `cash_transfer`. Dividends use separate dividend or reconciliation tools.
- Compare the preview to the statement, approve the whole batch and check holdings and closing cash. More than 100 rows need multiple approvals. Use smaller successive batches if a row depends on an earlier change that has yet to be recorded.

## Worked example

A statement lists a purchase of five ETF units at $80, a separate $2 custody charge and $4 of cash interest. On an existing holding and matching cash account, these become a buy settled for $400, a cash fee and cash interest. The expected cash change is −$398. The client submits the rows in the order you checked.

## Errors and safe retries

A rejected preview identifies row indexes and returns no code. Correct the rows and preview again. On a commit error the batch handler restores the prior portfolio state. An accepted batch has one change ID for undo. A timeout can hide a successful commit. Check agent changes and transaction history before submitting again. This tool has no general duplicate key or crash-durability guarantee across separate batches.

## Frequently asked questions

### Can I enter trades from several years ago?

Yes, within the ledger’s date rules. A trade cannot precede the holding’s opening date. Reconstruct the opening position, check dates and reconcile each statement period before proceeding.

### Does one confirmation cover the entire file?

It covers exactly one submitted batch with the same arguments. A file can require several batches or other tools, each with its own preview.

Native transaction batches arrived on Mac in 1.4.64. iPhone and iPad LAN sessions arrived in 1.4.65. Rules checked against 1.4.69.

## Related guides

- [Record stock and fund trades with an AI assistant](https://worthtrail.app/guides/ai-investment-tracker/)
- [Investment transactions and cash](https://worthtrail.app/mcp/tools/transactions/)
- [Dividends and statement reconciliation](https://worthtrail.app/mcp/tools/income/)
- [Use Claude Code to read your portfolio and record a trade](https://worthtrail.app/guides/claude-mcp-net-worth-tracker/)
- [Record stock and fund transactions with Codex](https://worthtrail.app/guides/codex-investment-tracking/)
- [Investment tracking and MCP release history](https://worthtrail.app/changelog/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
