[HTML](https://worthtrail.app/zh-hant/mcp/tools/transactions/)

# 投資交易與現金明細

「投資交易與現金明細」工具的權限、輸入參數、結果與呼叫範例。 已依 v1.4.69 核對。請先閱讀[權限、回應、錯誤與重試規則](https://worthtrail.app/zh-hant/mcp/tools/#protocol)。

## 本頁工具

- [`correct_holding`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/zh-hant/mcp/tools/transactions/#update_transaction)

## `correct_holding`

寫入 · 需開啟記錄權限並確認預覽

按日期設定實有數量或成本，預覽校正值。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- |
| `asset_id` | string 必填 | 來自 list_positions 的持倉。 |
| `average_cost` | number 可選 | 資產原幣的單位平均成本。 minimum = 0 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `diluted_cost` | number 可選 | 資產原幣的單位攤薄成本，與 average_cost 擇一填寫。 minimum = 0 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `quantity` | number 可選 | 指定日應有的實際總數量。省略時沿用現有數量，僅校正成本。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "correct_holding",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 20,
    "average_cost": 125
  }
}
````

## `delete_transaction`

寫入 · 需開啟記錄權限並確認預覽

按流水 ID 預覽刪除支援的持倉、現金或負債流水，重新計算餘額。刪除不能用變更紀錄撤銷。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string 必填 | 從 list_transactions 或 list_liability_transactions 獲取。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

讀取 · 需開啟 Agent 存取並解鎖 App

分頁傳回跨資產的交易時間線，可篩選日期、持倉、負債、類別或操作。

傳回欄位（依紀錄類型） · `records` · `next_offset`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 可選 | 僅查詢涉及該資產的流水，支援未平倉和已平倉持倉。 |
| `category` | string 可選 |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string 可選 | 當日或之前。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string 可選 |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string 可選 | 僅查詢涉及該負債的記錄。 |
| `limit` | integer 可選 | 預設 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可選 | 翻頁時要跳過的行數，預設 0。 minimum = 0 |
| `start_date` | string 可選 | 當日或之後。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼叫範例 · tools/call

````
{
  "name": "list_history",
  "arguments": {
    "start_date": "2026-06-01",
    "end_date": "2026-06-30"
  }
}
````

## `list_transactions`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回指定持倉的買賣與校正，或現金帳戶的流水及記錄 ID。

傳回欄位（依紀錄類型） · `asset` · `cash_account` · `currency` · `trades` · `entries`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 未平倉或已平倉持倉、現金帳戶，從 list_positions 或 list_closed_positions 獲取。 |
| `limit` | integer 可選 | 預設 50。 maximum = 500 / minimum = 1 |

### 呼叫範例 · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

寫入 · 需開啟記錄權限並確認預覽

按提交順序預檢 1–100 行，傳回逐行預覽或 validation_failed。整批一個確認碼、一個變更 ID。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `items` | array[object] 必填 | 按提交順序排列的交易物件陣列。每行含 type（cash_change、cash_interest、cash_fee、cash_transfer、buy、sell）及相應單筆工具的參數，行內省略 confirmation。 maxItems = 100 / minItems = 1 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_batch_transactions",
  "arguments": {
    "items": [
      {
        "type": "buy",
        "asset_id": "00000000-0000-4000-8000-000000000001",
        "quantity": 5,
        "price": 80,
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "date": "2026-06-02"
      },
      {
        "type": "cash_fee",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 2,
        "date": "2026-06-03"
      },
      {
        "type": "cash_interest",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 4,
        "date": "2026-06-04"
      }
    ]
  }
}
````

## `record_buy`

寫入 · 需開啟記錄權限並確認預覽

預覽增加已有持倉單位數，隨後記錄買入或已確認的基金申購。費用需有成交價，結算帳戶須同幣別。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 從 list_positions 獲取的持倉。 |
| `quantity` | number 必填 | 交易股數或份額。 exclusiveMinimum = 0 |
| `cash_account_id` | string 可選 | 買入時付款或賣出時收款的同幣別現金帳戶。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `fee` | number 可選 | 原幣交易費用，包括佣金或稅費。買入增加成本和現金支出，賣出扣減已實現損益和實收款。需要 price。 minimum = 0 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `price` | number 可選 | 資產原幣的成交單價。省略時只改數量，不調整平均成本，賣出也不記已實現損益。關聯現金帳戶時必填。 minimum = 0 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_buy",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 10,
    "price": 125,
    "fee": 1,
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "date": "2026-06-02T10:30:00-04:00"
  }
}
````

## `record_cash_change`

寫入 · 需開啟記錄權限並確認預覽

預覽現金存取與餘額。存入為正，支出為負。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 帳戶幣別的帶符號金額。 |
| `cash_account_id` | string 必填 | 來自 list_positions 的現金帳戶，kind 為 cash。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_cash_change",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 500
  }
}
````

## `record_cash_fee`

寫入 · 需開啟記錄權限並確認預覽

記錄獨立現金費用，金額為正數，作為投資費用扣減餘額。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 帳戶原幣的正數費用。 exclusiveMinimum = 0 |
| `cash_account_id` | string 必填 | 支付費用的現金帳戶，來自 list_positions。 |
| `asset_id` | string 可選 | 費用關聯的持倉，例如 ADR 託管費對應的股票。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_cash_fee",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 2
  }
}
````

## `record_cash_interest`

寫入 · 需開啟記錄權限並確認預覽

記錄正數現金利息，計入投資收入並預覽餘額。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 帳戶原幣的正數利息。 exclusiveMinimum = 0 |
| `cash_account_id` | string 必填 | 收到利息的現金帳戶，來自 list_positions。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_cash_interest",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 4
  }
}
````

## `record_cash_transfer`

寫入 · 需開啟記錄權限並確認預覽

預覽同幣別劃轉或跨幣別兌換，可關聯佣金；跨幣別需提供目標帳戶實收金額。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 源帳戶實際付出的金額，以源帳戶幣別填寫。 exclusiveMinimum = 0 |
| `from_cash_account_id` | string 必填 | 轉出資金的帳戶。 |
| `to_cash_account_id` | string 必填 | 接收資金的帳戶。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `fee` | number 可選 | 劃轉或換匯佣金，使用付費帳戶幣別。計入投資費用，和該筆劃轉一同撤銷。 minimum = 0 |
| `fee_account` | string 可選 | 承擔費用的帳戶。跨幣別預設 destination，同幣別預設 source。 source · destination |
| `fee_cash_account_id` | string 可選 | 另付費用的現金帳戶，例如港幣兌人民幣時從美元帳戶扣佣金。優先於 fee_account。 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `received_amount` | number 可選 | 目標帳戶的實收金額。跨幣別必填，使用目標幣別；同幣別可省略或與 amount 相同。 exclusiveMinimum = 0 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_cash_transfer",
  "arguments": {
    "from_cash_account_id": "00000000-0000-4000-8000-000000000002",
    "to_cash_account_id": "00000000-0000-4000-8000-000000000003",
    "amount": 100,
    "received_amount": 720
  }
}
````

## `record_corporate_action`

寫入 · 需開啟記錄權限並確認預覽

針對支援的股票或 ETF，按除權日與比例預覽拆股、合股或送轉。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 來自 list_positions 的上市證券持倉。 |
| `denominator` | integer 必填 | 變動前份數。例如一拆三取 1，五合一取 5，十送二取 10。不得與 numerator 相同。 minimum = 1 |
| `ex_date` | string 必填 | 拆股或送轉生效的除權日，YYYY-MM-DD。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer 必填 | 變動後份數。例如一拆三取 3，五合一取 1，十送二取 12。 minimum = 1 |
| `kind` | string 可選 | 可選的操作型別。分子大於分母時預設 split，否則預設 reverse_split。 split · reverse_split · bonus_issue |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_corporate_action",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "ex_date": "2026-06-02",
    "numerator": 3,
    "denominator": 1
  }
}
````

## `record_sell`

寫入 · 需開啟記錄權限並確認預覽

預覽賣出或基金贖回；數量需在可賣份額內。有成交價和成本時可計算已實現損益。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 從 list_positions 獲取的持倉。 |
| `quantity` | number 必填 | 交易股數或份額。 exclusiveMinimum = 0 |
| `cash_account_id` | string 可選 | 買入時付款或賣出時收款的同幣別現金帳戶。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `fee` | number 可選 | 原幣交易費用，包括佣金或稅費。買入增加成本和現金支出，賣出扣減已實現損益和實收款。需要 price。 minimum = 0 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `price` | number 可選 | 資產原幣的成交單價。省略時只改數量，不調整平均成本，賣出也不記已實現損益。關聯現金帳戶時必填。 minimum = 0 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_sell",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 3,
    "price": 130,
    "fee": 1
  }
}
````

## `record_unit_yield`

寫入 · 需開啟記錄權限並確認預覽

預覽以新增份額到帳的收益及對持倉的影響。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 來自 list_positions 的持倉。 |
| `quantity` | number 必填 | 收到的份額。 exclusiveMinimum = 0 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_unit_yield",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 0.5
  }
}
````

## `update_cash_transaction`

寫入 · 需開啟記錄權限並確認預覽

預覽修改現金明細或換匯關聯金額，按型別更新相應記錄。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string 必填 | list_transactions 傳回的現金明細 ID。 |
| `amount` | number 可選 | 流水原幣的新金額。手動調整可正可負，期初餘額須非負，劃轉和換匯須大於 0。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `fee` | number | null 可選 | 僅用於劃轉或換匯。以付費帳戶幣別填寫新費用，null 或 0 清除關聯費用。 minimum = 0 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `received_amount` | number 可選 | 僅用於跨幣別換匯，以目標幣別填寫新實收金額。 exclusiveMinimum = 0 |
| `sent_amount` | number 可選 | 僅用於跨幣別換匯，以源幣別填寫新付出金額。 exclusiveMinimum = 0 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "update_cash_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "amount": 480
  }
}
````

## `update_transaction`

寫入 · 需開啟記錄權限並確認預覽

按流水 ID 修改可編輯的持倉變動。普通買賣、持倉校正和份額收益各自接受的欄位不同。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string 必填 | list_transactions 傳回的買入、賣出或持倉校正 ID。 |
| `action` | string 可選 | 預設沿用現有買賣方向。持倉校正不接受該欄位。 buy · sell |
| `average_cost` | number | null 可選 | 持倉校正的單位平均成本；null 時按市價推算。僅用於持倉校正。 minimum = 0 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `fee` | number | null 可選 | 持倉原幣的交易費用。null 或 0 清除，省略沿用原值。持倉校正不接受該欄位。 minimum = 0 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `price` | number | null 可選 | 資產原幣的單位成交價。null 清除，省略沿用原值。持倉校正不接受該欄位。 minimum = 0 |
| `quantity` | number 可選 | 交易數量須為正數；對持倉校正表示目標數量。省略沿用原值。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "update_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "quantity": 4,
    "price": 120
  }
}
````

## 延伸閱讀

- [MCP 工具參考](https://worthtrail.app/zh-hant/mcp/tools/)
- [用 AI 查詢資產並確認投資交易](https://worthtrail.app/zh-hant/mcp/)
- [投資記帳與 MCP 更新記錄](https://worthtrail.app/zh-hant/changelog/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-11
