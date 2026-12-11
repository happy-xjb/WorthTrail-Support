[HTML](https://worthtrail.app/mcp/tools/assets/)

# Holdings, accounts and tags

Permissions, inputs, results and example calls for Holdings, accounts and tags. Verified against v1.4.69. Read the [shared permission, response, error and retry rules](https://worthtrail.app/mcp/tools/#protocol).

## Tools on this page

- [`add_cash_account`](https://worthtrail.app/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

Write · recording permission and confirmed preview

Previews a cash account with a starting balance and currency. A commit returns asset_id.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- |
| `balance` | number Required | Balance in that currency. |
| `currency` | string Required | ISO currency code, such as CNY or USD. |
| `name` | string Required | Account name. maxLength = 100 / minLength = 1 |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `notes` | string Optional | Optional notes shown in WorthTrail. maxLength = 500 |
| `tags` | object Optional | Optional tags as {"tag group": "tag"}, by name or id from list_tags; null clears a group and groups left out keep their tag. A group or tag that does not exist yet is created first with save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews creating a manually valued asset. Returns asset_id on commit.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Required | ISO currency code. |
| `name` | string Required | Asset name. maxLength = 100 / minLength = 1 |
| `price` | number Required | Current value per unit. exclusiveMinimum = 0 |
| `quantity` | number Required | Units held; 1 for a single item. exclusiveMinimum = 0 |
| `average_cost` | number Optional | Optional cost per unit. minimum = 0 |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `notes` | string Optional | Optional notes shown in WorthTrail. maxLength = 500 |
| `symbol` | string Optional | Optional short code; defaults to the name. maxLength = 20 |
| `tags` | object Optional | Optional tags as {"tag group": "tag"}, by name or id from list_tags; null clears a group and groups left out keep their tag. A group or tag that does not exist yet is created first with save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews opening a quoted position from a search result, including existing symbol matches. Returns asset_id on commit.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number Required | Units held. exclusiveMinimum = 0 |
| `result_id` | string Required | From search_assets, such as yahooFinance-ETN. |
| `allow_duplicate` | boolean Optional | Defaults to false, which refuses a listing already held. true adds a separate position of the same listing, such as one in another account. |
| `average_cost` | number Optional | Optional average cost per unit in the asset's currency. Without it, no cost or gain is tracked. Required with cash_account_id, where it is the purchase price. minimum = 0 |
| `cash_account_id` | string Optional | Optional cash account in the same currency that paid for it. |
| `date` | string Optional | When you started holding the asset: ISO 8601, or YYYY-MM-DD for noon local time. Defaults to now. |
| `fee` | number Optional | Optional opening transaction fee in the asset's currency. Adds to initial cost basis and cash outflow. Requires average_cost. minimum = 0 |
| `name` | string Optional | Optional name to show instead of the market name. maxLength = 100 |
| `notes` | string Optional | Optional notes shown in WorthTrail. maxLength = 500 |
| `tags` | object Optional | Optional tags as {"tag group": "tag"}, by name or id from list_tags; null clears a group and groups left out keep their tag. A group or tag that does not exist yet is created first with save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Preflights up to 50 quoted opening positions. A successful commit returns asset_ids. A rejected preview returns status rejected with item details and no code.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] Required |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Required | Units held. exclusiveMinimum = 0 |
| `items[].result_id` | string Required | From search_assets, such as yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Optional | Defaults to false, which refuses a listing already held. true adds a separate position of the same listing, such as one in another account. |
| `items[].average_cost` | number Optional | Optional average cost per unit in the asset's currency. Without it, no cost or gain is tracked. Required with cash_account_id, where it is the purchase price. minimum = 0 |
| `items[].cash_account_id` | string Optional | Optional cash account in the same currency that paid for it. |
| `items[].date` | string Optional | When you started holding the asset: ISO 8601, or YYYY-MM-DD for noon local time. Defaults to now. |
| `items[].fee` | number Optional | Optional opening transaction fee in the asset's currency. Adds to initial cost basis and cash outflow. Requires average_cost. minimum = 0 |
| `items[].name` | string Optional | Optional name to show instead of the market name. maxLength = 100 |
| `items[].notes` | string Optional | Optional notes shown in WorthTrail. maxLength = 500 |
| `items[].tags` | object Optional | Optional tags as {"tag group": "tag"}, by name or id from list_tags; null clears a group and groups left out keep their tag. A group or tag that does not exist yet is created first with save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews closing the whole position, optionally settling cash. Its closing date must accommodate prior trades.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | An open position (not cash or a term deposit), from list_positions. |
| `cash_account_id` | string Optional | Optional cash account in the same currency that receives the proceeds. |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `fee` | number Optional | Optional closing transaction fee in the position's currency. minimum = 0 |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `price` | number Optional | Price per unit; defaults to the current price. minimum = 0 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews permanent deletion of a holding, cash account or deposit and its history.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | From list_positions. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Write · recording permission and confirmed preview

Previews deleting one manual price identified by its asset and record ID.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `asset_id` | string Required | The manually valued asset. |
| `record_id` | string Required | From list_asset_prices. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews deleting a group and removing its tags from holdings and liabilities. This cannot be undone.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string Required | From list_tags. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Read · Agent Access enabled and app unlocked

Returns price history and record IDs for a manually valued asset.

Result fields (as applicable) · `asset` · `currency` · `current_price` · `prices`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `asset_id` | string Required | A manually valued asset, from list_positions. |

### Example call · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Read · Agent Access enabled and app unlocked

Returns closed positions and settled deposits with closing dates and available realized results.

Result fields (as applicable) · `positions` · `next_offset`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- |
| `end_date` | string Optional | Closed on or before this day. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optional | Defaults to 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Optional | Rows to skip, for the next page. Defaults to 0. minimum = 0 |
| `start_date` | string Optional | Closed on or after this day. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Example call · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Read · Agent Access enabled and app unlocked

Returns a paged history of deleted assets and liabilities and associated records.

Result fields (as applicable) · `records` · `next_offset`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- |
| `limit` | integer Optional | Defaults to 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Optional | Rows to skip, for the next page. Defaults to 0. minimum = 0 |

### Example call · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Read · Agent Access enabled and app unlocked

Returns tag groups, tag names and IDs for account or other grouping.

Result fields (as applicable) · `groups`

No arguments.

### Example call · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Write · recording permission and confirmed preview

Previews a manual unit price on a date. The latest valuation can set the current price.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `asset_id` | string Required | A manually valued asset, from list_positions. |
| `price` | number Required | Value per unit in the asset's currency. exclusiveMinimum = 0 |
| `date` | string Optional | The day, YYYY-MM-DD. Defaults to today; cannot be in the future or before the asset was added. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews creating or changing a tag group and its ordered tags.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string Required | Group name, such as Account or Risk. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Required | The group's tags, in order. maxItems = 50 / minItems = 1 |
| `group_id` | string Optional | Optional group to edit, from list_tags. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Read · Agent Access enabled and app unlocked

Returns matched market instruments and result IDs. Source and currency narrow the search.

Result fields (as applicable) · `results`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- |
| `query` | string Required | A symbol or name, such as AAPL, D or 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Optional | Optional currency filter on search results. |
| `source` | string Optional | Optional data source filter to search only that source. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews changing a holding’s name, tags, note or date added.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | From list_positions. |
| `added_date` | string Optional | When you started holding the asset (a cash account's balance start), ISO 8601 or YYYY-MM-DD (noon local time). It can move earlier, or later only up to its first trade or cash entry. Moving it does not move the trade that opened the position; change that with update_transaction. |
| `name` | string Optional | New name. For a market asset an empty string goes back to the market name. maxLength = 100 |
| `notes` | string Optional | Optional notes shown in WorthTrail. maxLength = 500 |
| `tags` | object Optional | Optional tags as {"tag group": "tag"}, by name or id from list_tags; null clears a group and groups left out keep their tag. A group or tag that does not exist yet is created first with save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews editing a closed position and recalculating realized gain and linked cash.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | A closed position, from list_closed_positions. |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `fee` | number | null Optional | Updated closing transaction fee in the position's currency; pass null to clear. Only applies when a closing trade exists. minimum = 0 |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `price` | number Optional | Updated closing price per unit in the position's currency. minimum = 0 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Related guides

- [WorthTrail MCP tool reference](https://worthtrail.app/mcp/tools/)
- [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/)
- [Investment tracking and MCP release history](https://worthtrail.app/changelog/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
