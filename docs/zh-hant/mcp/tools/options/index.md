[HTML](https://worthtrail.app/zh-hant/mcp/tools/options/)

# 選擇權合約與交割

「選擇權合約與交割」工具的權限、輸入參數、結果與呼叫範例。 已依 v1.4.69 核對。請先閱讀[權限、回應、錯誤與重試規則](https://worthtrail.app/zh-hant/mcp/tools/#protocol)。

## 本頁工具

- [`add_option_position`](https://worthtrail.app/zh-hant/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/zh-hant/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/zh-hant/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/zh-hant/mcp/tools/options/#search_option_chain)

## `add_option_position`

寫入 · 需開啟記錄權限並確認預覽

預覽建立多頭或空頭合約。可傳查詢結果或手動輸入完整合約條款。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- |
| `premium` | number 必填 | 成交時的每股權利金，使用合約幣別。 minimum = 0 |
| `quantity` | integer 必填 | 非零整數合約數。正數為買入開倉，負數為賣出開倉。 |
| `cash_account_id` | string 可選 | 同幣別結算帳戶。買入選擇權支出為合約數 × 權利金 × 乘數 + 費用，賣出開倉實收按數量絕對值計算並扣費。 |
| `currency` | string 可選 | 手動輸入的合約幣別，預設 USD。 |
| `current_price` | number 可選 | 手動或歷史合約當前每股權利金估值，預設使用 premium。 minimum = 0 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `expiration` | string 可選 | 到期日 YYYY-MM-DD。手動輸入合約時必填；歷史補錄可用已過去的到期日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number 可選 | 合約幣別的開倉佣金或費用。 minimum = 0 |
| `multiplier` | number 可選 | 手動輸入時每份合約對應的股數，預設 100。 exclusiveMinimum = 0 |
| `name` | string 可選 | 自定義顯示名稱。 maxLength = 100 |
| `notes` | string 可選 | 在 WorthTrail 顯示的備註。 maxLength = 500 |
| `result_id` | string 可選 | 在市合約取自 search_option_chain。手動輸入合約條款時省略。 |
| `side` | string 可選 | 選擇權型別 call 或 put。未使用 result_id 時必填。 call · put |
| `strike` | number 可選 | 每股行權價。未使用 result_id 時必填。 exclusiveMinimum = 0 |
| `tags` | object 可選 | 標籤用「標籤組名稱或 ID → 標籤名稱或 ID」物件傳入。用 list_tags 查詢，用 save_tag_group 建立缺少的組或標籤。null 清除此組，省略的組保留原標籤。 additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string 可選 | 標的證券程式碼，例如 AMD。未使用 result_id 時必填。 maxLength = 30 / minLength = 1 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "add_option_position",
  "arguments": {
    "underlying": "AAPL",
    "expiration": "2027-01-15",
    "side": "put",
    "strike": 100,
    "currency": "USD",
    "quantity": -1,
    "premium": 2
  }
}
````

## `record_option_assignment`

寫入 · 需開啟記錄權限並確認預覽

預覽指派或行權、標的交割及可選現金結算。根據合約方向選對標的持倉。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 來自 list_positions 的未平倉選擇權持倉。 |
| `adjust_stock_cost_by_premium` | boolean 可選 | 取得股票時將淨權利金計入股票成本，對應選擇權已實現損益記為 0。預設 true。 |
| `cash_account_id` | string 可選 | 用於支付接收股票的款項或接收賣股款的同幣別現金帳戶。 |
| `create_manual_underlying` | boolean 可選 | 取得股票時，若未指定已有持倉或行情結果，true 允許建立手動估值股票持倉。預設 false。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `kind` | string 可選 | 空頭預設 assignment，多頭預設 exercise。 assignment · exercise |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `stock_fee` | number 可選 | 股票交割產生的佣金。 minimum = 0 |
| `underlying_asset_id` | string 可選 | 標的股票的已有持倉。交付股票時必填；取得股票時可指定已有持倉、行情結果，或允許建立手動持倉。 |
| `underlying_result_id` | string 可選 | 來自 search_assets。取得股票並新建行情持倉時使用，保留具體交易所與行情源。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_option_assignment",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "kind": "assignment",
    "underlying_asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_option_expiration`

寫入 · 需開啟記錄權限並確認預覽

預覽無價值到期平倉與可選費用。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 來自 list_positions 的未平倉選擇權持倉。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `fee` | number 可選 | 合約幣別的到期結算費用。 minimum = 0 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_option_expiration",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "fee": 1
  }
}
````

## `search_option_chain`

讀取 · 需開啟 Agent 存取並解鎖 App

按標的篩選到期日、認購或認沽及行權價，傳回可用合約與 result_id。

傳回欄位（依紀錄類型） · `underlying` · `expirations` · `contracts`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `underlying` | string 必填 | 標的證券程式碼，例如 AMD、KO 或 AAPL。 maxLength = 30 / minLength = 1 |
| `expiration` | string 可選 | 可選到期日 YYYY-MM-DD；省略時列出可用到期日及最近的選擇權鏈。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number 可選 | 行權價上限。 minimum = 0 |
| `min_strike` | number 可選 | 行權價下限。 minimum = 0 |
| `side` | string 可選 | 可按 call 或 put 篩選。 call · put |
| `source` | string 可選 | 選擇權行情源，預設 yahooFinance。 yahooFinance · webull |

### 呼叫範例 · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## 延伸閱讀

- [MCP 工具參考](https://worthtrail.app/zh-hant/mcp/tools/)
- [用 AI 查詢資產並確認投資交易](https://worthtrail.app/zh-hant/mcp/)
- [投資記帳與 MCP 更新記錄](https://worthtrail.app/zh-hant/changelog/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-11
