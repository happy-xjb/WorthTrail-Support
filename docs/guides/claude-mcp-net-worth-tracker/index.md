[HTML](https://worthtrail.app/guides/claude-mcp-net-worth-tracker/)

# Use Claude Code to read your portfolio and record a trade

Run Claude Code on the Mac that hosts WorthTrail, or use a nearby Windows PC or Mac on the same trusted Wi-Fi or Personal Hotspot as your iPhone or iPad. Keep WorthTrail in the foreground for the mobile session. Start with a read such as “What are my total assets and liabilities?” Enable recording when you want Claude Code to draft and apply ledger entries.

## Connect from the terminal

- On Mac, open Agent Access. On iPhone or iPad, start the session, permit Local Network access and stay on the Agent Access screen on trusted Wi-Fi or Personal Hotspot.
- On the computer use the URL and token displayed by WorthTrail. For the default Mac port the command below registers a user-scoped server. Substitute the phone’s displayed URL for a LAN session.
- In Claude Code open `/mcp` to inspect the connection. Ask for `get_net_worth` and `list_positions` before enabling writes.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## From the first read to a confirmed entry

Try “Which of my funds has a recorded cost?” Then enable Allow Agents to Record Changes and ask “Preview a purchase of 12 more units in this holding at 8.50 in its own currency.” Check the holding, execution date, price and cash account. After approval, Claude sends the same arguments with the code. Ask for the holding’s transaction list to check the result.

## Claude Desktop and remote connectors

The terminal command configures Claude Code. Anthropic’s remote custom connectors connect from its cloud, including when added in Desktop chat. A device-local HTTP endpoint requires a client runtime with a local route. Check which Claude surface is running the server connection before using a setup recipe. [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp) · [Anthropic connector requirements](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Frequently asked questions

### My phone shows an address but Claude cannot connect. What should I check?

Use the displayed LAN address and port, keep the screen open and use the current token. On a computer, 127.0.0.1 points to the computer itself.

Native transaction batches arrived on Mac in 1.4.64. iPhone and iPad LAN sessions arrived in 1.4.65. Rules checked against 1.4.69.

## Related guides

- [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/)
- [Enter a statement of historical trades in one reviewed batch](https://worthtrail.app/guides/bulk-investment-transactions/)
- [Record stock and fund transactions with Codex](https://worthtrail.app/guides/codex-investment-tracking/)
- [Investment transactions and cash](https://worthtrail.app/mcp/tools/transactions/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
