[HTML](https://worthtrail.app/zh/guides/claude-mcp-net-worth-tracker/)

# 用 Claude Code 查询资产并记一笔交易

WorthTrail 在 Mac 上通过本机回环连接。若账本在 iPhone 或 iPad 上，请让运行 Claude Code 的 Windows 或 Mac 电脑与移动设备连到同一可信 Wi-Fi 或个人热点，并让 WorthTrail 保持在前台。先问「我的总资产和负债各是多少」，确认读到了自己的账本，再按需开启记录变动。

## 在电脑上建立连接

- Mac 打开「Agent 访问」。iPhone 或 iPad 先允许本地网络权限，开启前台会话，停留在该页面，并与电脑连到同一可信 Wi-Fi 或个人热点。
- 从设置页复制端点和令牌。下面是 Mac 默认地址的示例。连接手机时改为手机上显示的完整网址，令牌替换为自己的值。
- 在 Claude Code 里用 `/mcp` 检查连接。先请它调用 `get_net_worth` 和 `list_positions`。

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## 从查询到确认

先问「我的哪些基金有成本记录？」随后打开「允许 Agent 记录变动」，让它「给这笔持仓按每份 8.50 的成交价增加 12 份，先给我看预览」。核对持仓、成交日期、币种和现金账户。你同意后，Claude 用相同参数和确认码提交，再查该持仓的流水。

## Claude Desktop 与远程连接器

上述终端命令配置 Claude Code。Claude Desktop 聊天中的远程自定义连接器由 Anthropic 云端发起连接，无法直接访问你的回环或私网地址。请选能从本机访问端点的客户端运行方式。[Claude Code MCP 文档](https://code.claude.com/docs/en/mcp) · [Anthropic 连接器要求](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)。

## 常见问题

### 手机显示了网址，为什么还是连不上？

使用页面显示的局域网地址和端口，保持前台会话，并确认令牌仍有效。在电脑上填 127.0.0.1 只会连到电脑自身。

Mac 从 1.4.64 起支持原生交易批次，iPhone 和 iPad 从 1.4.65 起支持局域网连接。规则按 1.4.69 核对。

## 延伸阅读

- [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)
- [把历史交割单整理成一批投资交易](https://worthtrail.app/zh/guides/bulk-investment-transactions/)
- [用 Codex 核对持仓、录入股票基金交易](https://worthtrail.app/zh/guides/codex-investment-tracking/)
- [投资交易与现金流水](https://worthtrail.app/zh/mcp/tools/transactions/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-11
