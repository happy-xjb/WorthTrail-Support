[HTML](https://worthtrail.app/zh/mcp/tools/transactions/)

# 投资交易与现金流水

本页列出「投资交易与现金流水」工具的权限、入参、结果和调用示例。 核对版本 v1.4.69。先读[通用权限、结果、错误和重试规则](https://worthtrail.app/zh/mcp/tools/#protocol)。

## 本页工具

- [`correct_holding`](https://worthtrail.app/zh/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/zh/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/zh/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/zh/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/zh/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/zh/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/zh/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/zh/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/zh/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/zh/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/zh/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/zh/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/zh/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/zh/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/zh/mcp/tools/transactions/#update_transaction)

## `correct_holding`

写入 · 需开启记录并确认预览

按日期设置实有数量或成本，预览校正值。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- |
| `asset_id` | string 必填 | 来自 list_positions 的持仓。 |
| `average_cost` | number 可选 | 资产原币的单位平均成本。 minimum = 0 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `diluted_cost` | number 可选 | 资产原币的单位摊薄成本，与 average_cost 择一填写。 minimum = 0 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `quantity` | number 可选 | 指定日应有的实际总数量。省略时沿用现有数量，仅校正成本。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

按流水 ID 预览删除支持的持仓、现金或负债流水，重新计算余额。删除不能用变更日志撤销。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string 必填 | 从 list_transactions 或 list_liability_transactions 获取。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

读取 · 需开启 Agent 访问并解锁

分页返回跨资产的交易时间线，可筛选日期、持仓、负债、类别或操作。

返回字段（按记录类型） · `records` · `next_offset`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 可选 | 仅查询涉及该资产的流水，支持未平仓和已平仓持仓。 |
| `category` | string 可选 |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string 可选 | 当日或之前。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string 可选 |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string 可选 | 仅查询涉及该负债的记录。 |
| `limit` | integer 可选 | 默认 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可选 | 翻页时要跳过的行数，默认 0。 minimum = 0 |
| `start_date` | string 可选 | 当日或之后。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 调用示例 · tools/call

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

读取 · 需开启 Agent 访问并解锁

返回指定持仓的买卖与校正，或现金账户的流水及记录 ID。

返回字段（按记录类型） · `asset` · `cash_account` · `currency` · `trades` · `entries`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 未平仓或已平仓持仓、现金账户，从 list_positions 或 list_closed_positions 获取。 |
| `limit` | integer 可选 | 默认 50。 maximum = 500 / minimum = 1 |

### 调用示例 · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

写入 · 需开启记录并确认预览

按提交顺序预检 1–100 行，返回逐行预览或 validation_failed。整批一个确认码、一个变更 ID。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `items` | array[object] 必填 | 按提交顺序排列的交易对象数组。每行含 type（cash_change、cash_interest、cash_fee、cash_transfer、buy、sell）及相应单笔工具的参数，行内省略 confirmation。 maxItems = 100 / minItems = 1 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览增加已有持仓份额，随后记录买入或已确认的基金申购。费用需有成交价，结算账户须同币种。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 从 list_positions 获取的持仓。 |
| `quantity` | number 必填 | 交易股数或份额。 exclusiveMinimum = 0 |
| `cash_account_id` | string 可选 | 买入时付款或卖出时收款的同币种现金账户。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `fee` | number 可选 | 原币交易费用，包括佣金或税费。买入增加成本和现金支出，卖出扣减已实现盈亏和实收款。需要 price。 minimum = 0 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `price` | number 可选 | 资产原币的成交单价。省略时只改数量，不调整平均成本，卖出也不记已实现盈亏。关联现金账户时必填。 minimum = 0 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览现金存取与余额。存入为正，支出为负。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 账户币种的带符号金额。 |
| `cash_account_id` | string 必填 | 来自 list_positions 的现金账户，kind 为 cash。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

记录独立现金费用，金额为正数，作为投资费用扣减余额。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 账户原币的正数费用。 exclusiveMinimum = 0 |
| `cash_account_id` | string 必填 | 支付费用的现金账户，来自 list_positions。 |
| `asset_id` | string 可选 | 费用关联的持仓，例如 ADR 托管费对应的股票。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

记录正数现金利息，计入投资收入并预览余额。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 账户原币的正数利息。 exclusiveMinimum = 0 |
| `cash_account_id` | string 必填 | 收到利息的现金账户，来自 list_positions。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览同币种划转或跨币种兑换，可关联佣金；跨币种需提供目标账户实收金额。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 源账户实际付出的金额，以源账户币种填写。 exclusiveMinimum = 0 |
| `from_cash_account_id` | string 必填 | 转出资金的账户。 |
| `to_cash_account_id` | string 必填 | 接收资金的账户。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `fee` | number 可选 | 划转或换汇佣金，使用付费账户币种。计入投资费用，和该笔划转一同撤销。 minimum = 0 |
| `fee_account` | string 可选 | 承担费用的账户。跨币种默认 destination，同币种默认 source。 source · destination |
| `fee_cash_account_id` | string 可选 | 另付费用的现金账户，例如港币兑人民币时从美元账户扣佣金。优先于 fee_account。 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `received_amount` | number 可选 | 目标账户的实收金额。跨币种必填，使用目标币种；同币种可省略或与 amount 相同。 exclusiveMinimum = 0 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

针对支持的股票或 ETF，按除权日与比例预览拆股、合股或送转。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 来自 list_positions 的上市证券持仓。 |
| `denominator` | integer 必填 | 变动前份数。例如一拆三取 1，五合一取 5，十送二取 10。不得与 numerator 相同。 minimum = 1 |
| `ex_date` | string 必填 | 拆股或送转生效的除权日，YYYY-MM-DD。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer 必填 | 变动后份数。例如一拆三取 3，五合一取 1，十送二取 12。 minimum = 1 |
| `kind` | string 可选 | 可选的操作类型。分子大于分母时默认 split，否则默认 reverse_split。 split · reverse_split · bonus_issue |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览卖出或基金赎回；数量需在可卖份额内。有成交价和成本时可计算已实现盈亏。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 从 list_positions 获取的持仓。 |
| `quantity` | number 必填 | 交易股数或份额。 exclusiveMinimum = 0 |
| `cash_account_id` | string 可选 | 买入时付款或卖出时收款的同币种现金账户。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `fee` | number 可选 | 原币交易费用，包括佣金或税费。买入增加成本和现金支出，卖出扣减已实现盈亏和实收款。需要 price。 minimum = 0 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `price` | number 可选 | 资产原币的成交单价。省略时只改数量，不调整平均成本，卖出也不记已实现盈亏。关联现金账户时必填。 minimum = 0 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览以新增份额到账的收益及对持仓的影响。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 来自 list_positions 的持仓。 |
| `quantity` | number 必填 | 收到的份额。 exclusiveMinimum = 0 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览修改现金流水或换汇关联金额，按类型更新相应记录。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string 必填 | list_transactions 返回的现金流水 ID。 |
| `amount` | number 可选 | 流水原币的新金额。手动调整可正可负，期初余额须非负，划转和换汇须大于 0。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `fee` | number | null 可选 | 仅用于划转或换汇。以付费账户币种填写新费用，null 或 0 清除关联费用。 minimum = 0 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `received_amount` | number 可选 | 仅用于跨币种换汇，以目标币种填写新实收金额。 exclusiveMinimum = 0 |
| `sent_amount` | number 可选 | 仅用于跨币种换汇，以源币种填写新付出金额。 exclusiveMinimum = 0 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

按流水 ID 修改可编辑的持仓变动。普通买卖、持仓校正和份额收益各自接受的字段不同。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string 必填 | list_transactions 返回的买入、卖出或持仓校正 ID。 |
| `action` | string 可选 | 默认沿用现有买卖方向。持仓校正不接受该字段。 buy · sell |
| `average_cost` | number | null 可选 | 持仓校正的单位平均成本；null 时按市价推算。仅用于持仓校正。 minimum = 0 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `fee` | number | null 可选 | 持仓原币的交易费用。null 或 0 清除，省略沿用原值。持仓校正不接受该字段。 minimum = 0 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `price` | number | null 可选 | 资产原币的单位成交价。null 清除，省略沿用原值。持仓校正不接受该字段。 minimum = 0 |
| `quantity` | number 可选 | 交易数量须为正数；对持仓校正表示目标数量。省略沿用原值。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

## 延伸阅读

- [WorthTrail MCP 工具参考](https://worthtrail.app/zh/mcp/tools/)
- [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)
- [投资记账与 MCP 更新记录](https://worthtrail.app/zh/changelog/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-11
