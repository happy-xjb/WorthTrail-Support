[HTML](https://worthtrail.app/faq/)

Facts & Answers

# Net worth and investment tracking questions

Straightforward answers about WorthTrail’s privacy model, asset coverage, pricing, and local MCP server.

## How do I total assets across several investment platforms?

Record each position and cash balance once, tag it with its broker and view totals in your base currency. Net worth also deducts liabilities. [See holdings across brokers alongside cash and debt](https://worthtrail.app/guides/multi-account-portfolio/).

## Can I log stock and mutual fund trades and calculate gains?

Yes. Enter opening cost, executed units, prices and fees. Performance shows realized and unrealized results. A market value on its own does not establish cost. [Understand what changed your holdings and your returns](https://worthtrail.app/guides/investment-performance/).

## Can an AI assistant enter my trades?

Yes. A client turns your words, or a document it can read, into structured entries. WorthTrail previews the effect on positions and cash before you approve recording. [Record stock and fund trades with an AI assistant](https://worthtrail.app/guides/ai-investment-tracker/).

## Can MCP write multiple transactions at once?

Yes. The native batch tool accepts 1–100 rows and needs one approval for that batch. A failed preflight returns the affected rows without a confirmation code. [Enter a statement of historical trades in one reviewed batch](https://worthtrail.app/guides/bulk-investment-transactions/).

## Can I reconstruct years of historical trades?

Yes. Rebuild the opening holdings and balances, then reconcile dated statements in batches. Trades cannot precede the holding’s opening date. [Enter a statement of historical trades in one reviewed batch](https://worthtrail.app/guides/bulk-investment-transactions/).

## Can I track investments with Claude or Codex?

Yes. Connect a local Claude Code or Codex client to the built-in MCP server. It records ledger entries and has no access to order routing or funds at your broker. [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/).

## Does an AI write need my confirmation?

Yes. Enable recording and have the client show the preview. After approval it submits unchanged arguments with the one-use code. The result indicates undo eligibility. [WorthTrail MCP tool reference](https://worthtrail.app/mcp/tools/).

## Do I need to host a server?

No. WorthTrail listens on Mac loopback or hosts a foreground LAN session on iPhone or iPad. The client needs a local route to the device. [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/).

## Does WorthTrail require connecting a bank or brokerage account?

No. WorthTrail is intentionally built without bank login or Plaid. You record your positions, cash, deposits, and liabilities directly, while public market quotes and foreign exchange rates update automatically.

## Where is my portfolio data stored?

Your data is stored locally on your device using Apple SwiftData. Optional multi-device sync uses your personal Apple iCloud (CloudKit) private database. The developer does not run a server that collects or sees your portfolio, and the app contains no ads or third-party analytics SDKs.

## How does pricing work? Is there a one-time purchase?

Yes. The free tier includes all features for up to 10 items (assets, cash accounts, and liabilities combined). WorthTrail Pro removes the 10-item cap only: US$2.99/month, US$19.99/year, or US$49.99 one-time Lifetime (equalized across 175 App Store storefronts, e.g., ¥22/month, ¥148/year, ¥328 Lifetime in mainland China).

## What asset types and markets are supported?

WorthTrail tracks global stocks (US, HK, CN A-shares, TW, and international exchanges), ETFs, mutual funds, cryptocurrencies, options, fixed-term deposits (CDs, GICs, term deposits), supported bank wealth products, cash, custom manually valued assets (real estate, gold, private equity, bonds), and liabilities (mortgages, loans, credit cards). All currencies convert into your chosen base currency.

## Which market data providers does WorthTrail use?

You can enable, disable, and reorder data sources in Settings > Data Sources & Status, including Yahoo Finance, Webull, Binance, OKX, Sina Finance, TWSE, ExchangeRate-API, and supported bank wealth product feeds. Only the necessary symbol and currency queries are sent to the providers you enable.

## Does WorthTrail support dividends, FIRE, and rebalancing?

Yes. WorthTrail includes a dividend calendar with ex-date booking and tax-adjusted passive income, dividend growth and concentration analytics, a customizable FIRE dashboard (target, passive income coverage, projected date, and plan-to-age sustainability), recurring investment (DCA) plans, stock split adjustments, and a target allocation rebalancing calculator.

## How does the local MCP server work on Mac, iPhone, and iPad?

WorthTrail includes an optional local Streamable HTTP MCP server secured with an Apple Keychain Bearer token for Claude Code or Codex. On Mac it listens on localhost (`http://127.0.0.1:47821/mcp`); on iPhone and iPad it runs as a foreground local-network session over private Wi-Fi or Personal Hotspot (`http://<local-ip>:47821/mcp`) so AI agents on a nearby Windows or Mac computer can connect directly without installing anything extra. Write actions are disabled by default and always require a two-step preview and confirmation code. See the [Local MCP guide](https://worthtrail.app/mcp/).

## Can I export my data or back it up locally?

Yes. You can export password-encrypted local backups (and restore them anytime), as well as Excel (`.xlsx`) workbooks and PDF reports for archiving or external analysis.

## Which platforms are supported?

WorthTrail is available on iPhone, iPad, and Mac via the [Apple App Store](https://apps.apple.com/app/id6777620163). It is localized in 45+ languages. Android and web versions are not currently available.

Updated 2026-12-11
