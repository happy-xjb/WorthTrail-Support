[HTML](https://worthtrail.app/zh/mcp/tools/)

# WorthTrail MCP 工具参考

本参考依据 WorthTrail 1.4.69 的 `tools/list` 生成。按任务选择工具；先从查询结果取得本账本的持仓或现金账户 ID，再构造写入请求。

## 按任务查工具

- [资产、收益与历史快照](https://worthtrail.app/zh/mcp/tools/portfolio/) (19) [`create_snapshot`](https://worthtrail.app/zh/mcp/tools/portfolio/#create_snapshot), [`delete_snapshots`](https://worthtrail.app/zh/mcp/tools/portfolio/#delete_snapshots), [`get_allocation`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_allocation), [`get_asset_history`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_asset_history), [`get_cost_basis`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_cost_basis), [`get_daily_earnings`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_daily_earnings), [`get_data_status`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_data_status), [`get_drawdown`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_drawdown), [`get_exchange_rates`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_exchange_rates), [`get_fire`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_fire), [`get_net_worth`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_net_worth), [`get_performance`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_performance), [`get_snapshot_detail`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_snapshot_detail), [`get_snapshots`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_snapshots), [`list_liabilities`](https://worthtrail.app/zh/mcp/tools/portfolio/#list_liabilities), [`list_positions`](https://worthtrail.app/zh/mcp/tools/portfolio/#list_positions), [`list_snapshot_records`](https://worthtrail.app/zh/mcp/tools/portfolio/#list_snapshot_records), [`set_base_currency`](https://worthtrail.app/zh/mcp/tools/portfolio/#set_base_currency), [`update_fire_settings`](https://worthtrail.app/zh/mcp/tools/portfolio/#update_fire_settings)
- [投资交易与现金流水](https://worthtrail.app/zh/mcp/tools/transactions/) (15) [`correct_holding`](https://worthtrail.app/zh/mcp/tools/transactions/#correct_holding), [`delete_transaction`](https://worthtrail.app/zh/mcp/tools/transactions/#delete_transaction), [`list_history`](https://worthtrail.app/zh/mcp/tools/transactions/#list_history), [`list_transactions`](https://worthtrail.app/zh/mcp/tools/transactions/#list_transactions), [`record_batch_transactions`](https://worthtrail.app/zh/mcp/tools/transactions/#record_batch_transactions), [`record_buy`](https://worthtrail.app/zh/mcp/tools/transactions/#record_buy), [`record_cash_change`](https://worthtrail.app/zh/mcp/tools/transactions/#record_cash_change), [`record_cash_fee`](https://worthtrail.app/zh/mcp/tools/transactions/#record_cash_fee), [`record_cash_interest`](https://worthtrail.app/zh/mcp/tools/transactions/#record_cash_interest), [`record_cash_transfer`](https://worthtrail.app/zh/mcp/tools/transactions/#record_cash_transfer), [`record_corporate_action`](https://worthtrail.app/zh/mcp/tools/transactions/#record_corporate_action), [`record_sell`](https://worthtrail.app/zh/mcp/tools/transactions/#record_sell), [`record_unit_yield`](https://worthtrail.app/zh/mcp/tools/transactions/#record_unit_yield), [`update_cash_transaction`](https://worthtrail.app/zh/mcp/tools/transactions/#update_cash_transaction), [`update_transaction`](https://worthtrail.app/zh/mcp/tools/transactions/#update_transaction)
- [持仓、现金账户与标签](https://worthtrail.app/zh/mcp/tools/assets/) (17) [`add_cash_account`](https://worthtrail.app/zh/mcp/tools/assets/#add_cash_account), [`add_manual_asset`](https://worthtrail.app/zh/mcp/tools/assets/#add_manual_asset), [`add_market_asset`](https://worthtrail.app/zh/mcp/tools/assets/#add_market_asset), [`add_market_assets`](https://worthtrail.app/zh/mcp/tools/assets/#add_market_assets), [`close_position`](https://worthtrail.app/zh/mcp/tools/assets/#close_position), [`delete_asset`](https://worthtrail.app/zh/mcp/tools/assets/#delete_asset), [`delete_asset_price`](https://worthtrail.app/zh/mcp/tools/assets/#delete_asset_price), [`delete_tag_group`](https://worthtrail.app/zh/mcp/tools/assets/#delete_tag_group), [`list_asset_prices`](https://worthtrail.app/zh/mcp/tools/assets/#list_asset_prices), [`list_closed_positions`](https://worthtrail.app/zh/mcp/tools/assets/#list_closed_positions), [`list_deleted_records`](https://worthtrail.app/zh/mcp/tools/assets/#list_deleted_records), [`list_tags`](https://worthtrail.app/zh/mcp/tools/assets/#list_tags), [`record_asset_price`](https://worthtrail.app/zh/mcp/tools/assets/#record_asset_price), [`save_tag_group`](https://worthtrail.app/zh/mcp/tools/assets/#save_tag_group), [`search_assets`](https://worthtrail.app/zh/mcp/tools/assets/#search_assets), [`update_asset`](https://worthtrail.app/zh/mcp/tools/assets/#update_asset), [`update_closing_record`](https://worthtrail.app/zh/mcp/tools/assets/#update_closing_record)
- [分红与账单对账](https://worthtrail.app/zh/mcp/tools/income/) (12) [`get_dividend_forecast`](https://worthtrail.app/zh/mcp/tools/income/#get_dividend_forecast), [`get_dividend_settings`](https://worthtrail.app/zh/mcp/tools/income/#get_dividend_settings), [`get_reconciliation`](https://worthtrail.app/zh/mcp/tools/income/#get_reconciliation), [`list_dividend_events`](https://worthtrail.app/zh/mcp/tools/income/#list_dividend_events), [`list_dividends`](https://worthtrail.app/zh/mcp/tools/income/#list_dividends), [`record_reconciliation`](https://worthtrail.app/zh/mcp/tools/income/#record_reconciliation), [`record_statement_dividend`](https://worthtrail.app/zh/mcp/tools/income/#record_statement_dividend), [`set_dividend_basis_tag_group`](https://worthtrail.app/zh/mcp/tools/income/#set_dividend_basis_tag_group), [`set_dividend_ignored`](https://worthtrail.app/zh/mcp/tools/income/#set_dividend_ignored), [`update_dividend_default`](https://worthtrail.app/zh/mcp/tools/income/#update_dividend_default), [`update_dividend_record`](https://worthtrail.app/zh/mcp/tools/income/#update_dividend_record), [`update_dividend_setting`](https://worthtrail.app/zh/mcp/tools/income/#update_dividend_setting)
- [负债、定存与定期计划](https://worthtrail.app/zh/mcp/tools/plans/) (16) [`add_liability`](https://worthtrail.app/zh/mcp/tools/plans/#add_liability), [`delete_liability`](https://worthtrail.app/zh/mcp/tools/plans/#delete_liability), [`list_liability_transactions`](https://worthtrail.app/zh/mcp/tools/plans/#list_liability_transactions), [`list_plan_occurrences`](https://worthtrail.app/zh/mcp/tools/plans/#list_plan_occurrences), [`list_recurring_plans`](https://worthtrail.app/zh/mcp/tools/plans/#list_recurring_plans), [`list_term_deposit_events`](https://worthtrail.app/zh/mcp/tools/plans/#list_term_deposit_events), [`list_term_deposits`](https://worthtrail.app/zh/mcp/tools/plans/#list_term_deposits), [`open_term_deposit`](https://worthtrail.app/zh/mcp/tools/plans/#open_term_deposit), [`record_liability_increase`](https://worthtrail.app/zh/mcp/tools/plans/#record_liability_increase), [`record_liability_repayment`](https://worthtrail.app/zh/mcp/tools/plans/#record_liability_repayment), [`save_investment_plan`](https://worthtrail.app/zh/mcp/tools/plans/#save_investment_plan), [`save_repayment_plan`](https://worthtrail.app/zh/mcp/tools/plans/#save_repayment_plan), [`set_liability_balance`](https://worthtrail.app/zh/mcp/tools/plans/#set_liability_balance), [`set_plan_state`](https://worthtrail.app/zh/mcp/tools/plans/#set_plan_state), [`settle_term_deposit`](https://worthtrail.app/zh/mcp/tools/plans/#settle_term_deposit), [`update_liability`](https://worthtrail.app/zh/mcp/tools/plans/#update_liability)
- [期权合约与交割](https://worthtrail.app/zh/mcp/tools/options/) (4) [`add_option_position`](https://worthtrail.app/zh/mcp/tools/options/#add_option_position), [`record_option_assignment`](https://worthtrail.app/zh/mcp/tools/options/#record_option_assignment), [`record_option_expiration`](https://worthtrail.app/zh/mcp/tools/options/#record_option_expiration), [`search_option_chain`](https://worthtrail.app/zh/mcp/tools/options/#search_option_chain)
- [Agent 变更日志与备份](https://worthtrail.app/zh/mcp/tools/access/) (4) [`get_backup_status`](https://worthtrail.app/zh/mcp/tools/access/#get_backup_status), [`list_agent_changes`](https://worthtrail.app/zh/mcp/tools/access/#list_agent_changes), [`undo_agent_change`](https://worthtrail.app/zh/mcp/tools/access/#undo_agent_change), [`upload_backup`](https://worthtrail.app/zh/mcp/tools/access/#upload_backup)

## 连接、权限与返回结果

开启 Agent 访问，解锁 App，等待数据加载。Mac 使用回环地址，iPhone 或 iPad 使用设置页显示的前台局域网地址。每次 POST 到 `/mcp` 均需当前 Bearer 令牌，写入另需「允许 Agent 记录变动」。`tools/list` 可列出全部定义，写入权限决定能否执行。免费版的 10 项上限对新建资产、现金和负债生效，已有持仓上的交易笔数不占此额度。

调用示例展示 JSON-RPC `tools/call` 的 `params`。示例 UUID、日期和金额为演示值，请替换成自己查询的对象和真实成交信息。成功查询的 JSON 在 `result.structuredContent`，同时提供 `content` 文本。读工具的用途说明列出所返回的数据。可翻页的工具用 `next_offset` 继续查询，直至为空。

写工具第一次返回 `status: needs_confirmation`、`preview`、`confirmation`、`expires_in_seconds`。客户端展示预览，等你同意后，用相同工具、相同参数附上一次性码。默认 10 分钟，可设 2、5、10、30 或 60 分钟。确认由客户端向用户取得，服务端校验令牌、开关、参数和确认码，不弹出独立的券商或设备授权单。成功通常返回 `status: recorded`、预览、`change_id` 和 `can_undo`；撤销本身没有新的变更 ID。

无效令牌会收到 HTTP 401，被拒绝的来源或 Host 会收到 403。工具参数或锁定错误在 `result.isError` 与文本消息中，未注册的工具名是 JSON-RPC −32602。批量预检失败还须检查结构化的 `status`。修正参数后重新预览，过期或已使用的码不可重用。

HTTP 请求体上限为 1 MiB，超出时返回 413。交易的行数上限还会单独校验。

## 日期、币种与条件参数

交易金额、单价、数量和费用用 JSON 数字，不附币种符号。币种使用支持的 ISO 代码；读取汇总默认用主币种。买卖使用持仓原币，现金结算须为同币种。交易日期可用带偏移的 ISO 8601；省略偏移按设备本地时间解释；仅给 YYYY-MM-DD 按当天当地中午。查询的起止日用 YYYY-MM-DD。账单对账支持 IANA 时区。百分比按小数填写，0.05 表示 5%。

表格标出顶层必填项、嵌套对象和 Schema 声明的限制。省略字段时，表格说明的默认值或该工具的业务规则生效。例如新建计划须指定频率，CUSTOM 区间须同时提供两端，定存期限三选一。各工具适用资产见用途与参数说明。设备实际版本可在 `initialize` 的 `serverInfo.version` 中核对。[机器可读的全部输入 Schema 与权限标记](https://worthtrail.app/mcp/tools/schema.json)。

原始 Schema 的 currency 通用说明有两处需按工具理解。search_assets 的 currency 是可选的搜索筛选，省略时不限定币种。账单分红省略 currency 时使用该持仓的币种，包含对账批次内的股息。参数表按处理器行为说明，下载的 Schema 保留服务实际返回的字段定义。

## 批量、失败与幂等

`record_batch_transactions` 接收 1–100 个对象，每行有 `type` 及对应单笔工具的参数。支持 `buy`、`sell`、`cash_change`、`cash_interest`、`cash_fee`、`cash_transfer`。顺序由调用者提供，不自动按日期排序。一行失败会返回 `validation_failed`、从 0 起的行号、明细与错误，无确认码。整批确认后顺序提交；处理中抛错会恢复之前的组合状态。一个成功批次对应一个可整体撤销的变更。不能据此推断跨文件、跨批次或进程崩溃时的数据库原子性。

普通买卖和批量流水没有通用的外部交易 ID、去重或幂等键。确认码防止同码重放；重新预览同一流水仍可能重复入账。响应丢失时先查日志与流水。分红账单的 `reference` 和对账工具的 `batch_id` 有专用重试语义：相同内容可返回 `already_recorded` 和 `operation_id`，内容不同会拒绝。对账的每个明细数组最多 1,000 行。批量建仓 `add_market_assets` 每次最多 50 笔，使用独立的同代码检查。

## 一笔买入的完整确认流程

前提是该示例 ID 已替换为实际持仓 ID，建仓早于成交日。先发预览请求。

````
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "record_buy",
    "arguments": {
      "asset_id": "00000000-0000-4000-8000-000000000001",
      "quantity": 10,
      "price": 125,
      "fee": 1,
      "date": "2026-06-02T10:30:00-04:00"
    }
  }
}
````

查看 structuredContent.preview 中的数量、价格、费用、成交时间和持仓变化。用户同意后，把 CODE_FROM_PREVIEW 替换为上次响应中尚有效的 confirmation 值。资产 ID 和交易参数保持一致。

````
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "record_buy",
    "arguments": {
      "asset_id": "00000000-0000-4000-8000-000000000001",
      "quantity": 10,
      "price": 125,
      "fee": 1,
      "date": "2026-06-02T10:30:00-04:00",
      "confirmation": "CODE_FROM_PREVIEW"
    }
  }
}
````

成功后核对 status 与 change_id，再用 list_transactions 查询同一 asset_id。批量调用采用同样的两步流程，items 数组与行顺序也须一致。

## 支持的币种代码

AED · AFN · ALL · AMD · AOA · ARS · AUD · AZN · BAM · BBD · BDT · BHD · BMD · BND · BOB · BRL · BSD · BTN · BWP · BYN · BZD · CAD · CDF · CHF · CLP · CNY · COP · CRC · CVE · CZK · DKK · DOP · DZD · EGP · EUR · FJD · GBP · GEL · GHS · GMD · GTQ · GYD · HKD · HNL · HUF · IDR · ILS · INR · IQD · ISK · JMD · JOD · JPY · KES · KGS · KHR · KRW · KWD · KYD · KZT · LAK · LBP · LKR · LRD · LYD · MAD · MDL · MGA · MKD · MMK · MNT · MOP · MRU · MUR · MVR · MWK · MXN · MYR · MZN · NAD · NGN · NIO · NOK · NPR · NZD · OMR · PAB · PEN · PGK · PHP · PKR · PLN · PYG · QAR · RON · RSD · RUB · RWF · SAR · SBD · SCR · SEK · SGD · SLE · SRD · STN · SZL · THB · TJS · TMT · TND · TOP · TRY · TTD · TWD · TZS · UAH · UGX · USD · UYU · UZS · VES · VND · VUV · XAF · XCD · XOF · YER · ZAR · ZMW · ZWG

## 延伸阅读

- [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)
- [把历史交割单整理成一批投资交易](https://worthtrail.app/zh/guides/bulk-investment-transactions/)
- [投资记账与 MCP 更新记录](https://worthtrail.app/zh/changelog/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-11
