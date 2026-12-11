[HTML](https://worthtrail.app/zh/guides/codex-investment-tracking/)

# 用 Codex 核对持仓、录入股票基金交易

在本机运行的 Codex 可以通过 Streamable HTTP 查询 WorthTrail，也可以在授权后记录交易。电脑需要能访问本机 Mac 的回环地址，或 iPhone、iPad 正在运行的局域网会话。

## 配置本地 Codex

- 打开 WorthTrail 的「Agent 访问」，复制端点，把令牌放入启动 Codex 时可读取的环境变量 `WORTHTRAIL_MCP_TOKEN`。
- 在用户配置文件 `~/.codex/config.toml` 中加入下方配置。连接 iPhone 或 iPad 时，将本机地址改为设备上显示的地址。令牌保存在自己的电脑上。
- 用 `codex mcp list` 检查配置，在本地会话中让 Codex 列出持仓与币种，先验证读取。

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## 预览一笔基金赎回

例如「找到平台 B 里的这只基金，按 1.20 元预览赎回 50 份，手续费 0.50 元」。Codex 用匹配到的 ID 调用 `record_sell`。检查成交日期、剩余份额和结算账户。允许写入后，在对话中明确确认，最后让它回查流水。

如需解析交割单，可将相关文件交给能读取该格式的客户端，先让它列出有疑问的行。[Codex MCP 配置文档](https://developers.openai.com/codex/mcp/)。

## 常见问题

### 连接后能操作真实证券账户吗？

只能查询和更新你授权访问的 WorthTrail 账本。该服务没有券商下单权限。

### 确认码过期怎么办？

检查会话与令牌，重新请求预览，核对后再用新确认码和原参数提交。

Mac 从 1.4.64 起支持原生交易批次，iPhone 和 iPad 从 1.4.65 起支持局域网连接。规则按 1.4.69 核对。

## 延伸阅读

- [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)
- [让 AI 帮你记一笔股票或基金交易](https://worthtrail.app/zh/guides/ai-investment-tracker/)
- [把历史交割单整理成一批投资交易](https://worthtrail.app/zh/guides/bulk-investment-transactions/)
- [投资交易与现金流水](https://worthtrail.app/zh/mcp/tools/transactions/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-12
