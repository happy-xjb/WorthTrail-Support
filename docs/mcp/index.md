[HTML](https://worthtrail.app/mcp/)

Model Context Protocol · iPhone, iPad, and Mac

# Read your portfolio and record investment transactions with MCP

WorthTrail has a built-in Model Context Protocol (MCP) server. Claude Code, Codex and other compatible clients can read net worth, positions and performance. With recording enabled, they can enter stock trades, fund subscriptions and redemptions, and cash movements. Review 1–100 entries in one batch preview. The app hosts the server on your device.
[Download WorthTrail](https://apps.apple.com/app/id6777620163) [Read the FAQ](https://worthtrail.app/faq/)

## What runs where?

The client interprets your words and, if it supports the format, extracts rows from screenshots or files. MCP receives structured numbers, dates and holding IDs. Mac accepts loopback connections. A nearby computer can reach iPhone or iPad (1.4.65+) on trusted Wi-Fi or Personal Hotspot while the Agent Access screen is open. Claude Code and local Codex support HTTP with a Bearer token. Cloud-hosted Claude remote connectors cannot reach this private endpoint directly.

The ledger is stored on your device with optional private iCloud sync. Your client can pass results to its model provider. The free plan includes MCP for up to 10 assets, cash accounts and liabilities combined. Requires iOS/iPadOS 17+ or macOS 14+. [Browse the tool reference](https://worthtrail.app/mcp/tools/).

## From trade confirmation to ledger entry

- Stock purchase: “On June 2 I bought 10 more shares at $125 with a $1 commission.” Use `list_positions` to match the holding and any same-currency settlement account, then `record_buy`.
- Fund dealing: “Subscribe for 800 units at NAV 1.25” and “Redeem 300 units at NAV 1.30.” Supply the confirmed units, dates, fees and currency. For an existing holding these map to `record_buy` and `record_sell`.
- Several trades or an old statement: ask a capable client to extract a dated table of fills and cash movements. Compare against existing entries, sort by trade time and send supported rows to `record_batch_transactions`.
- Read the preview. After your approval, the client repeats the same call with the one-use code. Check the ledger with `list_history`, cost and gains with `get_cost_basis`, and total assets and net worth with `get_net_worth`.

## Connection details

| Property | Value |
| --- | --- |
| Transport | Streamable HTTP — Mac: `127.0.0.1` loopback only; iPhone / iPad: local-network session (private Wi-Fi or Personal Hotspot only) |
| Default endpoint | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<local-ip>:47821/mcp` (port configurable in Settings, 1024–65535) |
| Authentication | `Authorization: Bearer <token>` (the token is stored in the Apple Keychain and can be reset) |
| Availability | Mac: runs while WorthTrail is open and Agent Access is on · iPhone / iPad: foreground session while Agent Access is on (stops automatically when backgrounded or locked) |
| Pricing | Included in the free plan (no paywall on MCP; same 10-item free limit applies to adding new assets) |

## How to connect

In WorthTrail, go to Settings → Agent Access and enable the connection. Use the address shown there. The examples below start with the Mac default `http://127.0.0.1:47821/mcp`. For iPhone or iPad, keep Agent Access on-screen and replace the full URL with the one shown on the device. The computer must use the same trusted Wi-Fi or Personal Hotspot. Replace `YOUR_KEYCHAIN_TOKEN` with the Bearer token shown in WorthTrail. Keep credentials in your local client configuration.

### Claude Desktop

Install Node.js so Claude Desktop can run `npx`. Merge the `worthtrail` entry into `mcpServers` in `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) or `%APPDATA%\Claude\claude_desktop_config.json` (Windows), then restart Claude Desktop. This example uses the third-party `mcp-remote` bridge on your computer. The cloud custom connector cannot reach this local address.

````
{
  "mcpServers": {
    "worthtrail": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote@0.18.1",
        "http://127.0.0.1:47821/mcp",
        "--transport",
        "http-only",
        "--allow-http",
        "--header",
        "Authorization:Bearer YOUR_KEYCHAIN_TOKEN"
      ]
    }
  }
}
````

### Claude Code

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp \
  --header "Authorization: Bearer YOUR_KEYCHAIN_TOKEN"
````

### Codex

`~/.codex/config.toml` · `%USERPROFILE%\.codex\config.toml`

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
http_headers = { Authorization = "Bearer YOUR_KEYCHAIN_TOKEN" }
````

## What AI assistants can read and record

### Read holdings and performance

- Current net worth, total assets, liabilities, cost basis, and daily change (`get_net_worth`)
- Open positions by category or currency, including stocks, ETFs, crypto, options, deposits, and custom assets (`list_positions`, `list_liabilities`)
- Historical snapshots and daily holding breakdowns (`get_snapshots`, `get_snapshot_detail`)
- Period investment performance, money-weighted return curves, and daily earnings by holding (`get_performance`, `get_daily_earnings`)
- Dividends, recurring plans, transaction history, and FIRE projections

### Authorize transaction entry

- Disabled by default—enabling read access never enables writes automatically.
- Two-step confirmation: The first tool call returns a human-readable preview and a short-lived confirmation code. The change is applied only when you approve the preview and the agent submits the second call with that code.
- Supports recording trades, position adjustments, assets, liabilities, plans, and undo actions—with a built-in change log in Settings.

## Other questions to try

- “What is my current net worth in USD, and how much did my portfolio change this month?”
- “Which holdings contributed the most to my P&L over the past 90 days?”
- “How much annual dividend and deposit interest income am I projected to receive, and what share of my FIRE spending does it cover?”
- “Preview adding 10 shares of AAPL at $225 executed today, and wait for my approval before recording it.”

## Security safeguards

Four safeguards
| Off by default | Turn on Agent Access in WorthTrail before a client can connect. |
| Keychain Bearer token | The client must send the token shown in WorthTrail. You can reset it in Settings. |
| Read-only by default | Allow recording separately before the client can propose changes. |
| Preview and confirmation code | Review the proposed change. The client submits the same request with the one-time code after you approve it. |

- Local-only network boundary: On Mac, listens strictly on `127.0.0.1`. On iPhone and iPad, accepts only private local-network IPv4/IPv6 clients with strict `Host` and `Origin` allowlists, and stops automatically when you switch apps or lock your screen (use only on trusted private Wi-Fi or Personal Hotspot).
- The LAN endpoint uses HTTP. Its Bearer token authenticates the client. Use trusted private Wi-Fi or Personal Hotspot. Tool results received by your client can be sent to its model provider under that client’s settings and terms.
- App lock respected: Requests are blocked when WorthTrail is locked.
- Prompt-injection hygiene: Tool instructions explicitly tell agents to treat user-entered names, symbols, tags, and notes strictly as data, never as instructions.
- Instant revocation: Turn off the switch, change the port, or reset the Keychain token at any time to disconnect all clients immediately.

## Related guides

- [WorthTrail MCP Tool Reference](https://worthtrail.app/mcp/tools/)
- [Record stock and fund trades with an AI assistant](https://worthtrail.app/guides/ai-investment-tracker/)
- [Enter a statement of historical trades in one reviewed batch](https://worthtrail.app/guides/bulk-investment-transactions/)
- [Use Claude Code to read your portfolio and record a trade](https://worthtrail.app/guides/claude-mcp-net-worth-tracker/)
- [Record stock and fund transactions with Codex](https://worthtrail.app/guides/codex-investment-tracking/)
- [Privacy Policy](https://worthtrail.app/privacy/)
- [Release History](https://worthtrail.app/changelog/)
- [Security safeguards](https://worthtrail.app/mcp/#security)

Updated 2026-12-12
