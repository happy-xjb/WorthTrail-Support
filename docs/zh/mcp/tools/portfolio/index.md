[HTML](https://worthtrail.app/zh/mcp/tools/portfolio/)

# 资产、收益与历史快照

本页列出「资产、收益与历史快照」工具的权限、入参、结果和调用示例。 核对版本 v1.4.69。先读[通用权限、结果、错误和重试规则](https://worthtrail.app/zh/mcp/tools/#protocol)。

## 本页工具

- [`create_snapshot`](https://worthtrail.app/zh/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/zh/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/zh/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/zh/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/zh/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/zh/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/zh/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/zh/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

写入 · 需开启记录并确认预览

预览并保存今天的手动快照，可替换今日已有手动快照。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

写入 · 需开启记录并确认预览

预览按 ID 删除历史记录。此操作不可撤销，自动历史可能再次补齐。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- |
| `snapshot_ids` | array[string] 必填 | list_snapshot_records 返回的记录 ID 列表。 maxItems = 500 / minItems = 1 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

读取 · 需开启 Agent 访问并解锁

按标签组汇总成员、资产、负债、净额与占比，包含未标记项。

返回字段（按记录类型） · `tag_group` · `total_assets` · `groups`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `tag_group_id` | string 必填 | 从 list_tags 获取。 |
| `currency` | string 可选 | 展示金额使用的 ISO 币种代码，默认组合主币种。 |

### 调用示例 · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

读取 · 需开启 Agent 访问并解锁

返回某资产在已记录日期的份额、价格、成本、市值与待派股息，支持翻页。

返回字段（按记录类型） · `asset_id` · `days` · `next_offset`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 从 list_positions、list_closed_positions 或历史快照获取。 |
| `currency` | string 可选 | 展示金额使用的 ISO 币种代码，默认组合主币种。 |
| `end_date` | string 可选 | 截止日，包含当日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 可选 | 默认 500。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可选 | 翻页时要跳过的行数，默认 0。 minimum = 0 |
| `start_date` | string 可选 | 起始日，包含当日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 调用示例 · tools/call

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

读取 · 需开启 Agent 访问并解锁

返回有成本持仓的成本、市值、已实现及浮动盈亏和已平仓结果。

返回字段（按记录类型） · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string 可选 | 展示金额使用的 ISO 币种代码，默认组合主币种。 |

### 调用示例 · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

读取 · 需开启 Agent 访问并解锁

返回各期盈亏、收益率和期末价值；可按持仓拆分收益贡献。

返回字段（按记录类型） · `period` · `scope` · `periods` · `next_offset`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- |
| `asset_id` | string 可选 | 统计范围为 asset 时使用。 |
| `currency` | string 可选 | 展示金额使用的 ISO 币种代码，默认组合主币种。 |
| `end_date` | string 可选 | 仅返回开始日期不晚于此日的期间。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean 可选 | 分列各资产和负债的收益贡献，每次最多 400 个期间。 |
| `limit` | integer 可选 | 默认 400。 maximum = 5000 / minimum = 1 |
| `offset` | integer 可选 | 翻页时要跳过的行数，默认 0。 minimum = 0 |
| `period` | string 可选 | 默认 day，按日统计。 day · week · month · year |
| `scope` | string 可选 | 默认 net_worth。按资产需 asset_id，可为未平仓或已平仓持仓；按标签需 tag_group_id，限定其中一个标签时再给 tag_id。 net_worth · total_assets · asset · tag |
| `start_date` | string 可选 | 仅返回开始日期不早于此日的期间。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 可选 | 范围为 tag 时填写，从 list_tags 获取。 |
| `tag_id` | string 可选 | 限定组内的一个标签。省略时统计整组。 |

### 调用示例 · tools/call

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

读取 · 需开启 Agent 访问并解锁

返回报价刷新状态、行情源、历史缺口以及回填进度。

返回字段（按记录类型） · `quotes` · `incomplete_history_days` · `price_history_gaps`

无输入参数。

### 调用示例 · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

读取 · 需开启 Agent 访问并解锁

返回当前与最大回撤以及各段高点、低点、恢复日。

返回字段（按记录类型） · `current_drawdown` · `maximum_drawdown` · `declines`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string 必填 | 1W、1M、3M、6M、1Y 为截至目前的区间；MTD 和 YTD 为本月和本年至今；ALL 为全部历史；CUSTOM 需起止日期。 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string 可选 | 统计范围为 asset 时使用。 |
| `currency` | string 可选 | 展示金额使用的 ISO 币种代码，默认组合主币种。 |
| `end_date` | string 可选 | CUSTOM 区间的结束日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean 可选 | 同时返回逐日回撤，默认 false。 |
| `scope` | string 可选 | 默认 net_worth。按资产需 asset_id，可为未平仓或已平仓持仓；按标签需 tag_group_id，限定其中一个标签时再给 tag_id。 net_worth · total_assets · asset · tag |
| `start_date` | string 可选 | CUSTOM 区间的开始日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 可选 | 范围为 tag 时填写，从 list_tags 获取。 |
| `tag_id` | string 可选 | 限定组内的一个标签。省略时统计整组。 |

### 调用示例 · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

读取 · 需开启 Agent 访问并解锁

返回相对美元与主币种的汇率及来源；指定日期时使用该日历史记录。

返回字段（按记录类型） · `units_per_usd` · `value_in_base_currency` · `base_currency`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string 可选 | 过去某一天，读取当天保存的汇率。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 调用示例 · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

读取 · 需开启 Agent 访问并解锁

返回 FIRE 设置、统计范围、目标、被动收入与达成时间估算。

返回字段（按记录类型） · `settings` · `counted_scope` · `counted` · `passive_income`

无输入参数。

### 调用示例 · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

读取 · 需开启 Agent 访问并解锁

返回报告币种的净资产、总资产、总负债、持仓数量与有成本部分的浮动盈亏。

返回字段（按记录类型） · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- |
| `currency` | string 可选 | 展示金额使用的 ISO 币种代码，默认组合主币种。 |

### 调用示例 · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

读取 · 需开启 Agent 访问并解锁

返回所选范围的起止价值、变化及收益率；历史不足时相关字段可为空。CUSTOM 需起止日期。

返回字段（按记录类型） · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- |
| `range` | string 必填 | 1W、1M、3M、6M、1Y 为截至目前的区间；MTD 和 YTD 为本月和本年至今；ALL 为全部历史；CUSTOM 需起止日期。 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string 可选 | 统计范围为 asset 时使用。 |
| `currency` | string 可选 | 展示金额使用的 ISO 币种代码，默认组合主币种。 |
| `curve` | string 可选 | value 为价值曲线（默认），earnings 为从区间起点累计的盈亏曲线。 value · earnings |
| `end_date` | string 可选 | CUSTOM 区间的结束日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean 可选 | 同时返回图上各数据点，默认 false。 |
| `scope` | string 可选 | 默认 net_worth。按资产需 asset_id，可为未平仓或已平仓持仓；按标签需 tag_group_id，限定其中一个标签时再给 tag_id。 net_worth · total_assets · asset · tag |
| `start_date` | string 可选 | CUSTOM 区间的开始日期。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 可选 | 范围为 tag 时填写，从 list_tags 获取。 |
| `tag_id` | string 可选 | 限定组内的一个标签。省略时统计整组。 |

### 调用示例 · tools/call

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

读取 · 需开启 Agent 访问并解锁

返回一份历史记录的资产、负债、汇率、数量、价格来源和完整性。

返回字段（按记录类型） · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string 可选 | 展示金额使用的 ISO 币种代码，默认组合主币种。 |
| `date` | string 可选 | 选择对应日期的每日记录。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string 可选 | 来自 list_snapshot_records 的记录。 |

### 调用示例 · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

读取 · 需开启 Agent 访问并解锁

返回净资产与资产负债历史点及日期数。max_points 控制抽样。

返回字段（按记录类型） · `currency` · `day_count` · `points`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- |
| `currency` | string 可选 | 展示金额使用的 ISO 币种代码，默认组合主币种。 |
| `end_date` | string 可选 | 截止日，含当日，默认为今天。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer 可选 | 默认 120。 maximum = 20000 / minimum = 2 |
| `start_date` | string 可选 | 起始日，含当日，默认最早记录日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 调用示例 · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

读取 · 需开启 Agent 访问并解锁

返回负债合计及各项负债的余额、状态和标签。

返回字段（按记录类型） · `currency` · `total` · `liabilities`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string 可选 | 展示金额使用的 ISO 币种代码，默认组合主币种。 |

### 调用示例 · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

读取 · 需开启 Agent 访问并解锁

返回未平仓持仓和现金的 ID、原币、数量、市值、成本、标签与权重。报告币种用于估值，category 可筛选品类。

返回字段（按记录类型） · `currency` · `as_of` · `positions`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- |
| `category` | string 可选 | 按品类筛选。custom 包含现金、定存和手动估值资产。 stock · bond · option · future · fund · crypto · custom |
| `currency` | string 可选 | 展示金额使用的 ISO 币种代码，默认组合主币种。 |

### 调用示例 · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

读取 · 需开启 Agent 访问并解锁

返回可按 ID 查阅的历史记录、日期和来源。

返回字段（按记录类型） · `currency` · `records`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `end_date` | string 可选 | 结束日期，YYYY-MM-DD。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 可选 | 默认 100。 maximum = 500 / minimum = 1 |
| `start_date` | string 可选 | 开始日期，YYYY-MM-DD。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 调用示例 · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

写入 · 需开启记录并确认预览

预览并修改组合的主币种，影响汇总展示。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- |
| `currency` | string 必填 | ISO 4217 币种代码，例如 USD 或 CNY。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

写入 · 需开启记录并确认预览

调整 FIRE 支出和收益率等假设，预览修改后的设置。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `annual_contribution` | number | null 可选 | 每年追加投入的主币种金额；null 时按过去十二个月外部净流入自动估算。 minimum = 0 |
| `annual_spending` | number 可选 | 以主币种计的一年支出。 exclusiveMinimum = 0 |
| `birth_year` | integer | null 可选 | 与 plan_to_age 同用；两者均为 null 时只按提取率规划。 |
| `expected_return` | number 可选 | 仅用于预测的年收益率，以小数填写。 exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean 可选 | 将未来十二个月的股息计入被动收入。 |
| `include_interest` | boolean 可选 | 将未来十二个月的定存利息计入被动收入。 |
| `plan_to_age` | integer | null 可选 | 规划的目标年龄，须晚于当前年龄。 |
| `withdrawal_rate` | number 可选 | 提取率按小数填写，例如 0.04 表示 4%。可用 0.03、0.035、0.04 或其他有效值。 exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## 延伸阅读

- [WorthTrail MCP 工具参考](https://worthtrail.app/zh/mcp/tools/)
- [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)
- [投资记账与 MCP 更新记录](https://worthtrail.app/zh/changelog/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-11
