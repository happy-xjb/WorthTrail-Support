[HTML](https://worthtrail.app/guides/codex-investment-tracking/)

# Record stock and fund transactions with Codex

A local Codex client can read WorthTrail over Streamable HTTP and prepare transaction entries. Use a computer with access to the Mac loopback endpoint or to the iPhone or iPad’s active private-network session.

## Configure Codex on your computer

- Open Agent Access in WorthTrail. Copy the endpoint and place its token in the environment variable `WORTHTRAIL_MCP_TOKEN` available to your Codex process.
- Add the following to your Codex user config (`~/.codex/config.toml`). For an iPhone or iPad, use its displayed address instead of localhost. Keep credentials on your computer.
- Open a local Codex session and check `codex mcp list`. Ask it to list positions and their currencies before recording anything.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Preview a fund redemption

Ask “Match this statement to my fund under Broker B. Preview redemption of 50 units at 1.20, fee 0.50, in the fund’s currency.” Codex supplies the matched ID to `record_sell`. Check the execution date and remaining units. With recording enabled, approve the preview and ask Codex to verify the stored row.

For a local statement file, grant the client access only to the relevant file. Ask for a draft of ambiguous rows before sending any write calls. [Codex MCP configuration](https://developers.openai.com/codex/mcp/).

## Frequently asked questions

### Does connecting Codex give it trading authority?

It can query and, with recording enabled, update your WorthTrail ledger. The service holds no brokerage trading credentials.

### Why did a confirmed call expire?

Check the current session and token. Request a fresh preview, review the rows again and send the new code with unchanged arguments.

Native transaction batches arrived on Mac in 1.4.64. iPhone and iPad LAN sessions arrived in 1.4.65. Rules checked against 1.4.69.

## Related guides

- [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/)
- [Record stock and fund trades with an AI assistant](https://worthtrail.app/guides/ai-investment-tracker/)
- [Enter a statement of historical trades in one reviewed batch](https://worthtrail.app/guides/bulk-investment-transactions/)
- [Investment transactions and cash](https://worthtrail.app/mcp/tools/transactions/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
