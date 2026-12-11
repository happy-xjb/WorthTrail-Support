[HTML](https://worthtrail.app/mcp/tools/portfolio/)

# Portfolio, performance and snapshots

Permissions, inputs, results and example calls for Portfolio, performance and snapshots. Verified against v1.4.69. Read the [shared permission, response, error and retry rules](https://worthtrail.app/mcp/tools/#protocol).

## Tools on this page

- [`create_snapshot`](https://worthtrail.app/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

Write · recording permission and confirmed preview

Previews saving today’s manual snapshot, replacing an earlier manual record for today.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Write · recording permission and confirmed preview

Previews deletion by snapshot IDs. It cannot be undone. Automatic history can refill.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- |
| `snapshot_ids` | array[string] Required | Ids from list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Read · Agent Access enabled and app unlocked

Returns member assets and liabilities, net value and weights for each tag in a group, including untagged items.

Result fields (as applicable) · `tag_group` · `total_assets` · `groups`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `tag_group_id` | string Required | From list_tags. |
| `currency` | string Optional | ISO currency code to report amounts in. Defaults to the user's base currency. |

### Example call · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Read · Agent Access enabled and app unlocked

Returns dated quantities, prices, cost, value and pending dividends for an open, closed or deleted asset.

Result fields (as applicable) · `asset_id` · `days` · `next_offset`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `asset_id` | string Required | From list_positions, list_closed_positions or a snapshot. |
| `currency` | string Optional | ISO currency code to report amounts in. Defaults to the user's base currency. |
| `end_date` | string Optional | Last day, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optional | Defaults to 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Rows to skip, for the next page. Defaults to 0. minimum = 0 |
| `start_date` | string Optional | First day, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Example call · tools/call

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

Read · Agent Access enabled and app unlocked

Returns costed positions, their cost, value and realized and unrealized results, plus closed-position gains.

Result fields (as applicable) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Optional | ISO currency code to report amounts in. Defaults to the user's base currency. |

### Example call · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Read · Agent Access enabled and app unlocked

Returns calendar periods with earnings, return and ending value, optionally including contributions.

Result fields (as applicable) · `period` · `scope` · `periods` · `next_offset`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- |
| `asset_id` | string Optional | With scope asset. |
| `currency` | string Optional | ISO currency code to report amounts in. Defaults to the user's base currency. |
| `end_date` | string Optional | Only periods starting on or before this day. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Optional | Also list what each asset and liability contributed. Up to 400 periods per call. |
| `limit` | integer Optional | Defaults to 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Rows to skip, for the next page. Defaults to 0. minimum = 0 |
| `period` | string Optional | Defaults to day. day · week · month · year |
| `scope` | string Optional | Defaults to net_worth. asset needs asset_id (an open or closed position); tag needs tag_group_id and, for one tag rather than the whole group, tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Optional | Only periods starting on or after this day. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optional | With scope tag, from list_tags. |
| `tag_id` | string Optional | With scope tag: one tag of the group. Omit for the whole group. |

### Example call · tools/call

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

Read · Agent Access enabled and app unlocked

Returns quote status, enabled sources, historical gaps and backfill progress.

Result fields (as applicable) · `quotes` · `incomplete_history_days` · `price_history_gaps`

No arguments.

### Example call · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Read · Agent Access enabled and app unlocked

Returns current and maximum drawdown and decline episodes with peak, trough and recovery dates.

Result fields (as applicable) · `current_drawdown` · `maximum_drawdown` · `declines`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string Required | 1W, 1M, 3M, 6M and 1Y end now; MTD and YTD start at the month or year; ALL covers the whole history; CUSTOM needs start_date and end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Optional | With scope asset. |
| `currency` | string Optional | ISO currency code to report amounts in. Defaults to the user's base currency. |
| `end_date` | string Optional | Last day of a CUSTOM range. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Optional | Also return the drawdown of every day. Defaults to false. |
| `scope` | string Optional | Defaults to net_worth. asset needs asset_id (an open or closed position); tag needs tag_group_id and, for one tag rather than the whole group, tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Optional | First day of a CUSTOM range. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optional | With scope tag, from list_tags. |
| `tag_id` | string Optional | With scope tag: one tag of the group. Omit for the whole group. |

### Example call · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Read · Agent Access enabled and app unlocked

Returns rates per USD and in the base currency with source information. A date selects stored rates.

Result fields (as applicable) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string Optional | A past day; its daily record's rates. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Example call · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Read · Agent Access enabled and app unlocked

Returns FIRE assumptions, scope, target, passive income and progress estimates.

Result fields (as applicable) · `settings` · `counted_scope` · `counted` · `passive_income`

No arguments.

### Example call · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Read · Agent Access enabled and app unlocked

Returns net worth, assets, liabilities, counts and gains on positions with a recorded cost.

Result fields (as applicable) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- |
| `currency` | string Optional | ISO currency code to report amounts in. Defaults to the user's base currency. |

### Example call · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Read · Agent Access enabled and app unlocked

Returns start and end values, change and investment return. Insufficient history can yield nulls. CUSTOM requires both dates.

Result fields (as applicable) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- |
| `range` | string Required | 1W, 1M, 3M, 6M and 1Y end now; MTD and YTD start at the month or year; ALL covers the whole history; CUSTOM needs start_date and end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Optional | With scope asset. |
| `currency` | string Optional | ISO currency code to report amounts in. Defaults to the user's base currency. |
| `curve` | string Optional | value (default) plots what the scope was worth; earnings plots the profit and loss from the first day, as the 盈亏 chart does. value · earnings |
| `end_date` | string Optional | Last day of a CUSTOM range. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Optional | Also return every chart point. Defaults to false. |
| `scope` | string Optional | Defaults to net_worth. asset needs asset_id (an open or closed position); tag needs tag_group_id and, for one tag rather than the whole group, tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Optional | First day of a CUSTOM range. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optional | With scope tag, from list_tags. |
| `tag_id` | string Optional | With scope tag: one tag of the group. Omit for the whole group. |

### Example call · tools/call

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

Read · Agent Access enabled and app unlocked

Returns one snapshot’s holdings, debt, rates, price provenance and completeness.

Result fields (as applicable) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Optional | ISO currency code to report amounts in. Defaults to the user's base currency. |
| `date` | string Optional | A day; its daily record is used. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Optional | A record from list_snapshot_records. |

### Example call · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Read · Agent Access enabled and app unlocked

Returns dated net worth, asset and liability values and the source day count. max_points controls sampling.

Result fields (as applicable) · `currency` · `day_count` · `points`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Optional | ISO currency code to report amounts in. Defaults to the user's base currency. |
| `end_date` | string Optional | Last day, inclusive. Defaults to today. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Optional | Defaults to 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Optional | First day, inclusive. Defaults to the earliest record. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Example call · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Read · Agent Access enabled and app unlocked

Returns the total liability balance in the reporting currency and individual liability records.

Result fields (as applicable) · `currency` · `total` · `liabilities`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Optional | ISO currency code to report amounts in. Defaults to the user's base currency. |

### Example call · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Read · Agent Access enabled and app unlocked

Returns open positions and cash with IDs, native currency, units, values, costs, weights and tags. Currency controls reporting values.

Result fields (as applicable) · `currency` · `as_of` · `positions`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- |
| `category` | string Optional | Only positions of this category. `custom` covers cash, deposits and manually valued assets. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Optional | ISO currency code to report amounts in. Defaults to the user's base currency. |

### Example call · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Read · Agent Access enabled and app unlocked

Returns dated record identifiers and sources for snapshot detail or deletion.

Result fields (as applicable) · `currency` · `records`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `end_date` | string Optional | Last day, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optional | Defaults to 100. maximum = 500 / minimum = 1 |
| `start_date` | string Optional | First day, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Example call · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Write · recording permission and confirmed preview

Previews switching the portfolio’s reporting currency.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Required | ISO 4217 currency code, such as USD or CNY. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Write · recording permission and confirmed preview

Previews a change to FIRE assumptions. Use annual spending in base currency and rates as fractions.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `annual_contribution` | number | null Optional | Added each year, in the base currency; null is automatic (what came in from outside over the past twelve months). minimum = 0 |
| `annual_spending` | number Optional | What a year costs, in the base currency. exclusiveMinimum = 0 |
| `birth_year` | integer | null Optional | With plan_to_age, plan to that age; both null to plan by the withdrawal rate alone. |
| `expected_return` | number Optional | Yearly return as a fraction, for the projection only. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Optional | Count the next twelve months' dividends as passive income. |
| `include_interest` | boolean Optional | Count the next twelve months' term-deposit interest as passive income. |
| `plan_to_age` | integer | null Optional | The age to plan to; must be ahead. |
| `withdrawal_rate` | number Optional | A fraction; 0.04 is the 4 % rule. The page offers 0.03, 0.035 and 0.04, and any other rate. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Related guides

- [WorthTrail MCP tool reference](https://worthtrail.app/mcp/tools/)
- [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/)
- [Investment tracking and MCP release history](https://worthtrail.app/changelog/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
