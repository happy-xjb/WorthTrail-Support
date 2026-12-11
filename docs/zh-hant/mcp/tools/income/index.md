[HTML](https://worthtrail.app/zh-hant/mcp/tools/income/)

# 股息與對帳單核對

「股息與對帳單核對」工具的權限、輸入參數、結果與呼叫範例。 已依 v1.4.69 核對。請先閱讀[權限、回應、錯誤與重試規則](https://worthtrail.app/zh-hant/mcp/tools/#protocol)。

## 本頁工具

- [`get_dividend_forecast`](https://worthtrail.app/zh-hant/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/zh-hant/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/zh-hant/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/zh-hant/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/zh-hant/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/zh-hant/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/zh-hant/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/zh-hant/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/zh-hant/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/zh-hant/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/zh-hant/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/zh-hant/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回未來十二個月的預計股息、分月金額與每項持倉的支付資訊。

傳回欄位（依紀錄類型） · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

無輸入參數。

### 呼叫範例 · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回持倉的股息入帳方式、稅率、現金帳戶及標籤預設值。

傳回欄位（依紀錄類型） · `basis_tag_group` · `defaults` · `holdings`

無輸入參數。

### 呼叫範例 · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

讀取 · 需開啟 Agent 存取並解鎖 App

按帳單日與時區重建證券數量和現金，可與預期餘額比較並傳回差額。

傳回欄位（依紀錄類型） · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- |
| `date` | string 必填 | 帳單截止日，含當日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string 可選 | 僅檢視此現金帳戶，未選標籤時包含透過它結算的證券。 |
| `expected_cash` | object 可選 | 現金帳戶 ID 與預計期末餘額的對應關係。 additionalProperties = {"type": "number"} |
| `expected_quantities` | object 可選 | 資產 ID 與預計期末數量的對應關係。省略的持倉不參與比較。 additionalProperties = {"type": "number"} |
| `limit` | integer 可選 | 預設 200。 maximum = 2000 / minimum = 1 |
| `offset` | integer 可選 | 翻頁時要跳過的行數，預設 0。 minimum = 0 |
| `start_date` | string 可選 | 用於核對的流水起始日，含當日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string 可選 | 從 list_tags 獲取的標籤。 |
| `time_zone` | string 可選 | IANA 時區，例如 America/New_York。預設組合的報告時區。 |

### 呼叫範例 · tools/call

````
{
  "name": "get_reconciliation",
  "arguments": {
    "date": "2026-06-30",
    "time_zone": "America/New_York",
    "expected_cash": {
      "00000000-0000-4000-8000-000000000002": 500
    }
  }
}
````

## `list_dividend_events`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回行情源提供的除息事件和每單位派息金額。

傳回欄位（依紀錄類型） · `holdings`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 可選 | 只看此資產的事件。 |

### 呼叫範例 · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

讀取 · 需開啟 Agent 存取並解鎖 App

按除息日分頁傳回股息、稅費和入帳狀態。

傳回欄位（依紀錄類型） · `records` · `next_offset`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- |
| `asset_id` | string 可選 | 只看此資產的股息。 |
| `end_date` | string 可選 | 除息日不晚於此日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 可選 | 預設 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可選 | 翻頁時要跳過的行數，預設 0。 minimum = 0 |
| `start_date` | string 可選 | 除息日不早於此日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string 可選 |  pending · paid · ignored |

### 呼叫範例 · tools/call

````
{
  "name": "list_dividends",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 20
  }
}
````

## `record_reconciliation`

寫入 · 需開啟記錄權限並確認預覽

一次預覽對帳調整。batch_id 可安全重試；同一 ID 用於不同參數會報錯。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `batch_id` | string 必填 | 帳單或校正批次的唯一穩定標識。 |
| `cash_entries` | array[object] 可選 | — |
| `cash_entries[].amount` | number 必填 | — |
| `cash_entries[].date` | string 必填 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `cash_entries[].cash_account_id` | string 可選 | 新增調帳的現金帳戶。 |
| `cash_entries[].cash_entry_id` | string 可選 | 要編輯的現有手動現金調整記錄。 |
| `cash_entries[].note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `cash_entries[].reference` | string 可選 | 新增調帳行的唯一穩定標識。 |
| `date` | string 可選 | 預覽現金時的帳單截止日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] 可選 |  使用 update_dividend_record 的現金股息參數，不含 confirmation 或 accept_provider_revision。 |
| `dividends` | array[object] 可選 | — |
| `dividends[].asset_id` | string 必填 | 未平倉或已平倉持倉。 |
| `dividends[].ex_dividend_date` | string 必填 | 帳單上的除息日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number 必填 |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string 必填 | 帳單上的派息日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string 必填 | 唯一且穩定的股息標識。 |
| `dividends[].withholding_amount` | number 必填 |  minimum = 0 |
| `dividends[].cash_account_id` | string 可選 | 收款現金帳戶；省略則只記錄收益。 |
| `dividends[].currency` | string 可選 | 股息幣別，預設使用持倉幣別。 |
| `dividends[].eligible_quantity` | number 可選 |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] 可選 | 依次提供已有的稅前金額、預扣稅和費用手動調整記錄 ID，零金額部分省略。 |
| `dividends[].fees` | number 可選 |  minimum = 0 |
| `dividends[].kind` | string 可選 |  regular · special |
| `dividends[].record_id` | string 可選 | 需要替換的已有行情源記錄。 |
| `expected_cash` | object 可選 | 現金帳戶 ID 與預期末餘額的對應關係。 additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean 可選 | 忽略除息日在平倉之後且未手動編輯的行情源股息。可用 tag_id 限定範圍。 |
| `tag_id` | string 可選 | 僅影響此標籤下的資產與帳戶，標籤從 list_tags 獲取。 |
| `time_zone` | string 可選 | 帳單使用的 IANA 時區，例如 America/New_York。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_reconciliation",
  "arguments": {
    "batch_id": "example-june-cash",
    "cash_entries": [
      {
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 5,
        "date": "2026-06-02",
        "reference": "example-cash-01"
      }
    ]
  }
}
````

## `record_statement_dividend`

寫入 · 需開啟記錄權限並確認預覽

按穩定 reference 輸入帳單股息、預扣稅和費用，或替換對應的行情源記錄。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 未平倉或已平倉持倉。 |
| `ex_dividend_date` | string 必填 | 帳單上的除息日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number 必填 |  exclusiveMinimum = 0 |
| `payment_date` | string 必填 | 帳單上的派息日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string 必填 | 唯一且穩定的股息標識。 |
| `withholding_amount` | number 必填 |  minimum = 0 |
| `cash_account_id` | string 可選 | 收款現金帳戶；省略則只記錄收益。 |
| `currency` | string 可選 | 股息幣別，預設使用持倉幣別。 |
| `eligible_quantity` | number 可選 |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] 可選 | 依次提供已有的稅前金額、預扣稅和費用手動調整記錄 ID，零金額部分省略。 |
| `fees` | number 可選 |  minimum = 0 |
| `kind` | string 可選 |  regular · special |
| `record_id` | string 可選 | 需要替換的已有行情源記錄。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_statement_dividend",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "reference": "example-dividend-01",
    "ex_dividend_date": "2026-05-15",
    "payment_date": "2026-06-02",
    "gross_amount": 20,
    "withholding_amount": 3,
    "cash_account_id": "00000000-0000-4000-8000-000000000002"
  }
}
````

## `set_dividend_basis_tag_group`

寫入 · 需開啟記錄權限並確認預覽

選擇股息預設規則所依據的標籤組。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tag_group_id` | string | null 必填 | 從 list_tags 獲取；null 表示不使用標籤組。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

寫入 · 需開啟記錄權限並確認預覽

預覽忽略或恢復一條股息記錄。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `ignored` | boolean 必填 | — |
| `record_id` | string 必填 | 從 list_dividends 獲取。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "set_dividend_ignored",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "ignored": true
  }
}
````

## `update_dividend_default`

寫入 · 需開啟記錄權限並確認預覽

設定標籤或未分組持倉的股息預設值。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- |
| `default_id` | string 必填 | 用於預設規則的標籤 ID，或 untagged。從 get_dividend_settings 獲取。 |
| `cash_accounts` | object 可選 | 幣別程式碼對應同幣別現金帳戶 ID。null 清除該幣別關聯，省略的幣別保留原帳戶。 additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string 可選 |  cash · reinvested |
| `update_existing_records` | boolean 可選 | 按原稅率記帳的已有記錄也重新計算，預設 false。 |
| `withholding_rate` | number | null 可選 | 稅率以小數表示，null 表示不預扣。 maximum = 1 / minimum = 0 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "update_dividend_default",
  "arguments": {
    "default_id": "untagged",
    "withholding_rate": 0.15
  }
}
````

## `update_dividend_record`

寫入 · 需開啟記錄權限並確認預覽

預覽修正指定股息的派息日、金額、稅費或入帳方式。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `record_id` | string 必填 | 從 list_dividends 獲取。 |
| `accept_provider_revision` | boolean 可選 | 採納行情源修訂資料，單獨使用，不附其他變更欄位。 |
| `amount_per_unit` | number 可選 | 該記錄幣別的稅前每單位股息。 minimum = 0 |
| `cash_account_id` | string | null 可選 | 現金派息時接收對應幣別的帳戶。null 表示只記錄收益。與持倉設定不同的收款方式僅適用於本條。 |
| `eligible_quantity` | number 可選 | 除息日符合派息條件的數量。 minimum = 0 |
| `fees` | number 可選 | 帳單股息的確切費用。 minimum = 0 |
| `gross_amount` | number 可選 | 帳單股息的確切稅前總額。 exclusiveMinimum = 0 |
| `payment_date` | string 可選 | 實際派息日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string 可選 |  cash · reinvested |
| `reinvested_quantity` | number | null 可選 | 紅利再投資取得的份額；null 使用派息日收盤價計算。 exclusiveMinimum = 0 |
| `withholding_amount` | number 可選 | 帳單股息的確切預扣稅額。 minimum = 0 |
| `withholding_rate` | number 可選 | 預扣稅率按小數填寫，0.1 表示 10%。 maximum = 1 / minimum = 0 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "update_dividend_record",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "payment_date": "2026-06-03"
  }
}
````

## `update_dividend_setting`

寫入 · 需開啟記錄權限並確認預覽

為持倉預覽新的股息稅率、收取方式或現金帳戶。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 從 get_dividend_settings 獲取有股息設定的持倉。 |
| `cash_account_id` | string | null 可選 | 現金派息時使用的同幣別帳戶；null 表示僅記錄收益。 |
| `receipt_method` | string 可選 |  cash · reinvested |
| `update_existing_records` | boolean 可選 | 是否同步重算使用原稅率的已有記錄。預設 false，僅應用於後續股息。 |
| `withholding_rate` | number | null 可選 | 稅率以小數表示，null 表示不預扣。 maximum = 1 / minimum = 0 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## 延伸閱讀

- [MCP 工具參考](https://worthtrail.app/zh-hant/mcp/tools/)
- [用 AI 查詢資產並確認投資交易](https://worthtrail.app/zh-hant/mcp/)
- [投資記帳與 MCP 更新記錄](https://worthtrail.app/zh-hant/changelog/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-11
