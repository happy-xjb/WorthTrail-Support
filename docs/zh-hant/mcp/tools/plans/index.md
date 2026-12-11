[HTML](https://worthtrail.app/zh-hant/mcp/tools/plans/)

# 負債、定存與定期計畫

「負債、定存與定期計畫」工具的權限、輸入參數、結果與呼叫範例。 已依 v1.4.69 核對。請先閱讀[權限、回應、錯誤與重試規則](https://worthtrail.app/zh-hant/mcp/tools/#protocol)。

## 本頁工具

- [`add_liability`](https://worthtrail.app/zh-hant/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/zh-hant/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/zh-hant/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/zh-hant/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/zh-hant/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/zh-hant/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/zh-hant/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/zh-hant/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/zh-hant/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/zh-hant/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/zh-hant/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/zh-hant/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/zh-hant/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/zh-hant/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/zh-hant/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/zh-hant/mcp/tools/plans/#update_liability)

## `add_liability`

寫入 · 需開啟記錄權限並確認預覽

預覽按餘額、名稱和幣別新建負債。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- |
| `balance` | number 必填 | 欠款金額。已還清的信用卡或授信帳戶可填 0。 minimum = 0 |
| `currency` | string 必填 | ISO 幣別程式碼。 |
| `name` | string 必填 | 負債名稱。 maxLength = 100 / minLength = 1 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `notes` | string 可選 | 在 WorthTrail 顯示的備註。 maxLength = 500 |
| `tags` | object 可選 | 標籤用「標籤組名稱或 ID → 標籤名稱或 ID」物件傳入。用 list_tags 查詢，用 save_tag_group 建立缺少的組或標籤。null 清除此組，省略的組保留原標籤。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "add_liability",
  "arguments": {
    "name": "Loan",
    "currency": "USD",
    "balance": 10000
  }
}
````

## `delete_liability`

寫入 · 需開啟記錄權限並確認預覽

預覽刪除負債及其流水和還款計劃，不可撤銷。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string 必填 | 從 list_liabilities 獲取。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回指定負債的還款、增加及餘額校正流水。

傳回欄位（依紀錄類型） · `liability` · `balance` · `state` · `transactions`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `liability_id` | string 必填 | 從 list_liabilities 獲取。 |
| `limit` | integer 可選 | 預設 50。 maximum = 500 / minimum = 1 |

### 呼叫範例 · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

讀取 · 需開啟 Agent 存取並解鎖 App

分頁傳回定投或還款計劃的執行記錄。

傳回欄位（依紀錄類型） · `runs` · `next_offset`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `end_date` | string 可選 | 應執行日期不晚於此日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 可選 | 預設 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可選 | 翻頁時要跳過的行數，預設 0。 minimum = 0 |
| `plan_id` | string 可選 | 僅檢視此計劃的執行記錄，從 list_recurring_plans 獲取 ID。 |
| `plan_kind` | string 可選 |  investment · repayment |
| `start_date` | string 可選 | 應執行日期不早於此日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼叫範例 · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回定投和還款計劃，可包含已結束計劃。

傳回欄位（依紀錄類型） · `plans`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `include_ended` | boolean 可選 | 包含已結束計劃，預設 false。 |

### 呼叫範例 · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

讀取 · 需開啟 Agent 存取並解鎖 App

分頁傳回定存的存入、付息、續存或支取記錄。

傳回欄位（依紀錄類型） · `events` · `next_offset`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- |
| `asset_id` | string 可選 | 只看此定存的事件。 |
| `limit` | integer 可選 | 預設 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可選 | 翻頁時要跳過的行數，預設 0。 minimum = 0 |

### 呼叫範例 · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回定存本金、利率、到期日與結算設定。

傳回欄位（依紀錄類型） · `term_deposits`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- |
| `include_closed` | boolean 可選 | 包含到期、支取或續存的記錄，預設 false。 |

### 呼叫範例 · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

寫入 · 需開啟記錄權限並確認預覽

預覽建立定存；指定存期或到期日，年利率按小數填寫。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- |
| `annual_rate` | number 必填 | 名義年利率按小數填寫，0.0215 表示 2.15%。 maximum = 1 / minimum = 0 |
| `currency` | string 必填 | ISO 幣別程式碼。 |
| `name` | string 必填 | 產品名稱。 maxLength = 100 / minLength = 1 |
| `principal` | number 必填 |  exclusiveMinimum = 0 |
| `at_maturity` | string 可選 | 預設 confirm_manually，屆時由使用者確認金額。 confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string 可選 | 用於支付本金的現金帳戶。 |
| `institution` | string 可選 | 銀行或機構名稱。 maxLength = 100 |
| `interest_destination` | string 可選 | 利息去向，預設為 add_to_deposit。選擇 cash_account 時需提供 payout_cash_account_id。 add_to_deposit · cash_account · external |
| `interest_frequency` | string 可選 | 預設 at_maturity，到期付息。 at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string 可選 |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string 可選 | 在 WorthTrail 顯示的備註。 maxLength = 500 |
| `payout_cash_account_id` | string 可選 | 收取利息及到期款項的現金帳戶。 |
| `start_date` | string 可選 | YYYY-MM-DD，預設今天，不可晚於今天。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object 可選 | 標籤用「標籤組名稱或 ID → 標籤名稱或 ID」物件傳入。用 list_tags 查詢，用 save_tag_group 建立缺少的組或標籤。null 清除此組，省略的組保留原標籤。 additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer 可選 |  maximum = 18250 / minimum = 1 |
| `term_months` | integer 可選 |  maximum = 600 / minimum = 1 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "open_term_deposit",
  "arguments": {
    "name": "Six-month deposit",
    "currency": "USD",
    "principal": 1000,
    "annual_rate": 0.02,
    "term_months": 6
  }
}
````

## `record_liability_increase`

寫入 · 需開啟記錄權限並確認預覽

預覽新增借款或其他負債增加額。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 新增的欠款金額。 exclusiveMinimum = 0 |
| `liability_id` | string 必填 | 來自 list_liabilities 的有效負債。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_liability_increase",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 250
  }
}
````

## `record_liability_repayment`

寫入 · 需開啟記錄權限並確認預覽

預覽一筆還款對負債及可選現金帳戶的影響。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 實際償還金額，不能超過欠款。 exclusiveMinimum = 0 |
| `liability_id` | string 必填 | 來自 list_liabilities 的有效負債。 |
| `cash_account_id` | string 可選 | 支付還款的現金帳戶。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "record_liability_repayment",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200
  }
}
````

## `save_investment_plan`

寫入 · 需開啟記錄權限並確認預覽

預覽建立或編輯定投計劃。新建時提供目標持倉及每期金額或數量。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 可選 | 每次投入金額，fixed_quantity 模式為每次份額。新建計劃必填。 exclusiveMinimum = 0 |
| `amount_mode` | string 可選 | 定額投資（預設），或每次買入固定份額。 fixed_amount · fixed_quantity |
| `asset_id` | string 可選 | 定投標的，從 list_positions 獲取。新建計劃必填。 |
| `cash_account_id` | string 可選 | 付款的同幣別現金帳戶。編輯時填 null 可取消關聯。 |
| `day_of_month` | integer 可選 | 每月執行日。月份較短時取月末，預設開始日期在月中的日數。 maximum = 31 / minimum = 1 |
| `end_date` | string | null 可選 | 可選結束日期 YYYY-MM-DD；編輯時傳 null 取消結束日期。 |
| `fixed_price` | number 可選 | 使用固定買入價。手動估值資產必填。 exclusiveMinimum = 0 |
| `frequency` | string 可選 | 新建計劃必填。 daily · weekly · biweekly · monthly |
| `plan_id` | string 可選 | 需編輯的計劃，從 list_recurring_plans 獲取。 |
| `start_date` | string 可選 | 起始日 YYYY-MM-DD，須為今天或之後。新建計劃預設今天。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string 可選 | 裝置本機時間 HH:mm，預設 09:00。 pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer 可選 | 每週或每兩週計劃的執行日。1 為週日，7 為週六，預設起始日對應的星期。 maximum = 7 / minimum = 1 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "save_investment_plan",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "amount": 100,
    "frequency": "monthly"
  }
}
````

## `save_repayment_plan`

寫入 · 需開啟記錄權限並確認預覽

預覽建立或編輯還款計劃，新計劃需提供負債與還款金額。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `allows_negative_cash` | boolean 可選 | 餘額將為負數時仍執行還款，預設 false。 |
| `amount` | number 可選 | 每次償還金額，新建計劃必填。 exclusiveMinimum = 0 |
| `cash_account_id` | string 可選 | 付款的同幣別現金帳戶。編輯時填 null 可取消關聯。 |
| `day_of_month` | integer 可選 | 每月執行日。月份較短時取月末，預設開始日期在月中的日數。 maximum = 31 / minimum = 1 |
| `end_date` | string | null 可選 | 可選結束日期 YYYY-MM-DD；編輯時傳 null 取消結束日期。 |
| `frequency` | string 可選 | 新建計劃必填。 daily · weekly · biweekly · monthly |
| `liability_id` | string 可選 | 從 list_liabilities 獲取，新建計劃必填。 |
| `plan_id` | string 可選 | 需編輯的計劃，從 list_recurring_plans 獲取。 |
| `start_date` | string 可選 | 起始日 YYYY-MM-DD，須為今天或之後。新建計劃預設今天。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string 可選 | 裝置本機時間 HH:mm，預設 09:00。 pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer 可選 | 每週或每兩週計劃的執行日。1 為週日，7 為週六，預設起始日對應的星期。 maximum = 7 / minimum = 1 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "save_repayment_plan",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200,
    "frequency": "monthly"
  }
}
````

## `set_liability_balance`

寫入 · 需開啟記錄權限並確認預覽

按實際欠款金額預覽一次餘額校正。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `balance` | number 必填 | 在該日期的實際欠款額。 minimum = 0 |
| `liability_id` | string 必填 | 從 list_liabilities 獲取。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "set_liability_balance",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "balance": 8500
  }
}
````

## `set_plan_state`

寫入 · 需開啟記錄權限並確認預覽

預覽暫停、繼續或結束指定計劃。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `plan_id` | string 必填 | 從 list_recurring_plans 獲取。 |
| `state` | string 必填 |  paused · active · ended |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "set_plan_state",
  "arguments": {
    "plan_id": "00000000-0000-4000-8000-000000000007",
    "state": "paused"
  }
}
````

## `settle_term_deposit`

寫入 · 需開啟記錄權限並確認預覽

預覽到期兌付、全部或部分提前支取；部分支取需填寫本金。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 來自 list_term_deposits 的定存 asset_id。 |
| `kind` | string 必填 |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string 可選 | 接收款項的同幣別現金帳戶。 |
| `date` | string 可選 | 發生時間。ISO 8601 未帶偏移時按裝置本機時間，YYYY-MM-DD 表示當地當天中午。預設當前時間，不可填未來日期。 |
| `fee` | number 可選 |  minimum = 0 |
| `interest` | number 可選 | 此次結算收到的利息。 minimum = 0 |
| `note` | string 可選 | 帳本中顯示的備註。 maxLength = 500 |
| `penalty` | number 可選 | 可能發生的提前支取罰金。 minimum = 0 |
| `principal` | number 可選 | 支取的本金，預設全部。partial_withdrawal 時必填。 exclusiveMinimum = 0 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "settle_term_deposit",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "kind": "partial_withdrawal",
    "principal": 100
  }
}
````

## `update_liability`

寫入 · 需開啟記錄權限並確認預覽

預覽更改負債名稱、開始日期、備註或標籤。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string 必填 | 從 list_liabilities 獲取。 |
| `name` | string 可選 | 新名稱。 maxLength = 100 / minLength = 1 |
| `notes` | string 可選 | 在 WorthTrail 顯示的備註。 maxLength = 500 |
| `start_date` | string 可選 | 期初欠款開始時間，ISO 8601 或 YYYY-MM-DD（當地中午）。省略時保留原值。不得晚於現在、第一筆後續流水或自動還款開始時間。 |
| `tags` | object 可選 | 標籤用「標籤組名稱或 ID → 標籤名稱或 ID」物件傳入。用 list_tags 查詢，用 save_tag_group 建立缺少的組或標籤。null 清除此組，省略的組保留原標籤。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## 延伸閱讀

- [MCP 工具參考](https://worthtrail.app/zh-hant/mcp/tools/)
- [用 AI 查詢資產並確認投資交易](https://worthtrail.app/zh-hant/mcp/)
- [投資記帳與 MCP 更新記錄](https://worthtrail.app/zh-hant/changelog/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-11
