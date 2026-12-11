[HTML](https://worthtrail.app/zh-hant/mcp/tools/portfolio/)

# 資產、損益與歷史快照

「資產、損益與歷史快照」工具的權限、輸入參數、結果與呼叫範例。 已依 v1.4.69 核對。請先閱讀[權限、回應、錯誤與重試規則](https://worthtrail.app/zh-hant/mcp/tools/#protocol)。

## 本頁工具

- [`create_snapshot`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/zh-hant/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

寫入 · 需開啟記錄權限並確認預覽

預覽並儲存今天的手動快照，可替換今日已有手動快照。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

寫入 · 需開啟記錄權限並確認預覽

預覽按 ID 刪除歷史記錄。此操作不可撤銷，自動歷史可能再次補齊。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- |
| `snapshot_ids` | array[string] 必填 | list_snapshot_records 傳回的記錄 ID 列表。 maxItems = 500 / minItems = 1 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "delete_snapshots",
  "arguments": {
    "snapshot_ids": [
      "00000000-0000-4000-8000-000000000004"
    ]
  }
}
````

## `get_allocation`

讀取 · 需開啟 Agent 存取並解鎖 App

按標籤組彙總成員、資產、負債、淨額與佔比，包含未標記項。

傳回欄位（依紀錄類型） · `tag_group` · `total_assets` · `groups`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `tag_group_id` | string 必填 | 從 list_tags 獲取。 |
| `currency` | string 可選 | 展示金額使用的 ISO 幣別程式碼，預設組合主幣別。 |

### 呼叫範例 · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回某資產在已記錄日期的份額、價格、成本、市值與待派股息，支援翻頁。

傳回欄位（依紀錄類型） · `asset_id` · `days` · `next_offset`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 從 list_positions、list_closed_positions 或歷史快照獲取。 |
| `currency` | string 可選 | 展示金額使用的 ISO 幣別程式碼，預設組合主幣別。 |
| `end_date` | string 可選 | 截止日，包含當日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 可選 | 預設 500。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可選 | 翻頁時要跳過的行數，預設 0。 minimum = 0 |
| `start_date` | string 可選 | 起始日，包含當日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼叫範例 · tools/call

````
{
  "name": "get_asset_history",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 30
  }
}
````

## `get_cost_basis`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回有成本持倉的成本、市值、已實現及浮動損益和已平倉結果。

傳回欄位（依紀錄類型） · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string 可選 | 展示金額使用的 ISO 幣別程式碼，預設組合主幣別。 |

### 呼叫範例 · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回各期損益、收益率和期末價值；可按持倉拆分收益貢獻。

傳回欄位（依紀錄類型） · `period` · `scope` · `periods` · `next_offset`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- |
| `asset_id` | string 可選 | 統計範圍為 asset 時使用。 |
| `currency` | string 可選 | 展示金額使用的 ISO 幣別程式碼，預設組合主幣別。 |
| `end_date` | string 可選 | 僅傳回開始日期不晚於此日的期間。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean 可選 | 分列各資產和負債的收益貢獻，每次最多 400 個期間。 |
| `limit` | integer 可選 | 預設 400。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可選 | 翻頁時要跳過的行數，預設 0。 minimum = 0 |
| `period` | string 可選 | 預設 day，按日統計。 day · week · month · year |
| `scope` | string 可選 | 預設 net_worth。按資產需 asset_id，可為未平倉或已平倉持倉；按標籤需 tag_group_id，限定其中一個標籤時再給 tag_id。 net_worth · total_assets · asset · tag |
| `start_date` | string 可選 | 僅傳回開始日期不早於此日的期間。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 可選 | 範圍為 tag 時填寫，從 list_tags 獲取。 |
| `tag_id` | string 可選 | 限定組內的一個標籤。省略時統計整組。 |

### 呼叫範例 · tools/call

````
{
  "name": "get_daily_earnings",
  "arguments": {
    "period": "month",
    "include_contributions": true,
    "limit": 12
  }
}
````

## `get_data_status`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回報價重新整理狀態、行情源、歷史缺口以及回填進度。

傳回欄位（依紀錄類型） · `quotes` · `incomplete_history_days` · `price_history_gaps`

無輸入參數。

### 呼叫範例 · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回當前與最大回撤以及各段高點、低點、恢復日。

傳回欄位（依紀錄類型） · `current_drawdown` · `maximum_drawdown` · `declines`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string 必填 | 1W、1M、3M、6M、1Y 為截至目前的區間；MTD 和 YTD 為本月和本年至今；ALL 為全部歷史；CUSTOM 需起止日期。 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string 可選 | 統計範圍為 asset 時使用。 |
| `currency` | string 可選 | 展示金額使用的 ISO 幣別程式碼，預設組合主幣別。 |
| `end_date` | string 可選 | CUSTOM 區間的結束日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean 可選 | 同時傳回逐日回撤，預設 false。 |
| `scope` | string 可選 | 預設 net_worth。按資產需 asset_id，可為未平倉或已平倉持倉；按標籤需 tag_group_id，限定其中一個標籤時再給 tag_id。 net_worth · total_assets · asset · tag |
| `start_date` | string 可選 | CUSTOM 區間的開始日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 可選 | 範圍為 tag 時填寫，從 list_tags 獲取。 |
| `tag_id` | string 可選 | 限定組內的一個標籤。省略時統計整組。 |

### 呼叫範例 · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回相對美元與主幣別的匯率及來源；指定日期時使用該日曆史記錄。

傳回欄位（依紀錄類型） · `units_per_usd` · `value_in_base_currency` · `base_currency`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string 可選 | 過去某一天，讀取當天儲存的匯率。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼叫範例 · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回 FIRE 設定、統計範圍、目標、被動收入與達成時間估算。

傳回欄位（依紀錄類型） · `settings` · `counted_scope` · `counted` · `passive_income`

無輸入參數。

### 呼叫範例 · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回報告幣別的淨資產、總資產、總負債、持倉數量與有成本部分的浮動損益。

傳回欄位（依紀錄類型） · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- |
| `currency` | string 可選 | 展示金額使用的 ISO 幣別程式碼，預設組合主幣別。 |

### 呼叫範例 · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回所選範圍的起止價值、變化及收益率；歷史不足時相關欄位可為空。CUSTOM 需起止日期。

傳回欄位（依紀錄類型） · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- |
| `range` | string 必填 | 1W、1M、3M、6M、1Y 為截至目前的區間；MTD 和 YTD 為本月和本年至今；ALL 為全部歷史；CUSTOM 需起止日期。 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string 可選 | 統計範圍為 asset 時使用。 |
| `currency` | string 可選 | 展示金額使用的 ISO 幣別程式碼，預設組合主幣別。 |
| `curve` | string 可選 | value 為價值曲線（預設），earnings 為從區間起點累計的損益曲線。 value · earnings |
| `end_date` | string 可選 | CUSTOM 區間的結束日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean 可選 | 同時傳回圖上各資料點，預設 false。 |
| `scope` | string 可選 | 預設 net_worth。按資產需 asset_id，可為未平倉或已平倉持倉；按標籤需 tag_group_id，限定其中一個標籤時再給 tag_id。 net_worth · total_assets · asset · tag |
| `start_date` | string 可選 | CUSTOM 區間的開始日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 可選 | 範圍為 tag 時填寫，從 list_tags 獲取。 |
| `tag_id` | string 可選 | 限定組內的一個標籤。省略時統計整組。 |

### 呼叫範例 · tools/call

````
{
  "name": "get_performance",
  "arguments": {
    "range": "1M",
    "include_points": true
  }
}
````

## `get_snapshot_detail`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回一份歷史記錄的資產、負債、匯率、數量、價格來源和完整性。

傳回欄位（依紀錄類型） · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string 可選 | 展示金額使用的 ISO 幣別程式碼，預設組合主幣別。 |
| `date` | string 可選 | 選擇對應日期的每日記錄。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string 可選 | 來自 list_snapshot_records 的記錄。 |

### 呼叫範例 · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回淨資產與資產負債歷史點及日期數。max_points 控制抽樣。

傳回欄位（依紀錄類型） · `currency` · `day_count` · `points`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- |
| `currency` | string 可選 | 展示金額使用的 ISO 幣別程式碼，預設組合主幣別。 |
| `end_date` | string 可選 | 截止日，含當日，預設為今天。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer 可選 | 預設 120。 maximum = 20000 / minimum = 2 |
| `start_date` | string 可選 | 起始日，含當日，預設最早記錄日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼叫範例 · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回負債合計及各項負債的餘額、狀態和標籤。

傳回欄位（依紀錄類型） · `currency` · `total` · `liabilities`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string 可選 | 展示金額使用的 ISO 幣別程式碼，預設組合主幣別。 |

### 呼叫範例 · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回未平倉持倉和現金的 ID、原幣、數量、市值、成本、標籤與權重。報告幣別用於估值，category 可篩選品類。

傳回欄位（依紀錄類型） · `currency` · `as_of` · `positions`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- |
| `category` | string 可選 | 按品類篩選。custom 包含現金、定存和手動估值資產。 stock · bond · option · future · fund · crypto · custom |
| `currency` | string 可選 | 展示金額使用的 ISO 幣別程式碼，預設組合主幣別。 |

### 呼叫範例 · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回可按 ID 查閱的歷史記錄、日期和來源。

傳回欄位（依紀錄類型） · `currency` · `records`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `end_date` | string 可選 | 結束日期，YYYY-MM-DD。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 可選 | 預設 100。 maximum = 500 / minimum = 1 |
| `start_date` | string 可選 | 開始日期，YYYY-MM-DD。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼叫範例 · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

寫入 · 需開啟記錄權限並確認預覽

預覽並修改組合的主幣別，影響彙總展示。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- |
| `currency` | string 必填 | ISO 4217 幣別程式碼，例如 USD 或 CNY。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

寫入 · 需開啟記錄權限並確認預覽

調整 FIRE 支出和收益率等假設，預覽修改後的設定。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `annual_contribution` | number | null 可選 | 每年追加投入的主幣別金額；null 時按過去十二個月外部淨流入自動估算。 minimum = 0 |
| `annual_spending` | number 可選 | 以主幣別計的一年支出。 exclusiveMinimum = 0 |
| `birth_year` | integer | null 可選 | 與 plan_to_age 同用；兩者均為 null 時只按提取率規劃。 |
| `expected_return` | number 可選 | 僅用於預測的年收益率，以小數填寫。 exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean 可選 | 將未來十二個月的股息計入被動收入。 |
| `include_interest` | boolean 可選 | 將未來十二個月的定存利息計入被動收入。 |
| `plan_to_age` | integer | null 可選 | 規劃的目標年齡，須晚於當前年齡。 |
| `withdrawal_rate` | number 可選 | 提取率按小數填寫，例如 0.04 表示 4%。可用 0.03、0.035、0.04 或其他有效值。 exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## 延伸閱讀

- [MCP 工具參考](https://worthtrail.app/zh-hant/mcp/tools/)
- [用 AI 查詢資產並確認投資交易](https://worthtrail.app/zh-hant/mcp/)
- [投資記帳與 MCP 更新記錄](https://worthtrail.app/zh-hant/changelog/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-11
