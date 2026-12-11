[HTML](https://worthtrail.app/zh/faq/)

产品说明与答疑

# 净资产与投资记账常见问题

关于隐私架构、资产覆盖、收费方式、分红与 FIRE 计算以及本地 MCP 服务的直接解答。

## 我的股票基金分布在多个平台，怎样统计总资产？

为各券商或平台建立账户标签，把持仓和现金分别录入一次，按主币种汇总。净资产会再扣除负债。 [把不同券商和基金平台的资产汇总到一处](https://worthtrail.app/zh/guides/multi-account-portfolio/)。

## 能记录股票和基金交易并计算盈亏吗？

可以。录入期初成本、买卖份额、成交价和费用后，在盈亏表现查看已实现和浮动盈亏。有市值但缺少成本时不会推算成本收益。 [看清股票基金持仓、成本与交易盈亏](https://worthtrail.app/zh/guides/investment-performance/)。

## AI 能帮我录入成交吗？

可以。客户端把自然语言或其能读取的凭证整理成结构化交易，WorthTrail 预览持仓和现金的变化。你确认后才写入。 [让 AI 帮你记一笔股票或基金交易](https://worthtrail.app/zh/guides/ai-investment-tracker/)。

## MCP 能同时录入多笔交易吗？

能。原生批量工具每次接收 1–100 行，整批只需一次确认。任一行预检失败就返回错误行，不给出确认码。 [把历史交割单整理成一批投资交易](https://worthtrail.app/zh/guides/bulk-investment-transactions/)。

## 可以补录过去几年的交割单吗？

可以。先还原期初持仓和余额，按成交时间核对、分批录入。成交不能早于该持仓的开始时间。 [把历史交割单整理成一批投资交易](https://worthtrail.app/zh/guides/bulk-investment-transactions/)。

## 能用 Claude 或 Codex 记账吗？

能。本地 Claude Code 或 Codex 连接 App 内置的 MCP 即可查询。开户、下单和资金划转指令不会发送到真实券商。 [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)。

## AI 写入是否要确认？

要。先打开「允许 Agent 记录变动」，让客户端展示预览。你同意后，它用相同参数和一次性码提交。提交结果会说明能否撤销。 [WorthTrail MCP 工具参考](https://worthtrail.app/zh/mcp/tools/)。

## 需要自行部署 MCP 服务器吗？

无需部署。Mac 监听本机，iPhone 和 iPad 可让同一可信私网的电脑连接前台会话。客户端必须能从本地网络到达该设备。 [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)。

## WorthTrail 需要绑定银行卡或券商账号吗？

不需要。WorthTrail 专门为不想授权银行或券商登录凭证的用户设计。你可以直接记录持仓、现金、定存和负债，公开市场的股价、币价和汇率会自动更新。

## 我的资产数据存在哪里？开发者能看到吗？

所有数据默认使用 Apple SwiftData 保存在你的设备本地。开启 iCloud 同步后，同步数据仅存在你个人的 Apple CloudKit 私有数据库中。开发者不运营接收你资产数据的服务器，App 内没有任何广告或第三方分析 SDK。

## 怎么收费？支持一次性买断吗？

免费版开放全部功能，可记录最多 10 项（资产、现金账户与负债合计）。Pro 仅解除数量限制，中国大陆参考价为 ¥22/月、¥148/年，或 ¥328 一次买断。 各地区价格可能因 App Store 汇率与税费调整，具体以当地 App Store 实际显示为准。

## 支持哪些资产类型、市场和币种？

支持美股、港股、A股、台股及全球股票、ETF、基金、加密货币、期权、定期存款与大额存单、支持的部分银行理财产品、现金、房产/黄金/债券等自定义资产，以及房贷、消费贷和信用卡等负债。所有外币资产会自动按汇率折算为你设定的主币种。

## 行情数据来自哪里？

你可以在 App 的设置 > 数据源与状态中自由开启、关闭和排序数据源，包括 Yahoo Finance、新浪财经、微牛、Binance、OKX、TWSE、ExchangeRate-API 及支持的部分银行理财数据源。查询行情时仅会向你启用的数据源发送必要的代码与币种请求。

## 支持分红、定投、再平衡和 FIRE 测算吗？

全部支持。包括分红日历、税后被动收入与集中度分析、定投计划、目标配置与再平衡测算、拆股自动调整，以及可自定义年支出、提取率和规划年龄的 FIRE 进度与资产够用多久估算。

## 本地 MCP 服务在 Mac 和 iPhone / iPad 上怎么用？安全吗？

WorthTrail 内置可选的本地 MCP 服务，可连接 Claude Code、Codex 等兼容客户端。Mac 端通过同一台 Mac 的本机回环连接，默认地址为 `http://127.0.0.1:47821/mcp`。iPhone 和 iPad 支持前台局域网会话，同一可信 Wi-Fi 或个人热点内的 Windows 或 Mac 电脑可直接连接。服务使用 Apple 钥匙串存储的 Bearer Token 鉴权，无需 WorthTrail 云端中转。「Agent 访问」默认关闭，写入需单独授权并预览确认。详情见[本地 MCP 接入指南](https://worthtrail.app/zh/mcp/)。

## 支持导出和备份吗？

支持。你可以导出带密码加密的本地备份文件并随时恢复，也可以导出 Excel（`.xlsx`）工作簿和 PDF 报告，方便归档或进一步分析。

## 支持哪些设备和系统？

支持 iPhone、iPad 与 Mac，可在 [Apple App Store](https://apps.apple.com/cn/app/id6777620163) 下载，内置 44 种语言。目前暂不提供 Android 或网页版。

## WorthTrail 适合哪些人？

如果你用 iPhone、iPad 或 Mac，想在不交出银行或券商登录凭据的情况下汇总跨市场、多币种资产，或希望保留一次买断的选择，WorthTrail 适合你。如果你依赖 Plaid 自动同步流水、需要日常预算管理，或必须使用 Android 或网页版，WorthTrail 暂不提供这些能力。

最后更新 2026-12-12
