[HTML](https://worthtrail.app/mcp/tools/options/)

# Option contracts and settlement

Permissions, inputs, results and example calls for Option contracts and settlement. Verified against v1.4.69. Read the [shared permission, response, error and retry rules](https://worthtrail.app/mcp/tools/#protocol).

## Tools on this page

- [`add_option_position`](https://worthtrail.app/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/mcp/tools/options/#search_option_chain)

## `add_option_position`

Write · recording permission and confirmed preview

Previews a long or short position from a search result or supplied contract terms. Returns asset_id.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- |
| `premium` | number Required | Execution premium per share in the contract currency. minimum = 0 |
| `quantity` | integer Required | Non-zero whole number of contracts. Positive = long (buy to open), negative = short (sell to open). |
| `cash_account_id` | string Optional | Optional same-currency cash account. Long pays (qty × premium × multiplier + fee); short receives (|qty| × premium × multiplier − fee). |
| `currency` | string Optional | Contract currency ISO code when entering manually. Defaults to USD. |
| `current_price` | number Optional | Optional current mark premium per share for manual/historical contracts. Defaults to premium. minimum = 0 |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `expiration` | string Optional | Expiration date YYYY-MM-DD (required when result_id is omitted). Past dates are allowed for historical backfill. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Optional | Optional opening commission/fee in the contract currency. minimum = 0 |
| `multiplier` | number Optional | Contract multiplier (shares per contract) when entering manually. Defaults to 100. exclusiveMinimum = 0 |
| `name` | string Optional | Optional display name override. maxLength = 100 |
| `notes` | string Optional | Optional notes shown in WorthTrail. maxLength = 500 |
| `result_id` | string Optional | From search_option_chain for live market-tracked contracts. Omit when entering contract fields manually. |
| `side` | string Optional | Option type: call or put (required when result_id is omitted). call · put |
| `strike` | number Optional | Strike price per share (required when result_id is omitted). exclusiveMinimum = 0 |
| `tags` | object Optional | Optional tags as {"tag group": "tag"}, by name or id from list_tags; null clears a group and groups left out keep their tag. A group or tag that does not exist yet is created first with save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Optional | Underlying symbol (required when result_id is omitted), e.g. AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews assignment or exercise, underlying delivery and optional cash settlement. Match the underlying and contract direction.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | The open option position, from list_positions. |
| `adjust_stock_cost_by_premium` | boolean Optional | When buying shares, roll the option's net premium into the stock's cost basis (IBKR convention) and set option realized P&L to 0. Defaults to true. |
| `cash_account_id` | string Optional | Optional same-currency cash account that pays for acquired shares or receives sale proceeds. |
| `create_manual_underlying` | boolean Optional | Set to true to create a manually valued stock holding (no market data source) when buying shares without underlying_asset_id or underlying_result_id. Defaults to false. |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `kind` | string Optional | Defaults to assignment for short options and exercise for long options. assignment · exercise |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `stock_fee` | number Optional | Optional commission on the stock delivery leg. minimum = 0 |
| `underlying_asset_id` | string Optional | Existing open holding of the underlying stock to add shares to or sell shares from. Required when selling shares; when buying shares, pass one of underlying_asset_id, underlying_result_id, or create_manual_underlying: true. |
| `underlying_result_id` | string Optional | From search_assets, used when buying shares creates a new market-tracked stock position (exact exchange and data source). |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews closing an expired option worthless, optionally with a fee.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | The open option position, from list_positions. |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `fee` | number Optional | Optional expiration/settlement fee in the contract currency. minimum = 0 |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Read · Agent Access enabled and app unlocked

Returns option expirations and matching contracts for an underlying, with search result IDs.

Result fields (as applicable) · `underlying` · `expirations` · `contracts`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `underlying` | string Required | Underlying ticker symbol, such as AMD, KO, META or AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Optional | Optional expiration date (YYYY-MM-DD). Omit to list available expirations and the nearest chain. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Optional | Optional maximum strike price filter. minimum = 0 |
| `min_strike` | number Optional | Optional minimum strike price filter. minimum = 0 |
| `side` | string Optional | Optional filter for call or put contracts. call · put |
| `source` | string Optional | Option data source. Defaults to yahooFinance. yahooFinance · webull |

### Example call · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## Related guides

- [WorthTrail MCP tool reference](https://worthtrail.app/mcp/tools/)
- [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/)
- [Investment tracking and MCP release history](https://worthtrail.app/changelog/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
