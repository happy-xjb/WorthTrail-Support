[HTML](https://worthtrail.app/zh/mcp/tools/income/)

# 分红与账单对账

本页列出「分红与账单对账」工具的权限、入参、结果和调用示例。 核对版本 v1.4.69。先读[通用权限、结果、错误和重试规则](https://worthtrail.app/zh/mcp/tools/#protocol)。

## 本页工具

- [`get_dividend_forecast`](https://worthtrail.app/zh/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/zh/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/zh/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/zh/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/zh/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/zh/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/zh/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/zh/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/zh/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/zh/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/zh/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/zh/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

读取 · 需开启 Agent 访问并解锁

返回未来十二个月的预计股息、分月金额与每项持仓的支付信息。

返回字段（按记录类型） · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

无输入参数。

### 调用示例 · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

读取 · 需开启 Agent 访问并解锁

返回持仓的股息入账方式、税率、现金账户及标签默认值。

返回字段（按记录类型） · `basis_tag_group` · `defaults` · `holdings`

无输入参数。

### 调用示例 · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

读取 · 需开启 Agent 访问并解锁

按账单日与时区重建证券数量和现金，可与预期余额比较并返回差额。

返回字段（按记录类型） · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- |
| `date` | string 必填 | 账单截止日，含当日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string 可选 | 仅查看此现金账户，未选标签时包含通过它结算的证券。 |
| `expected_cash` | object 可选 | 现金账户 ID 与预计期末余额的对应关系。 additionalProperties = {"type": "number"} |
| `expected_quantities` | object 可选 | 资产 ID 与预计期末数量的对应关系。省略的持仓不参与比较。 additionalProperties = {"type": "number"} |
| `limit` | integer 可选 | 默认 200。 maximum = 2000 / minimum = 1 |
| `offset` | integer 可选 | 翻页时要跳过的行数，默认 0。 minimum = 0 |
| `start_date` | string 可选 | 用于核对的流水起始日，含当日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string 可选 | 从 list_tags 获取的标签。 |
| `time_zone` | string 可选 | IANA 时区，例如 America/New_York。默认组合的报告时区。 |

### 调用示例 · tools/call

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

读取 · 需开启 Agent 访问并解锁

返回行情源提供的除息事件和每单位派息金额。

返回字段（按记录类型） · `holdings`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 可选 | 只看此资产的事件。 |

### 调用示例 · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

读取 · 需开启 Agent 访问并解锁

按除息日分页返回股息、税费和入账状态。

返回字段（按记录类型） · `records` · `next_offset`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- |
| `asset_id` | string 可选 | 只看此资产的股息。 |
| `end_date` | string 可选 | 除息日不晚于此日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 可选 | 默认 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可选 | 翻页时要跳过的行数，默认 0。 minimum = 0 |
| `start_date` | string 可选 | 除息日不早于此日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string 可选 |  pending · paid · ignored |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

一次预览对账调整。batch_id 可安全重试；同一 ID 用于不同参数会报错。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `batch_id` | string 必填 | 账单或校正批次的唯一稳定标识。 |
| `cash_entries` | array[object] 可选 | — |
| `cash_entries[].amount` | number 必填 | — |
| `cash_entries[].date` | string 必填 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `cash_entries[].cash_account_id` | string 可选 | 新增调账的现金账户。 |
| `cash_entries[].cash_entry_id` | string 可选 | 要编辑的现有手动现金调整记录。 |
| `cash_entries[].note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `cash_entries[].reference` | string 可选 | 新增调账行的唯一稳定标识。 |
| `date` | string 可选 | 预览现金时的账单截止日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] 可选 |  使用 update_dividend_record 的现金股息参数，不含 confirmation 或 accept_provider_revision。 |
| `dividends` | array[object] 可选 | — |
| `dividends[].asset_id` | string 必填 | 未平仓或已平仓持仓。 |
| `dividends[].ex_dividend_date` | string 必填 | 账单上的除息日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number 必填 |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string 必填 | 账单上的派息日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string 必填 | 唯一且稳定的股息标识。 |
| `dividends[].withholding_amount` | number 必填 |  minimum = 0 |
| `dividends[].cash_account_id` | string 可选 | 收款现金账户；省略则只记录收益。 |
| `dividends[].currency` | string 可选 | 股息币种，省略时使用持仓币种。 |
| `dividends[].eligible_quantity` | number 可选 |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] 可选 | 依次提供已有的税前金额、预扣税和费用手动调整记录 ID，零金额部分省略。 |
| `dividends[].fees` | number 可选 |  minimum = 0 |
| `dividends[].kind` | string 可选 |  regular · special |
| `dividends[].record_id` | string 可选 | 需要替换的已有行情源记录。 |
| `expected_cash` | object 可选 | 现金账户 ID 与预期末余额的对应关系。 additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean 可选 | 忽略除息日在平仓之后且未手动编辑的行情源股息。可用 tag_id 限定范围。 |
| `tag_id` | string 可选 | 仅影响此标签下的资产与账户，标签从 list_tags 获取。 |
| `time_zone` | string 可选 | 账单使用的 IANA 时区，例如 America/New_York。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

按稳定 reference 录入账单股息、预扣税和费用，或替换对应的行情源记录。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 未平仓或已平仓持仓。 |
| `ex_dividend_date` | string 必填 | 账单上的除息日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number 必填 |  exclusiveMinimum = 0 |
| `payment_date` | string 必填 | 账单上的派息日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string 必填 | 唯一且稳定的股息标识。 |
| `withholding_amount` | number 必填 |  minimum = 0 |
| `cash_account_id` | string 可选 | 收款现金账户；省略则只记录收益。 |
| `currency` | string 可选 | 股息币种，省略时使用持仓币种。 |
| `eligible_quantity` | number 可选 |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] 可选 | 依次提供已有的税前金额、预扣税和费用手动调整记录 ID，零金额部分省略。 |
| `fees` | number 可选 |  minimum = 0 |
| `kind` | string 可选 |  regular · special |
| `record_id` | string 可选 | 需要替换的已有行情源记录。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

选择股息默认规则所依据的标签组。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tag_group_id` | string | null 必填 | 从 list_tags 获取；null 表示不使用标签组。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

写入 · 需开启记录并确认预览

预览忽略或恢复一条股息记录。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `ignored` | boolean 必填 | — |
| `record_id` | string 必填 | 从 list_dividends 获取。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

设置标签或未分组持仓的股息默认值。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- |
| `default_id` | string 必填 | 用于默认规则的标签 ID，或 untagged。从 get_dividend_settings 获取。 |
| `cash_accounts` | object 可选 | 币种代码对应同币种现金账户 ID。null 清除该币种关联，省略的币种保留原账户。 additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string 可选 |  cash · reinvested |
| `update_existing_records` | boolean 可选 | 按原税率记账的已有记录也重新计算，默认 false。 |
| `withholding_rate` | number | null 可选 | 税率以小数表示，null 表示不预扣。 maximum = 1 / minimum = 0 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览修正指定股息的派息日、金额、税费或入账方式。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `record_id` | string 必填 | 从 list_dividends 获取。 |
| `accept_provider_revision` | boolean 可选 | 采纳行情源修订数据，单独使用，不附其他变更字段。 |
| `amount_per_unit` | number 可选 | 该记录币种的税前每单位股息。 minimum = 0 |
| `cash_account_id` | string | null 可选 | 现金派息时接收对应币种的账户。null 表示只记录收益。与持仓设置不同的收款方式仅适用于本条。 |
| `eligible_quantity` | number 可选 | 除息日符合派息条件的数量。 minimum = 0 |
| `fees` | number 可选 | 账单股息的确切费用。 minimum = 0 |
| `gross_amount` | number 可选 | 账单股息的确切税前总额。 exclusiveMinimum = 0 |
| `payment_date` | string 可选 | 实际派息日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string 可选 |  cash · reinvested |
| `reinvested_quantity` | number | null 可选 | 红利再投资取得的份额；null 使用派息日收盘价计算。 exclusiveMinimum = 0 |
| `withholding_amount` | number 可选 | 账单股息的确切预扣税额。 minimum = 0 |
| `withholding_rate` | number 可选 | 预扣税率按小数填写，0.1 表示 10%。 maximum = 1 / minimum = 0 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

为持仓预览新的股息税率、收取方式或现金账户。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 从 get_dividend_settings 获取有股息设置的持仓。 |
| `cash_account_id` | string | null 可选 | 现金派息时使用的同币种账户；null 表示仅记录收益。 |
| `receipt_method` | string 可选 |  cash · reinvested |
| `update_existing_records` | boolean 可选 | 是否同步重算使用原税率的已有记录。默认 false，仅应用于后续股息。 |
| `withholding_rate` | number | null 可选 | 税率以小数表示，null 表示不预扣。 maximum = 1 / minimum = 0 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## 延伸阅读

- [WorthTrail MCP 工具参考](https://worthtrail.app/zh/mcp/tools/)
- [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)
- [投资记账与 MCP 更新记录](https://worthtrail.app/zh/changelog/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-11
