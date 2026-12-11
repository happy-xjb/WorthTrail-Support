[HTML](https://worthtrail.app/zh/mcp/tools/plans/)

# 负债、定存与定期计划

本页列出「负债、定存与定期计划」工具的权限、入参、结果和调用示例。 核对版本 v1.4.69。先读[通用权限、结果、错误和重试规则](https://worthtrail.app/zh/mcp/tools/#protocol)。

## 本页工具

- [`add_liability`](https://worthtrail.app/zh/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/zh/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/zh/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/zh/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/zh/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/zh/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/zh/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/zh/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/zh/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/zh/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/zh/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/zh/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/zh/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/zh/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/zh/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/zh/mcp/tools/plans/#update_liability)

## `add_liability`

写入 · 需开启记录并确认预览

预览按余额、名称和币种新建负债。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- |
| `balance` | number 必填 | 欠款金额。已还清的信用卡或授信账户可填 0。 minimum = 0 |
| `currency` | string 必填 | ISO 币种代码。 |
| `name` | string 必填 | 负债名称。 maxLength = 100 / minLength = 1 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `notes` | string 可选 | 在 WorthTrail 显示的备注。 maxLength = 500 |
| `tags` | object 可选 | 标签用「标签组名称或 ID → 标签名称或 ID」对象传入。用 list_tags 查询，用 save_tag_group 建立缺少的组或标签。null 清除此组，省略的组保留原标签。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览删除负债及其流水和还款计划，不可撤销。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string 必填 | 从 list_liabilities 获取。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

读取 · 需开启 Agent 访问并解锁

返回指定负债的还款、增加及余额校正流水。

返回字段（按记录类型） · `liability` · `balance` · `state` · `transactions`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `liability_id` | string 必填 | 从 list_liabilities 获取。 |
| `limit` | integer 可选 | 默认 50。 maximum = 500 / minimum = 1 |

### 调用示例 · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

读取 · 需开启 Agent 访问并解锁

分页返回定投或还款计划的执行记录。

返回字段（按记录类型） · `runs` · `next_offset`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `end_date` | string 可选 | 应执行日期不晚于此日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 可选 | 默认 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可选 | 翻页时要跳过的行数，默认 0。 minimum = 0 |
| `plan_id` | string 可选 | 仅查看此计划的执行记录，从 list_recurring_plans 获取 ID。 |
| `plan_kind` | string 可选 |  investment · repayment |
| `start_date` | string 可选 | 应执行日期不早于此日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 调用示例 · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

读取 · 需开启 Agent 访问并解锁

返回定投和还款计划，可包含已结束计划。

返回字段（按记录类型） · `plans`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `include_ended` | boolean 可选 | 包含已结束计划，默认 false。 |

### 调用示例 · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

读取 · 需开启 Agent 访问并解锁

分页返回定存的存入、付息、续存或支取记录。

返回字段（按记录类型） · `events` · `next_offset`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- |
| `asset_id` | string 可选 | 只看此定存的事件。 |
| `limit` | integer 可选 | 默认 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可选 | 翻页时要跳过的行数，默认 0。 minimum = 0 |

### 调用示例 · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

读取 · 需开启 Agent 访问并解锁

返回定存本金、利率、到期日与结算设置。

返回字段（按记录类型） · `term_deposits`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- |
| `include_closed` | boolean 可选 | 包含到期、支取或续存的记录，默认 false。 |

### 调用示例 · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

写入 · 需开启记录并确认预览

预览建立定存；指定存期或到期日，年利率按小数填写。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- |
| `annual_rate` | number 必填 | 名义年利率按小数填写，0.0215 表示 2.15%。 maximum = 1 / minimum = 0 |
| `currency` | string 必填 | ISO 币种代码。 |
| `name` | string 必填 | 产品名称。 maxLength = 100 / minLength = 1 |
| `principal` | number 必填 |  exclusiveMinimum = 0 |
| `at_maturity` | string 可选 | 默认 confirm_manually，届时由用户确认金额。 confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string 可选 | 用于支付本金的现金账户。 |
| `institution` | string 可选 | 银行或机构名称。 maxLength = 100 |
| `interest_destination` | string 可选 | 利息去向，默认为 add_to_deposit。选择 cash_account 时需提供 payout_cash_account_id。 add_to_deposit · cash_account · external |
| `interest_frequency` | string 可选 | 默认 at_maturity，到期付息。 at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string 可选 |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string 可选 | 在 WorthTrail 显示的备注。 maxLength = 500 |
| `payout_cash_account_id` | string 可选 | 收取利息及到期款项的现金账户。 |
| `start_date` | string 可选 | YYYY-MM-DD，默认今天，不可晚于今天。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object 可选 | 标签用「标签组名称或 ID → 标签名称或 ID」对象传入。用 list_tags 查询，用 save_tag_group 建立缺少的组或标签。null 清除此组，省略的组保留原标签。 additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer 可选 |  maximum = 18250 / minimum = 1 |
| `term_months` | integer 可选 |  maximum = 600 / minimum = 1 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览新增借款或其他负债增加额。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 新增的欠款金额。 exclusiveMinimum = 0 |
| `liability_id` | string 必填 | 来自 list_liabilities 的有效负债。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览一笔还款对负债及可选现金账户的影响。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 必填 | 实际偿还金额，不能超过欠款。 exclusiveMinimum = 0 |
| `liability_id` | string 必填 | 来自 list_liabilities 的有效负债。 |
| `cash_account_id` | string 可选 | 支付还款的现金账户。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览创建或编辑定投计划。新建时提供目标持仓及每期金额或数量。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number 可选 | 每次投入金额，fixed_quantity 模式为每次份额。新建计划必填。 exclusiveMinimum = 0 |
| `amount_mode` | string 可选 | 定额投资（默认），或每次买入固定份额。 fixed_amount · fixed_quantity |
| `asset_id` | string 可选 | 定投标的，从 list_positions 获取。新建计划必填。 |
| `cash_account_id` | string 可选 | 付款的同币种现金账户。编辑时填 null 可取消关联。 |
| `day_of_month` | integer 可选 | 每月执行日。月份较短时取月末，默认开始日期在月中的日数。 maximum = 31 / minimum = 1 |
| `end_date` | string | null 可选 | 可选结束日期 YYYY-MM-DD；编辑时传 null 取消结束日期。 |
| `fixed_price` | number 可选 | 使用固定买入价。手动估值资产必填。 exclusiveMinimum = 0 |
| `frequency` | string 可选 | 新建计划必填。 daily · weekly · biweekly · monthly |
| `plan_id` | string 可选 | 需编辑的计划，从 list_recurring_plans 获取。 |
| `start_date` | string 可选 | 起始日 YYYY-MM-DD，须为今天或之后。新建计划默认今天。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string 可选 | 设备本地时间 HH:mm，默认 09:00。 pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer 可选 | 每周或每两周计划的执行日。1 为周日，7 为周六，默认起始日对应的星期。 maximum = 7 / minimum = 1 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览创建或编辑还款计划，新计划需提供负债与还款金额。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `allows_negative_cash` | boolean 可选 | 余额将为负数时仍执行还款，默认 false。 |
| `amount` | number 可选 | 每次偿还金额，新建计划必填。 exclusiveMinimum = 0 |
| `cash_account_id` | string 可选 | 付款的同币种现金账户。编辑时填 null 可取消关联。 |
| `day_of_month` | integer 可选 | 每月执行日。月份较短时取月末，默认开始日期在月中的日数。 maximum = 31 / minimum = 1 |
| `end_date` | string | null 可选 | 可选结束日期 YYYY-MM-DD；编辑时传 null 取消结束日期。 |
| `frequency` | string 可选 | 新建计划必填。 daily · weekly · biweekly · monthly |
| `liability_id` | string 可选 | 从 list_liabilities 获取，新建计划必填。 |
| `plan_id` | string 可选 | 需编辑的计划，从 list_recurring_plans 获取。 |
| `start_date` | string 可选 | 起始日 YYYY-MM-DD，须为今天或之后。新建计划默认今天。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string 可选 | 设备本地时间 HH:mm，默认 09:00。 pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer 可选 | 每周或每两周计划的执行日。1 为周日，7 为周六，默认起始日对应的星期。 maximum = 7 / minimum = 1 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

按实际欠款金额预览一次余额校正。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `balance` | number 必填 | 在该日期的实际欠款额。 minimum = 0 |
| `liability_id` | string 必填 | 从 list_liabilities 获取。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览暂停、继续或结束指定计划。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `plan_id` | string 必填 | 从 list_recurring_plans 获取。 |
| `state` | string 必填 |  paused · active · ended |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览到期兑付、全部或部分提前支取；部分支取需填写本金。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 来自 list_term_deposits 的定存 asset_id。 |
| `kind` | string 必填 |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string 可选 | 接收款项的同币种现金账户。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `fee` | number 可选 |  minimum = 0 |
| `interest` | number 可选 | 此次结算收到的利息。 minimum = 0 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `penalty` | number 可选 | 可能发生的提前支取罚金。 minimum = 0 |
| `principal` | number 可选 | 支取的本金，默认全部。partial_withdrawal 时必填。 exclusiveMinimum = 0 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览更改负债名称、开始日期、备注或标签。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string 必填 | 从 list_liabilities 获取。 |
| `name` | string 可选 | 新名称。 maxLength = 100 / minLength = 1 |
| `notes` | string 可选 | 在 WorthTrail 显示的备注。 maxLength = 500 |
| `start_date` | string 可选 | 期初欠款开始时间，ISO 8601 或 YYYY-MM-DD（当地中午）。省略时保留原值。不得晚于现在、第一笔后续流水或自动还款开始时间。 |
| `tags` | object 可选 | 标签用「标签组名称或 ID → 标签名称或 ID」对象传入。用 list_tags 查询，用 save_tag_group 建立缺少的组或标签。null 清除此组，省略的组保留原标签。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## 延伸阅读

- [WorthTrail MCP 工具参考](https://worthtrail.app/zh/mcp/tools/)
- [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)
- [投资记账与 MCP 更新记录](https://worthtrail.app/zh/changelog/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-11
