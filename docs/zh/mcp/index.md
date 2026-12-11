[HTML](https://worthtrail.app/zh/mcp/)

Model Context Protocol · iPhone、iPad 与 Mac · 本地直连

# 用 MCP 查询资产、预览并录入投资交易

WorthTrail 内置本地 MCP 服务（Model Context Protocol）。Claude Code、Codex 等兼容客户端可查询净资产、股票基金持仓及收益。启用「允许 Agent 记录变动」后，还能记录买卖、基金申赎和现金流水，每批 1–100 笔，共用一次预览确认。无需另行部署服务器。
[下载 WorthTrail](https://apps.apple.com/cn/app/id6777620163) [查看常见问题](https://worthtrail.app/zh/faq/)

## 识别、连接和确认分别由谁负责？

AI 客户端解释自然语言，按其自身能力读取截图或交割单；MCP 接收数字、日期与持仓 ID。Mac 通过本机回环地址连接；iPhone、iPad（1.4.65 起）需停留在「Agent 访问」页面，由同一可信 Wi-Fi 或热点下的电脑连接。Claude Code 与本地 Codex 支持 HTTP 加 Bearer 令牌。Claude 云端远程连接器无法直接访问设备私网地址。

数据保存在本机，可选私人 iCloud 同步。客户端可能将查询结果发给其模型提供商。免费版包含 MCP，资产、现金和负债合计上限为 10 项。系统要求 iOS/iPadOS 17 或 macOS 14 及以上。[查看工具参考](https://worthtrail.app/zh/mcp/tools/)。

## 从成交凭证到记入账本

- 股票买入：告诉 AI「6 月 2 日买入已有持仓 10 股，每股 125 美元，佣金 1 美元」。它用 `list_positions` 匹配同币种账户，交给 `record_buy`。
- 基金申赎：把确认单上的份额和净值交给 AI，如「按 1.25 元申购 800 份」和「按 1.30 元赎回 300 份」。已有持仓分别用 `record_buy` 与 `record_sell`，标明各自日期和费用。
- 多笔或历史交割单：让能读取文件的客户端先整理时间、份额、成交价与费用。对照已有流水排重，按时间排列可支持的行，通过 `record_batch_transactions` 预览整批。
- 客户端展示预览，等你同意后带一次性确认码和原参数再次调用。只修改 WorthTrail 账本。用 `list_history` 回查记录、`get_cost_basis` 核对收益、`get_net_worth` 核对总资产及净资产。

## 连接规格

| 属性 | 说明 |
| --- | --- |
| 传输协议 | Streamable HTTP — Mac：仅本机回环 `127.0.0.1`；iPhone / iPad：局域网会话（仅限私人 Wi-Fi 或个人热点） |
| 默认地址 | Mac：`http://127.0.0.1:47821/mcp` · iPhone / iPad：`http://<局域网IP>:47821/mcp`（可在设置中修改端口，1024–65535） |
| 鉴权方式 | `Authorization: Bearer <token>`（存储在 Apple 钥匙串，随时可重置） |
| 运行条件 | Mac：打开 WorthTrail 且开启「Agent 访问」时运行 · iPhone / iPad：手动开启且 App 保持在前台时运行（切后台或锁屏自动停止） |
| 费用说明 | 免费版即完整包含（MCP 无付费墙；新增资产仍沿用免费版 10 项上限） |

## 如何连接

打开「设置 → Agent 访问」。Mac 本机使用下方默认地址；在 Windows 或 Mac 电脑连接 iPhone 或 iPad 时，用设置页显示的局域网地址替换网址。将令牌填入 Claude Code 请求头，或设置为启动 Codex 时可见的 `WORTHTRAIL_MCP_TOKEN` 环境变量。

### Claude Code

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp \
  --header "Authorization: Bearer YOUR_TOKEN"
````

### Codex (`~/.codex/config.toml`)

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## AI 助手可以查询与执行什么

### 读取持仓与收益

- 当前净资产、总资产、负债、持仓成本与今日变动（`get_net_worth`）
- 按分类或币种列出全部持仓，含股票、ETF、加密货币、期权、定存与自定义资产（`list_positions`、`list_liabilities`）
- 历史快照与单日持仓明细（`get_snapshots`、`get_snapshot_detail`）
- 阶段投资表现、资金加权收益曲线与按标的拆分的每日盈亏（`get_performance`、`get_daily_earnings`）
- 分红、定投计划、交易流水与 FIRE 测算

### 授权后记录交易

- 默认关闭——开启只读访问绝不会自动开放写入权限。
- 两步确认机制：首次工具调用仅返回可读预览与短时效确认码；只有你核对同意后，由 AI 携带该确认码发起第二次调用才会真正写入。
- 支持记录交易、持仓调整、新增资产/负债、定投计划及撤销操作，并在设置内保留完整变更日志。

## 还可以这样问

- “我目前的净资产折合人民币是多少？这个月整体变化了多少？”
- “过去 90 天里，哪几项持仓对我的盈亏贡献最大？”
- “预计我今年能收到多少税后股息和定存利息？能覆盖多少比例的 FIRE 年支出？”
- “先帮我预览今天以 225 美元买入 10 股 AAPL 的记录，等我确认后再写入。”

## 安全模型

- 本地网络边界隔离：Mac 端仅监听 `127.0.0.1` 本机回环；iPhone / iPad 端仅放行同一私网/局域网 IP 来源并强校验 `Host` 与 `Origin` 白名单，切到后台或锁屏即自动停止监听（请仅在可信的私人 Wi-Fi 或个人热点下使用）。
- 局域网端点使用 HTTP，Bearer 令牌用于鉴权。请在可信私人 Wi-Fi 或个人热点上使用。AI 客户端收到的结果可能发往其模型服务商，具体取决于客户端设置与服务条款。
- 遵循应用锁状态：当 WorthTrail 处于锁屏状态时，所有请求都会被拒绝。
- 提示词注入防护：工具说明会明确要求 AI 将用户录入的名称、代码、标签和备注严格视为纯数据，绝不当作指令执行。
- 随时一键撤销：关闭开关、修改端口或重置钥匙串 Token，即可立即断开全部客户端连接。

## 延伸阅读

- [WorthTrail MCP 工具参考](https://worthtrail.app/zh/mcp/tools/)
- [让 AI 帮你记一笔股票或基金交易](https://worthtrail.app/zh/guides/ai-investment-tracker/)
- [把历史交割单整理成一批投资交易](https://worthtrail.app/zh/guides/bulk-investment-transactions/)
- [用 Claude Code 查询资产并记一笔交易](https://worthtrail.app/zh/guides/claude-mcp-net-worth-tracker/)
- [用 Codex 核对持仓、录入股票基金交易](https://worthtrail.app/zh/guides/codex-investment-tracking/)
- [隐私政策](https://worthtrail.app/zh/privacy/)
- [投资记账与 MCP 更新记录](https://worthtrail.app/zh/changelog/)
- [安全模型](https://worthtrail.app/zh/mcp/#security)

最后更新 2026-12-11
