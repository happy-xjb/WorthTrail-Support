[HTML](https://worthtrail.app/zh/mcp/tools/options/)

# 期权合约与交割

本页列出「期权合约与交割」工具的权限、入参、结果和调用示例。 核对版本 v1.4.69。先读[通用权限、结果、错误和重试规则](https://worthtrail.app/zh/mcp/tools/#protocol)。

## 本页工具

- [`add_option_position`](https://worthtrail.app/zh/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/zh/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/zh/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/zh/mcp/tools/options/#search_option_chain)

## `add_option_position`

写入 · 需开启记录并确认预览

预览建立多头或空头合约。可传查询结果或手动输入完整合约条款。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- |
| `premium` | number 必填 | 成交时的每股权利金，使用合约币种。 minimum = 0 |
| `quantity` | integer 必填 | 非零整数合约数。正数为买入开仓，负数为卖出开仓。 |
| `cash_account_id` | string 可选 | 同币种结算账户。买入期权支出为合约数 × 权利金 × 乘数 + 费用，卖出开仓实收按数量绝对值计算并扣费。 |
| `currency` | string 可选 | 手动录入的合约币种，默认 USD。 |
| `current_price` | number 可选 | 手动或历史合约当前每股权利金估值，默认使用 premium。 minimum = 0 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `expiration` | string 可选 | 到期日 YYYY-MM-DD。手动录入合约时必填；历史补录可用已过去的到期日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number 可选 | 合约币种的开仓佣金或费用。 minimum = 0 |
| `multiplier` | number 可选 | 手动录入时每份合约对应的股数，默认 100。 exclusiveMinimum = 0 |
| `name` | string 可选 | 自定义显示名称。 maxLength = 100 |
| `notes` | string 可选 | 在 WorthTrail 显示的备注。 maxLength = 500 |
| `result_id` | string 可选 | 在市合约取自 search_option_chain。手动录入合约条款时省略。 |
| `side` | string 可选 | 期权类型 call 或 put。未使用 result_id 时必填。 call · put |
| `strike` | number 可选 | 每股行权价。未使用 result_id 时必填。 exclusiveMinimum = 0 |
| `tags` | object 可选 | 标签用「标签组名称或 ID → 标签名称或 ID」对象传入。用 list_tags 查询，用 save_tag_group 建立缺少的组或标签。null 清除此组，省略的组保留原标签。 additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string 可选 | 标的证券代码，例如 AMD。未使用 result_id 时必填。 maxLength = 30 / minLength = 1 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览指派或行权、标的交割及可选现金结算。根据合约方向选对标的持仓。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 来自 list_positions 的未平仓期权持仓。 |
| `adjust_stock_cost_by_premium` | boolean 可选 | 取得股票时将净权利金计入股票成本，对应期权已实现盈亏记为 0。默认 true。 |
| `cash_account_id` | string 可选 | 用于支付接收股票的款项或接收卖股款的同币种现金账户。 |
| `create_manual_underlying` | boolean 可选 | 取得股票时，若未指定已有持仓或行情结果，true 允许建立手动估值股票持仓。默认 false。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `kind` | string 可选 | 空头默认 assignment，多头默认 exercise。 assignment · exercise |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `stock_fee` | number 可选 | 股票交割产生的佣金。 minimum = 0 |
| `underlying_asset_id` | string 可选 | 标的股票的已有持仓。交付股票时必填；取得股票时可指定已有持仓、行情结果，或允许建立手动持仓。 |
| `underlying_result_id` | string 可选 | 来自 search_assets。取得股票并新建行情持仓时使用，保留具体交易所与行情源。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

写入 · 需开启记录并确认预览

预览无价值到期平仓与可选费用。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string 必填 | 来自 list_positions 的未平仓期权持仓。 |
| `date` | string 可选 | 发生时间。ISO 8601 未带偏移时按设备本地时间，YYYY-MM-DD 表示当地当天中午。默认当前时间，不可填未来日期。 |
| `fee` | number 可选 | 合约币种的到期结算费用。 minimum = 0 |
| `note` | string 可选 | 账本中显示的备注。 maxLength = 500 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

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

读取 · 需开启 Agent 访问并解锁

按标的筛选到期日、认购或认沽及行权价，返回可用合约与 result_id。

返回字段（按记录类型） · `underlying` · `expirations` · `contracts`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `underlying` | string 必填 | 标的证券代码，例如 AMD、KO 或 AAPL。 maxLength = 30 / minLength = 1 |
| `expiration` | string 可选 | 可选到期日 YYYY-MM-DD；省略时列出可用到期日及最近的期权链。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number 可选 | 行权价上限。 minimum = 0 |
| `min_strike` | number 可选 | 行权价下限。 minimum = 0 |
| `side` | string 可选 | 可按 call 或 put 筛选。 call · put |
| `source` | string 可选 | 期权行情源，默认 yahooFinance。 yahooFinance · webull |

### 调用示例 · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## 延伸阅读

- [WorthTrail MCP 工具参考](https://worthtrail.app/zh/mcp/tools/)
- [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)
- [投资记账与 MCP 更新记录](https://worthtrail.app/zh/changelog/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-11
