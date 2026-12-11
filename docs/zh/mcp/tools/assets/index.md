[HTML](https://worthtrail.app/zh/mcp/tools/assets/)

# 持仓、现金账户与标签

本页列出「持仓、现金账户与标签」工具的权限、入参、结果和调用示例。 核对版本 v1.4.69。先读[通用权限、结果、错误和重试规则](https://worthtrail.app/zh/mcp/tools/#protocol)。

## 本页工具

- [`add_cash_account`](https://worthtrail.app/zh/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/zh/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/zh/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/zh/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/zh/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/zh/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/zh/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/zh/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/zh/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/zh/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/zh/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/zh/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/zh/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/zh/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/zh/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/zh/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/zh/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

写入 · 需开启记录并确认预览

预览按币种和期初余额建立现金账户，成功返回 asset_id。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- |
| `balance` | number 必填 | 该币种的余额。 |
| `currency` | string 必填 | ISO 币种代码，例如 CNY 或 USD。 |
| `name` | string 必填 | 账户名称。 maxLength = 100 / minLength = 1 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `notes` | string 可选 | 在 WorthTrail 显示的备注。 maxLength = 500 |
| `tags` | object 可选 | 标签用「标签组名称或 ID → 标签名称或 ID」对象传入。用 list_tags 查询，用 save_tag_group 建立缺少的组或标签。null 清除此组，省略的组保留原标签。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览建立手动估值资产，成功返回 asset_id。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string 必填 | ISO 币种代码。 |
| `name` | string 必填 | 资产名称。 maxLength = 100 / minLength = 1 |
| `price` | number 必填 | 当前单位估值。 exclusiveMinimum = 0 |
| `quantity` | number 必填 | 持有数量。单项资产可填 1。 exclusiveMinimum = 0 |
| `average_cost` | number 可选 | 可选的单位成本。 minimum = 0 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `notes` | string 可选 | 在 WorthTrail 显示的备注。 maxLength = 500 |
| `symbol` | string 可选 | 简码，默认使用名称。 maxLength = 20 |
| `tags` | object 可选 | 标签用「标签组名称或 ID → 标签名称或 ID」对象传入。用 list_tags 查询，用 save_tag_group 建立缺少的组或标签。null 清除此组，省略的组保留原标签。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

使用 search_assets 的结果建仓，可预览同代码已有持仓和含费成本；提交成功返回 asset_id。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number 必填 | 持仓份额或数量。 exclusiveMinimum = 0 |
| `result_id` | string 必填 | search_assets 返回的结果 ID，例如 yahooFinance-ETN。 |
| `allow_duplicate` | boolean 可选 | 默认 false，拒绝新增相同标的。true 允许新建独立持仓，例如同一标的分属两家券商。 |
| `average_cost` | number 可选 | 资产原币的单位成本。没有成本时不统计该持仓的成本盈亏。关联现金账户时必填，作为成交价。 minimum = 0 |
| `cash_account_id` | string 可选 | 支付建仓款的同币种现金账户。 |
| `date` | string 可选 | 开始持有的时间。可用 ISO 8601 或 YYYY-MM-DD（当地中午），默认当前时间。 |
| `fee` | number 可选 | 资产原币的建仓手续费，计入初始成本与现金支出。需要 average_cost。 minimum = 0 |
| `name` | string 可选 | 自定义显示名称，省略时显示行情源名称。 maxLength = 100 |
| `notes` | string 可选 | 在 WorthTrail 显示的备注。 maxLength = 500 |
| `tags` | object 可选 | 标签用「标签组名称或 ID → 标签名称或 ID」对象传入。用 list_tags 查询，用 save_tag_group 建立缺少的组或标签。null 清除此组，省略的组保留原标签。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

一次预检并添加最多 50 笔行情持仓，成功返回 asset_ids。交易流水另用交易批量工具。明细未通过时返回 rejected 和逐行结果，不发确认码。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] 必填 |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number 必填 | 持仓份额或数量。 exclusiveMinimum = 0 |
| `items[].result_id` | string 必填 | search_assets 返回的结果 ID，例如 yahooFinance-ETN。 |
| `items[].allow_duplicate` | boolean 可选 | 默认 false，拒绝新增相同标的。true 允许新建独立持仓，例如同一标的分属两家券商。 |
| `items[].average_cost` | number 可选 | 资产原币的单位成本。没有成本时不统计该持仓的成本盈亏。关联现金账户时必填，作为成交价。 minimum = 0 |
| `items[].cash_account_id` | string 可选 | 支付建仓款的同币种现金账户。 |
| `items[].date` | string 可选 | 开始持有的时间。可用 ISO 8601 或 YYYY-MM-DD（当地中午），默认当前时间。 |
| `items[].fee` | number 可选 | 资产原币的建仓手续费，计入初始成本与现金支出。需要 average_cost。 minimum = 0 |
| `items[].name` | string 可选 | 自定义显示名称，省略时显示行情源名称。 maxLength = 100 |
| `items[].notes` | string 可选 | 在 WorthTrail 显示的备注。 maxLength = 500 |
| `items[].tags` | object 可选 | 标签用「标签组名称或 ID → 标签名称或 ID」对象传入。用 list_tags 查询，用 save_tag_group 建立缺少的组或标签。null 清除此组，省略的组保留原标签。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览平掉整笔持仓及可选现金结算，成交日期不可早于最近一次交易。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 来自 list_positions 的未平仓持仓，不包括现金和定存。 |
| `cash_account_id` | string 可选 | 收取款项的同币种现金账户。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `fee` | number 可选 | 持仓原币的平仓费用。 minimum = 0 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `price` | number 可选 | 单位成交价，默认当前价格。 minimum = 0 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览删除持仓、现金或定存及其历史记录。不可撤销。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 从 list_positions 获取。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

写入 · 需开启记录并确认预览

预览删除指定资产的一笔手动估值。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 手动估值资产的 ID。 |
| `record_id` | string 必填 | 从 list_asset_prices 获取。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览删除标签组及其在资产和负债上的标签关联，不可撤销。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string 必填 | 从 list_tags 获取。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

读取 · 需开启 Agent 访问并解锁

返回手动估值记录的价格、日期和 ID。

返回字段（按记录类型） · `asset` · `currency` · `current_price` · `prices`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 来自 list_positions 的手动估值持仓。 |

### 调用示例 · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

读取 · 需开启 Agent 访问并解锁

分页返回已平仓持仓与已结清定存，含结算日期和可用的已实现盈亏。

返回字段（按记录类型） · `positions` · `next_offset`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- |
| `end_date` | string 可选 | 仅返回此日或之前平仓的记录。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 可选 | 默认 200。 maximum = 2000 / minimum = 1 |
| `offset` | integer 可选 | 翻页时要跳过的行数，默认 0。 minimum = 0 |
| `start_date` | string 可选 | 仅返回此日或之后平仓的记录。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 调用示例 · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

读取 · 需开启 Agent 访问并解锁

分页返回已删除资产与负债及关联记录。

返回字段（按记录类型） · `records` · `next_offset`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- |
| `limit` | integer 可选 | 默认 200。 maximum = 2000 / minimum = 1 |
| `offset` | integer 可选 | 翻页时要跳过的行数，默认 0。 minimum = 0 |

### 调用示例 · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

读取 · 需开启 Agent 访问并解锁

返回标签组与标签的名称和 ID，用于按券商或账户分组。

返回字段（按记录类型） · `groups`

无输入参数。

### 调用示例 · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

写入 · 需开启记录并确认预览

预览指定日期的手动估值。最新日期的估值可成为当前价格。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 来自 list_positions 的手动估值持仓。 |
| `price` | number 必填 | 资产原币的单位估值。 exclusiveMinimum = 0 |
| `date` | string 可选 | YYYY-MM-DD，默认今天，不得早于建仓日或晚于今天。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览创建或修改标签组及其有序标签列表。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string 必填 | 标签组名称，例如账户、风险等级。 maxLength = 50 / minLength = 1 |
| `tags` | array[string] 必填 | 按显示顺序填写的组内标签。 maxItems = 50 / minItems = 1 |
| `group_id` | string 可选 | 要编辑的标签组，从 list_tags 获取。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

读取 · 需开启 Agent 访问并解锁

返回行情源中的候选标的及 result_id，按代码精确匹配排序，可筛选来源、币种。

返回字段（按记录类型） · `results`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- |
| `query` | string 必填 | 证券代码或名称，例如 AAPL 或贵州茅台。 maxLength = 100 / minLength = 1 |
| `currency` | string 可选 | 可选，筛选搜索结果的币种。 |
| `source` | string 可选 | 限定查询的行情源。 yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览调整持仓名称、标签、备注或开始日期。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 从 list_positions 获取。 |
| `added_date` | string 可选 | 开始持有资产或记录现金余额的时间。ISO 8601 或 YYYY-MM-DD（当地中午）。可提前，往后调整不能越过首笔相关交易。改变开始时间不会移动开仓成交，后者需用 update_transaction 修改。 |
| `name` | string 可选 | 新名称。行情资产传空字符串可恢复行情源名称。 maxLength = 100 |
| `notes` | string 可选 | 在 WorthTrail 显示的备注。 maxLength = 500 |
| `tags` | object 可选 | 标签用「标签组名称或 ID → 标签名称或 ID」对象传入。用 list_tags 查询，用 save_tag_group 建立缺少的组或标签。null 清除此组，省略的组保留原标签。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

编辑已平仓持仓的价格、手续费、日期或备注，预览已实现盈亏和关联现金的变化。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 来自 list_closed_positions 的已平仓持仓。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `fee` | number | null 可选 | 持仓原币的新平仓费用，传 null 清除。仅在存在平仓成交时适用。 minimum = 0 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `price` | number 可选 | 持仓原币的新平仓单价。 minimum = 0 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## 延伸阅读

- [WorthTrail MCP 工具参考](https://worthtrail.app/zh/mcp/tools/)
- [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)
- [投资记账与 MCP 更新记录](https://worthtrail.app/zh/changelog/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-11
