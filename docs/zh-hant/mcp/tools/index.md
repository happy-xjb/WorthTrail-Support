[HTML](https://worthtrail.app/zh-hant/mcp/tools/)

# MCP 工具參考

本參考依據 WorthTrail 1.4.69 的 `tools/list` 生成。按任務選擇工具；先從查詢結果取得本帳本的持倉或現金帳戶 ID，再構造寫入請求。

## 依任務尋找工具

- [資產、損益與歷史快照](https://worthtrail.app/zh-hant/mcp/tools/portfolio/) (19) [`create_snapshot`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#create_snapshot), [`delete_snapshots`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#delete_snapshots), [`get_allocation`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_allocation), [`get_asset_history`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_asset_history), [`get_cost_basis`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_cost_basis), [`get_daily_earnings`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_daily_earnings), [`get_data_status`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_data_status), [`get_drawdown`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_drawdown), [`get_exchange_rates`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_exchange_rates), [`get_fire`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_fire), [`get_net_worth`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_net_worth), [`get_performance`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_performance), [`get_snapshot_detail`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_snapshot_detail), [`get_snapshots`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_snapshots), [`list_liabilities`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#list_liabilities), [`list_positions`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#list_positions), [`list_snapshot_records`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#list_snapshot_records), [`set_base_currency`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#set_base_currency), [`update_fire_settings`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#update_fire_settings)
- [投資交易與現金明細](https://worthtrail.app/zh-hant/mcp/tools/transactions/) (15) [`correct_holding`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#correct_holding), [`delete_transaction`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#delete_transaction), [`list_history`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#list_history), [`list_transactions`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#list_transactions), [`record_batch_transactions`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_batch_transactions), [`record_buy`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_buy), [`record_cash_change`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_cash_change), [`record_cash_fee`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_cash_fee), [`record_cash_interest`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_cash_interest), [`record_cash_transfer`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_cash_transfer), [`record_corporate_action`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_corporate_action), [`record_sell`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_sell), [`record_unit_yield`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_unit_yield), [`update_cash_transaction`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#update_cash_transaction), [`update_transaction`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#update_transaction)
- [持倉、現金帳戶與標籤](https://worthtrail.app/zh-hant/mcp/tools/assets/) (17) [`add_cash_account`](https://worthtrail.app/zh-hant/mcp/tools/assets/#add_cash_account), [`add_manual_asset`](https://worthtrail.app/zh-hant/mcp/tools/assets/#add_manual_asset), [`add_market_asset`](https://worthtrail.app/zh-hant/mcp/tools/assets/#add_market_asset), [`add_market_assets`](https://worthtrail.app/zh-hant/mcp/tools/assets/#add_market_assets), [`close_position`](https://worthtrail.app/zh-hant/mcp/tools/assets/#close_position), [`delete_asset`](https://worthtrail.app/zh-hant/mcp/tools/assets/#delete_asset), [`delete_asset_price`](https://worthtrail.app/zh-hant/mcp/tools/assets/#delete_asset_price), [`delete_tag_group`](https://worthtrail.app/zh-hant/mcp/tools/assets/#delete_tag_group), [`list_asset_prices`](https://worthtrail.app/zh-hant/mcp/tools/assets/#list_asset_prices), [`list_closed_positions`](https://worthtrail.app/zh-hant/mcp/tools/assets/#list_closed_positions), [`list_deleted_records`](https://worthtrail.app/zh-hant/mcp/tools/assets/#list_deleted_records), [`list_tags`](https://worthtrail.app/zh-hant/mcp/tools/assets/#list_tags), [`record_asset_price`](https://worthtrail.app/zh-hant/mcp/tools/assets/#record_asset_price), [`save_tag_group`](https://worthtrail.app/zh-hant/mcp/tools/assets/#save_tag_group), [`search_assets`](https://worthtrail.app/zh-hant/mcp/tools/assets/#search_assets), [`update_asset`](https://worthtrail.app/zh-hant/mcp/tools/assets/#update_asset), [`update_closing_record`](https://worthtrail.app/zh-hant/mcp/tools/assets/#update_closing_record)
- [股息與對帳單核對](https://worthtrail.app/zh-hant/mcp/tools/income/) (12) [`get_dividend_forecast`](https://worthtrail.app/zh-hant/mcp/tools/income/#get_dividend_forecast), [`get_dividend_settings`](https://worthtrail.app/zh-hant/mcp/tools/income/#get_dividend_settings), [`get_reconciliation`](https://worthtrail.app/zh-hant/mcp/tools/income/#get_reconciliation), [`list_dividend_events`](https://worthtrail.app/zh-hant/mcp/tools/income/#list_dividend_events), [`list_dividends`](https://worthtrail.app/zh-hant/mcp/tools/income/#list_dividends), [`record_reconciliation`](https://worthtrail.app/zh-hant/mcp/tools/income/#record_reconciliation), [`record_statement_dividend`](https://worthtrail.app/zh-hant/mcp/tools/income/#record_statement_dividend), [`set_dividend_basis_tag_group`](https://worthtrail.app/zh-hant/mcp/tools/income/#set_dividend_basis_tag_group), [`set_dividend_ignored`](https://worthtrail.app/zh-hant/mcp/tools/income/#set_dividend_ignored), [`update_dividend_default`](https://worthtrail.app/zh-hant/mcp/tools/income/#update_dividend_default), [`update_dividend_record`](https://worthtrail.app/zh-hant/mcp/tools/income/#update_dividend_record), [`update_dividend_setting`](https://worthtrail.app/zh-hant/mcp/tools/income/#update_dividend_setting)
- [負債、定存與定期計畫](https://worthtrail.app/zh-hant/mcp/tools/plans/) (16) [`add_liability`](https://worthtrail.app/zh-hant/mcp/tools/plans/#add_liability), [`delete_liability`](https://worthtrail.app/zh-hant/mcp/tools/plans/#delete_liability), [`list_liability_transactions`](https://worthtrail.app/zh-hant/mcp/tools/plans/#list_liability_transactions), [`list_plan_occurrences`](https://worthtrail.app/zh-hant/mcp/tools/plans/#list_plan_occurrences), [`list_recurring_plans`](https://worthtrail.app/zh-hant/mcp/tools/plans/#list_recurring_plans), [`list_term_deposit_events`](https://worthtrail.app/zh-hant/mcp/tools/plans/#list_term_deposit_events), [`list_term_deposits`](https://worthtrail.app/zh-hant/mcp/tools/plans/#list_term_deposits), [`open_term_deposit`](https://worthtrail.app/zh-hant/mcp/tools/plans/#open_term_deposit), [`record_liability_increase`](https://worthtrail.app/zh-hant/mcp/tools/plans/#record_liability_increase), [`record_liability_repayment`](https://worthtrail.app/zh-hant/mcp/tools/plans/#record_liability_repayment), [`save_investment_plan`](https://worthtrail.app/zh-hant/mcp/tools/plans/#save_investment_plan), [`save_repayment_plan`](https://worthtrail.app/zh-hant/mcp/tools/plans/#save_repayment_plan), [`set_liability_balance`](https://worthtrail.app/zh-hant/mcp/tools/plans/#set_liability_balance), [`set_plan_state`](https://worthtrail.app/zh-hant/mcp/tools/plans/#set_plan_state), [`settle_term_deposit`](https://worthtrail.app/zh-hant/mcp/tools/plans/#settle_term_deposit), [`update_liability`](https://worthtrail.app/zh-hant/mcp/tools/plans/#update_liability)
- [選擇權合約與交割](https://worthtrail.app/zh-hant/mcp/tools/options/) (4) [`add_option_position`](https://worthtrail.app/zh-hant/mcp/tools/options/#add_option_position), [`record_option_assignment`](https://worthtrail.app/zh-hant/mcp/tools/options/#record_option_assignment), [`record_option_expiration`](https://worthtrail.app/zh-hant/mcp/tools/options/#record_option_expiration), [`search_option_chain`](https://worthtrail.app/zh-hant/mcp/tools/options/#search_option_chain)
- [Agent 變更紀錄與備份](https://worthtrail.app/zh-hant/mcp/tools/access/) (4) [`get_backup_status`](https://worthtrail.app/zh-hant/mcp/tools/access/#get_backup_status), [`list_agent_changes`](https://worthtrail.app/zh-hant/mcp/tools/access/#list_agent_changes), [`undo_agent_change`](https://worthtrail.app/zh-hant/mcp/tools/access/#undo_agent_change), [`upload_backup`](https://worthtrail.app/zh-hant/mcp/tools/access/#upload_backup)

## 連線、權限與傳回結果

開啟 Agent 存取，解鎖 App，等待資料載入。Mac 使用迴路位址，iPhone 或 iPad 使用設定頁顯示的前景連線的區域網路位址。每次 POST 到 `/mcp` 均需目前的 Bearer 權杖，寫入另需「允許 Agent 記錄變動」。`tools/list` 可列出全部定義，寫入權限決定能否執行。免費版的 10 項上限對新建資產、現金和負債生效，已有持倉上的交易筆數不佔此額度。

呼叫範例展示 JSON-RPC `tools/call` 的 `params`。範例 UUID、日期和金額為範例值，請替換成自己查詢的物件和真實成交資訊。成功查詢的 JSON 在 `result.structuredContent`，同時提供 `content` 文字。讀工具的用途說明列出所傳回的資料。可翻頁的工具用 `next_offset` 繼續查詢，直至為空。

寫工具第一次傳回 `status: needs_confirmation`、`preview`、`confirmation`、`expires_in_seconds`。用戶端展示預覽，等你同意後，用相同工具、相同參數附上一次性碼。預設 10 分鐘，可設 2、5、10、30 或 60 分鐘。確認由用戶端向使用者取得，伺服器會驗證權杖、開關、參數和確認碼，不彈出獨立的券商或裝置授權單。成功通常傳回 `status: recorded`、預覽、`change_id` 和 `can_undo`；撤銷本身沒有新的變更 ID。

無效權杖會收到 HTTP 401，被拒絕的來源或 Host 會收到 403。工具參數或鎖定錯誤在 `result.isError` 與文字訊息中，未註冊的工具名是 JSON-RPC −32602。批次預檢失敗還須檢查結構化的 `status`。修正參數後重新預覽，過期或已使用的碼不可重用。

HTTP 請求體上限為 1 MiB，超出時傳回 413。交易的行數上限還會單獨校驗。

## 日期、幣別與條件參數

交易金額、單價、數量和費用用 JSON 數字，不附幣別符號。幣別使用支援的 ISO 程式碼；讀取彙總預設用主幣別。買賣使用持倉原幣，現金結算須為同幣別。交易日期可用帶偏移的 ISO 8601；省略偏移按裝置本機時間解釋；僅給 YYYY-MM-DD 按當天當地中午。查詢的起止日用 YYYY-MM-DD。帳單對帳支援 IANA 時區。百分比按小數填寫，0.05 表示 5%。

表格標出頂層必填項、巢狀物件和 Schema 宣告的限制。省略欄位時，表格說明的預設值或該工具的業務規則生效。例如新建計劃須指定頻率，CUSTOM 區間須同時提供兩端，定存期限三選一。各工具適用資產見用途與參數說明。裝置實際版本可在 `initialize` 的 `serverInfo.version` 中核對。[機器可讀的全部輸入 Schema 與權限標記](https://worthtrail.app/mcp/tools/schema.json)。

原始 Schema 的 currency 通用說明有兩處需按工具理解。search_assets 的 currency 是可選的搜尋篩選，省略時不限定幣別。帳單股息省略 currency 時使用該持倉的幣別，包含對帳批次內的股息。參數列按處理器行為說明，下載的 Schema 保留服務實際傳回的欄位定義。

## 批次交易失敗與重試

`record_batch_transactions` 接收 1–100 個物件，每行有 `type` 及對應單筆工具的參數。支援 `buy`、`sell`、`cash_change`、`cash_interest`、`cash_fee`、`cash_transfer`。順序由呼叫者提供，不自動按日期排序。一行失敗會傳回 `validation_failed`、從 0 起的行號、明細與錯誤，無確認碼。整批確認後順序提交；處理中拋錯會恢復之前的組合狀態。一個成功批次對應一個可整體撤銷的變更。不能據此推斷跨檔案、跨批次或程序崩潰時的資料庫原子性。

普通買賣和批次流水沒有通用的外部交易 ID、去重或冪等鍵。確認碼防止同碼重放；重新預覽同一流水仍可能重複入帳。響應丟失時先查紀錄與流水。股息帳單的 `reference` 和對帳工具的 `batch_id` 有專用重試語義：相同內容可傳回 `already_recorded` 和 `operation_id`，內容不同會拒絕。對帳的每個明細陣列最多 1,000 行。批次建倉 `add_market_assets` 每次最多 50 筆，使用獨立的同程式碼檢查。

## 一筆買入的完整確認流程

前提是該示例 ID 已替換為實際持倉 ID，建倉早於成交日。先發預覽請求。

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

檢視 structuredContent.preview 中的數量、價格、費用、成交時間和持倉變化。使用者同意後，把 CODE_FROM_PREVIEW 替換為上次響應中尚有效的 confirmation 值。資產 ID 和交易參數保持一致。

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

成功後核對 status 與 change_id，再用 list_transactions 查詢同一 asset_id。批次呼叫採用同樣的兩步流程，items 陣列與行順序也須一致。

## 支援的幣別代碼

AED · AFN · ALL · AMD · AOA · ARS · AUD · AZN · BAM · BBD · BDT · BHD · BMD · BND · BOB · BRL · BSD · BTN · BWP · BYN · BZD · CAD · CDF · CHF · CLP · CNY · COP · CRC · CVE · CZK · DKK · DOP · DZD · EGP · EUR · FJD · GBP · GEL · GHS · GMD · GTQ · GYD · HKD · HNL · HUF · IDR · ILS · INR · IQD · ISK · JMD · JOD · JPY · KES · KGS · KHR · KRW · KWD · KYD · KZT · LAK · LBP · LKR · LRD · LYD · MAD · MDL · MGA · MKD · MMK · MNT · MOP · MRU · MUR · MVR · MWK · MXN · MYR · MZN · NAD · NGN · NIO · NOK · NPR · NZD · OMR · PAB · PEN · PGK · PHP · PKR · PLN · PYG · QAR · RON · RSD · RUB · RWF · SAR · SBD · SCR · SEK · SGD · SLE · SRD · STN · SZL · THB · TJS · TMT · TND · TOP · TRY · TTD · TWD · TZS · UAH · UGX · USD · UYU · UZS · VES · VND · VUV · XAF · XCD · XOF · YER · ZAR · ZMW · ZWG

## 延伸閱讀

- [用 AI 查詢資產並確認投資交易](https://worthtrail.app/zh-hant/mcp/)
- [把歷史交割單整理成一批投資交易](https://worthtrail.app/zh-hant/guides/bulk-investment-transactions/)
- [投資記帳與 MCP 更新記錄](https://worthtrail.app/zh-hant/changelog/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-11
