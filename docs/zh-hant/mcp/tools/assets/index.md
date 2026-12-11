[HTML](https://worthtrail.app/zh-hant/mcp/tools/assets/)

# 持倉、現金帳戶與標籤

「持倉、現金帳戶與標籤」工具的權限、輸入參數、結果與呼叫範例。 已依 v1.4.69 核對。請先閱讀[權限、回應、錯誤與重試規則](https://worthtrail.app/zh-hant/mcp/tools/#protocol)。

## 本頁工具

- [`add_cash_account`](https://worthtrail.app/zh-hant/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/zh-hant/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/zh-hant/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/zh-hant/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/zh-hant/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/zh-hant/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/zh-hant/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/zh-hant/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/zh-hant/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/zh-hant/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/zh-hant/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/zh-hant/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/zh-hant/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/zh-hant/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/zh-hant/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/zh-hant/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/zh-hant/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

寫入 · 需開啟記錄權限並確認預覽

預覽按幣別和期初餘額建立現金帳戶，成功傳回 asset_id。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- |
| `balance` | number 必填 | 該幣別的餘額。 |
| `currency` | string 必填 | ISO 幣別程式碼，例如 CNY 或 USD。 |
| `name` | string 必填 | 帳戶名稱。 maxLength = 100 / minLength = 1 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `notes` | string 可選 | 在 WorthTrail 顯示的備註。 maxLength = 500 |
| `tags` | object 可選 | 標籤用「標籤組名稱或 ID → 標籤名稱或 ID」物件傳入。用 list_tags 查詢，用 save_tag_group 建立缺少的組或標籤。null 清除此組，省略的組保留原標籤。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "add_cash_account",
  "arguments": {
    "name": "Broker A cash",
    "currency": "USD",
    "balance": 2500
  }
}
````

## `add_manual_asset`

寫入 · 需開啟記錄權限並確認預覽

預覽建立手動估值資產，成功傳回 asset_id。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string 必填 | ISO 幣別程式碼。 |
| `name` | string 必填 | 資產名稱。 maxLength = 100 / minLength = 1 |
| `price` | number 必填 | 當前單位估值。 exclusiveMinimum = 0 |
| `quantity` | number 必填 | 持有數量。單項資產可填 1。 exclusiveMinimum = 0 |
| `average_cost` | number 可選 | 可選的單位成本。 minimum = 0 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `notes` | string 可選 | 在 WorthTrail 顯示的備註。 maxLength = 500 |
| `symbol` | string 可選 | 簡碼，預設使用名稱。 maxLength = 20 |
| `tags` | object 可選 | 標籤用「標籤組名稱或 ID → 標籤名稱或 ID」物件傳入。用 list_tags 查詢，用 save_tag_group 建立缺少的組或標籤。null 清除此組，省略的組保留原標籤。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "add_manual_asset",
  "arguments": {
    "name": "Property",
    "currency": "USD",
    "quantity": 1,
    "price": 200000
  }
}
````

## `add_market_asset`

寫入 · 需開啟記錄權限並確認預覽

使用 search_assets 的結果建倉，可預覽同程式碼已有持倉和含費成本；提交成功傳回 asset_id。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number 必填 | 持倉單位數或數量。 exclusiveMinimum = 0 |
| `result_id` | string 必填 | search_assets 傳回的結果 ID，例如 yahooFinance-ETN。 |
| `allow_duplicate` | boolean 可選 | 預設 false，拒絕新增相同標的。true 允許新建獨立持倉，例如同一標的分屬兩家券商。 |
| `average_cost` | number 可選 | 資產原幣的單位成本。沒有成本時不統計該持倉的成本損益。關聯現金帳戶時必填，作為成交價。 minimum = 0 |
| `cash_account_id` | string 可選 | 支付建倉款的同幣別現金帳戶。 |
| `date` | string 可選 | 開始持有的時間。可用 ISO 8601 或 YYYY-MM-DD（當地中午），預設當前時間。 |
| `fee` | number 可選 | 資產原幣的建倉手續費，計入初始成本與現金支出。需要 average_cost。 minimum = 0 |
| `name` | string 可選 | 自定義顯示名稱，省略時顯示行情源名稱。 maxLength = 100 |
| `notes` | string 可選 | 在 WorthTrail 顯示的備註。 maxLength = 500 |
| `tags` | object 可選 | 標籤用「標籤組名稱或 ID → 標籤名稱或 ID」物件傳入。用 list_tags 查詢，用 save_tag_group 建立缺少的組或標籤。null 清除此組，省略的組保留原標籤。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "add_market_asset",
  "arguments": {
    "result_id": "yahooFinance-ETN",
    "quantity": 5,
    "average_cost": 80
  }
}
````

## `add_market_assets`

寫入 · 需開啟記錄權限並確認預覽

一次預檢並新增最多 50 筆行情持倉，成功傳回 asset_ids。交易流水另用交易批次工具。明細未透過時傳回 rejected 和逐行結果，不發確認碼。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] 必填 |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number 必填 | 持倉單位數或數量。 exclusiveMinimum = 0 |
| `items[].result_id` | string 必填 | search_assets 傳回的結果 ID，例如 yahooFinance-ETN。 |
| `items[].allow_duplicate` | boolean 可選 | 預設 false，拒絕新增相同標的。true 允許新建獨立持倉，例如同一標的分屬兩家券商。 |
| `items[].average_cost` | number 可選 | 資產原幣的單位成本。沒有成本時不統計該持倉的成本損益。關聯現金帳戶時必填，作為成交價。 minimum = 0 |
| `items[].cash_account_id` | string 可選 | 支付建倉款的同幣別現金帳戶。 |
| `items[].date` | string 可選 | 開始持有的時間。可用 ISO 8601 或 YYYY-MM-DD（當地中午），預設當前時間。 |
| `items[].fee` | number 可選 | 資產原幣的建倉手續費，計入初始成本與現金支出。需要 average_cost。 minimum = 0 |
| `items[].name` | string 可選 | 自定義顯示名稱，省略時顯示行情源名稱。 maxLength = 100 |
| `items[].notes` | string 可選 | 在 WorthTrail 顯示的備註。 maxLength = 500 |
| `items[].tags` | object 可選 | 標籤用「標籤組名稱或 ID → 標籤名稱或 ID」物件傳入。用 list_tags 查詢，用 save_tag_group 建立缺少的組或標籤。null 清除此組，省略的組保留原標籤。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "add_market_assets",
  "arguments": {
    "items": [
      {
        "result_id": "yahooFinance-ETN",
        "quantity": 5,
        "average_cost": 80
      }
    ]
  }
}
````

## `close_position`

寫入 · 需開啟記錄權限並確認預覽

預覽平掉整筆持倉及可選現金結算，成交日期不可早於最近一次交易。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 來自 list_positions 的未平倉持倉，不包括現金和定存。 |
| `cash_account_id` | string 可選 | 收取款項的同幣別現金帳戶。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `fee` | number 可選 | 持倉原幣的平倉費用。 minimum = 0 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `price` | number 可選 | 單位成交價，預設當前價格。 minimum = 0 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "close_position",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 130
  }
}
````

## `delete_asset`

寫入 · 需開啟記錄權限並確認預覽

預覽刪除持倉、現金或定存及其歷史記錄。不可撤銷。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 從 list_positions 獲取。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

寫入 · 需開啟記錄權限並確認預覽

預覽刪除指定資產的一筆手動估值。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 手動估值資產的 ID。 |
| `record_id` | string 必填 | 從 list_asset_prices 獲取。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "delete_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "record_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `delete_tag_group`

寫入 · 需開啟記錄權限並確認預覽

預覽刪除標籤組及其在資產和負債上的標籤關聯，不可撤銷。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string 必填 | 從 list_tags 獲取。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回手動估值記錄的價格、日期和 ID。

傳回欄位（依紀錄類型） · `asset` · `currency` · `current_price` · `prices`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 來自 list_positions 的手動估值持倉。 |

### 呼叫範例 · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

讀取 · 需開啟 Agent 存取並解鎖 App

分頁傳回已平倉持倉與已結清定存，含結算日期和可用的已實現損益。

傳回欄位（依紀錄類型） · `positions` · `next_offset`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- |
| `end_date` | string 可選 | 僅傳回此日或之前平倉的記錄。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 可選 | 預設 200。 maximum = 2000 / minimum = 1 |
| `offset` | integer 可選 | 翻頁時要跳過的行數，預設 0。 minimum = 0 |
| `start_date` | string 可選 | 僅傳回此日或之後平倉的記錄。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼叫範例 · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

讀取 · 需開啟 Agent 存取並解鎖 App

分頁傳回已刪除資產與負債及關聯記錄。

傳回欄位（依紀錄類型） · `records` · `next_offset`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- |
| `limit` | integer 可選 | 預設 200。 maximum = 2000 / minimum = 1 |
| `offset` | integer 可選 | 翻頁時要跳過的行數，預設 0。 minimum = 0 |

### 呼叫範例 · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回標籤組與標籤的名稱和 ID，用於按券商或帳戶分組。

傳回欄位（依紀錄類型） · `groups`

無輸入參數。

### 呼叫範例 · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

寫入 · 需開啟記錄權限並確認預覽

預覽指定日期的手動估值。最新日期的估值可成為當前價格。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 來自 list_positions 的手動估值持倉。 |
| `price` | number 必填 | 資產原幣的單位估值。 exclusiveMinimum = 0 |
| `date` | string 可選 | YYYY-MM-DD，預設今天，不得早於建倉日或晚於今天。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 205000
  }
}
````

## `save_tag_group`

寫入 · 需開啟記錄權限並確認預覽

預覽建立或修改標籤組及其有序標籤列表。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string 必填 | 標籤組名稱，例如帳戶、風險等級。 maxLength = 50 / minLength = 1 |
| `tags` | array[string] 必填 | 按顯示順序填寫的組內標籤。 maxItems = 50 / minItems = 1 |
| `group_id` | string 可選 | 要編輯的標籤組，從 list_tags 獲取。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "save_tag_group",
  "arguments": {
    "name": "Broker",
    "tags": [
      "Broker A",
      "Broker B"
    ]
  }
}
````

## `search_assets`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回行情源中的候選標的及 result_id，按程式碼精確匹配排序，可篩選來源、幣別。

傳回欄位（依紀錄類型） · `results`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- |
| `query` | string 必填 | 證券程式碼或名稱，例如 AAPL 或貴州茅臺。 maxLength = 100 / minLength = 1 |
| `currency` | string 可選 | 可選，篩選搜尋結果的幣別。 |
| `source` | string 可選 | 限定查詢的行情源。 yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### 呼叫範例 · tools/call

````
{
  "name": "search_assets",
  "arguments": {
    "query": "AAPL",
    "currency": "USD"
  }
}
````

## `update_asset`

寫入 · 需開啟記錄權限並確認預覽

預覽調整持倉名稱、標籤、備註或開始日期。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 從 list_positions 獲取。 |
| `added_date` | string 可選 | 開始持有資產或記錄現金餘額的時間。ISO 8601 或 YYYY-MM-DD（當地中午）。可提前，往後調整不能越過首筆相關交易。改變開始時間不會移動開倉成交，後者需用 update_transaction 修改。 |
| `name` | string 可選 | 新名稱。行情資產傳空字串可恢復行情源名稱。 maxLength = 100 |
| `notes` | string 可選 | 在 WorthTrail 顯示的備註。 maxLength = 500 |
| `tags` | object 可選 | 標籤用「標籤組名稱或 ID → 標籤名稱或 ID」物件傳入。用 list_tags 查詢，用 save_tag_group 建立缺少的組或標籤。null 清除此組，省略的組保留原標籤。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "update_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "name": "Broker A holding"
  }
}
````

## `update_closing_record`

寫入 · 需開啟記錄權限並確認預覽

編輯已平倉持倉的價格、手續費、日期或備註，預覽已實現損益和關聯現金的變化。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 來自 list_closed_positions 的已平倉持倉。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `fee` | number | null 可選 | 持倉原幣的新平倉費用，傳 null 清除。僅在存在平倉成交時適用。 minimum = 0 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `price` | number 可選 | 持倉原幣的新平倉單價。 minimum = 0 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## 延伸閱讀

- [MCP 工具參考](https://worthtrail.app/zh-hant/mcp/tools/)
- [用 AI 查詢資產並確認投資交易](https://worthtrail.app/zh-hant/mcp/)
- [投資記帳與 MCP 更新記錄](https://worthtrail.app/zh-hant/changelog/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-11
