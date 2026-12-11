[HTML](https://worthtrail.app/mcp/tools/transactions/)

# Investment transactions and cash

Permissions, inputs, results and example calls for Investment transactions and cash. Verified against v1.4.69. Read the [shared permission, response, error and retry rules](https://worthtrail.app/mcp/tools/#protocol).

## Tools on this page

- [`correct_holding`](https://worthtrail.app/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/mcp/tools/transactions/#update_transaction)

## `correct_holding`

Write · recording permission and confirmed preview

Previews a dated correction to the actual holding quantity or its broker-reported cost.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- |
| `asset_id` | string Required | A holding, from list_positions. |
| `average_cost` | number Optional | Average cost per unit in the asset's currency. minimum = 0 |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `diluted_cost` | number Optional | Diluted cost per unit in the asset's currency, instead of average_cost. minimum = 0 |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `quantity` | number Optional | The total the holding should have at date. Defaults to what it holds now (a cost-only correction). |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews removal of an eligible holding, cash or liability record and recalculation of its balance. This deletion cannot be undone.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Required | From list_transactions or list_liability_transactions. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Read · Agent Access enabled and app unlocked

Returns a paged portfolio-wide timeline filtered by date, holding, liability, category or kind.

Result fields (as applicable) · `records` · `next_offset`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `asset_id` | string Optional | Only records involving this asset, open or closed. |
| `category` | string Optional |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Optional | On or before this day. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Optional |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Optional | Only records involving this liability. |
| `limit` | integer Optional | Defaults to 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Rows to skip, for the next page. Defaults to 0. minimum = 0 |
| `start_date` | string Optional | On or after this day. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Example call · tools/call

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

Read · Agent Access enabled and app unlocked

Returns trades and corrections for one holding or entries for one cash account, including record IDs.

Result fields (as applicable) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | An open or closed holding or cash account, from list_positions or list_closed_positions. |
| `limit` | integer Optional | Defaults to 50. maximum = 500 / minimum = 1 |

### Example call · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Write · recording permission and confirmed preview

Preflights 1–100 rows in supplied order, returning per-row previews or validation_failed. One confirmation and one logged change cover the batch.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `items` | array[object] Required | Ordered list of transaction objects. Each object requires `type` (one of: cash_change, cash_interest, cash_fee, cash_transfer, buy, sell) plus the same fields as the corresponding single tool (without confirmation). maxItems = 100 / minItems = 1 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews a purchase or confirmed fund subscription on an existing holding. A price is required with fees or same-currency cash settlement.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `asset_id` | string Required | The holding, from list_positions. |
| `quantity` | number Required | Units traded. exclusiveMinimum = 0 |
| `cash_account_id` | string Optional | Optional cash account in the same currency that pays for a buy or receives a sale. |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `fee` | number Optional | Optional transaction fee (commission/tax) in the holding's currency. Adds to buy cost basis and cash outflow; subtracts from sell realized gain and cash proceeds. Requires price. minimum = 0 |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `price` | number Optional | Optional price per unit in the holding's currency. Without it the holding changes but its average cost does not, and a sale records no realized gain. Required with cash_account_id. minimum = 0 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews a cash deposit or withdrawal in the account currency. Use a signed amount.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Required | Signed amount in the account's currency. |
| `cash_account_id` | string Required | The cash account, from list_positions (kind cash). |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews a standalone investment expense deducted from cash. Supply a positive fee amount.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Required | Positive fee amount in the account's currency. exclusiveMinimum = 0 |
| `cash_account_id` | string Required | The cash account paying the fee, from list_positions (kind cash). |
| `asset_id` | string Optional | Optional holding this fee relates to (for example, an ADR custody fee). |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews positive interest credited to cash and included in investment income.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Required | Positive interest amount in the account's currency. exclusiveMinimum = 0 |
| `cash_account_id` | string Required | The cash account earning the interest, from list_positions (kind cash). |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews linked cash transfer or FX legs and commission. Supply destination proceeds for FX.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Required | Amount leaving the source account in the source currency. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Required | The account the money leaves. |
| `to_cash_account_id` | string Required | The account the money arrives in. |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `fee` | number Optional | Optional transfer or FX commission paid in the fee account's currency. Counts as an investment expense and undoes atomically with the transfer. minimum = 0 |
| `fee_account` | string Optional | Which account pays the fee. Defaults to destination for cross-currency exchanges and source for same-currency transfers. source · destination |
| `fee_cash_account_id` | string Optional | Optional third-party cash account paying the fee (e.g. USD commission on an HKD→CNY exchange). Overrides fee_account. |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `received_amount` | number Optional | Amount arriving in the destination account in its currency. Required for cross-currency exchanges; omit (or match amount) for same-currency transfers. exclusiveMinimum = 0 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews a split, reverse split or bonus issue on an eligible holding using the ex-date and ratio.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | A listed holding, from list_positions. |
| `denominator` | integer Required | Pre-action shares (e.g. 1 for a 3-for-1 split, 5 for a 1-for-5 reverse split, 10 for 10-for-2 bonus). Must differ from numerator. minimum = 1 |
| `ex_date` | string Required | The ex-date (YYYY-MM-DD) when the split or bonus issue takes effect. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Required | Post-action shares (e.g. 3 for a 3-for-1 split, 1 for a 1-for-5 reverse split, 12 for 10-for-2 bonus). minimum = 1 |
| `kind` | string Optional | Optional action type; defaults to split when numerator > denominator, reverse_split otherwise. split · reverse_split · bonus_issue |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews a sale or fund redemption within available units. A priced sale can calculate realized gain when cost is known.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | The holding, from list_positions. |
| `quantity` | number Required | Units traded. exclusiveMinimum = 0 |
| `cash_account_id` | string Optional | Optional cash account in the same currency that pays for a buy or receives a sale. |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `fee` | number Optional | Optional transaction fee (commission/tax) in the holding's currency. Adds to buy cost basis and cash outflow; subtracts from sell realized gain and cash proceeds. Requires price. minimum = 0 |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `price` | number Optional | Optional price per unit in the holding's currency. Without it the holding changes but its average cost does not, and a sale records no realized gain. Required with cash_account_id. minimum = 0 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews income received as additional holding units.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | A holding, from list_positions. |
| `quantity` | number Required | Units received. exclusiveMinimum = 0 |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews editing a supported cash entry or linked FX transfer. Valid fields depend on its kind.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Required | A cash entry id from list_transactions. |
| `amount` | number Optional | New amount in this entry's currency (signed for manualAdjustment, >= 0 for openingBalance, > 0 for transfers/FX). |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `fee` | number | null Optional | For transfers or FX exchanges only: new fee amount in the fee account's currency; null or 0 removes the attached fee. minimum = 0 |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `received_amount` | number Optional | For cross-currency FX exchanges only: new amount received in the destination currency. exclusiveMinimum = 0 |
| `sent_amount` | number Optional | For cross-currency FX exchanges only: new amount sent in the source currency. exclusiveMinimum = 0 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews editing a trade, holding correction or unit yield. Editable fields depend on record kind.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Required | A buy, sell or holding correction, from list_transactions. |
| `action` | string Optional | Defaults to the current one. Not for a holding correction. buy · sell |
| `average_cost` | number | null Optional | A holding correction's average cost per unit; null leaves it to be worked out at the market price. Only for a holding correction. minimum = 0 |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `fee` | number | null Optional | Transaction fee in the asset's currency; null or 0 clears it. Defaults to the current fee. Not for a holding correction. minimum = 0 |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `price` | number | null Optional | Price per unit in the asset's currency; null clears it. Defaults to the current price. Not for a holding correction. minimum = 0 |
| `quantity` | number Optional | A trade's units (above zero), or the holding a correction sets. Defaults to the current one. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

## Related guides

- [WorthTrail MCP tool reference](https://worthtrail.app/mcp/tools/)
- [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/)
- [Investment tracking and MCP release history](https://worthtrail.app/changelog/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
