[HTML](https://worthtrail.app/mcp/tools/income/)

# Dividends and statement reconciliation

Permissions, inputs, results and example calls for Dividends and statement reconciliation. Verified against v1.4.69. Read the [shared permission, response, error and retry rules](https://worthtrail.app/mcp/tools/#protocol).

## Tools on this page

- [`get_dividend_forecast`](https://worthtrail.app/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Read · Agent Access enabled and app unlocked

Returns announced and estimated dividends over the next twelve months by month, payment and holding.

Result fields (as applicable) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

No arguments.

### Example call · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Read · Agent Access enabled and app unlocked

Returns holding-level and tag-default dividend booking settings.

Result fields (as applicable) · `basis_tag_group` · `defaults` · `holdings`

No arguments.

### Example call · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Read · Agent Access enabled and app unlocked

Returns quantities and cash at statement cutoff and differences against supplied expectations.

Result fields (as applicable) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- |
| `date` | string Required | Statement closing day, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Optional | Limit cash to this account; without a tag, include securities settled through it. |
| `expected_cash` | object Optional | Account ID to expected ending balance. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Optional | Asset ID to expected ending units. Omitted positions are left uncompared. additionalProperties = {"type": "number"} |
| `limit` | integer Optional | Defaults to 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Optional | Rows to skip, for the next page. Defaults to 0. minimum = 0 |
| `start_date` | string Optional | First day of supporting ledger entries, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Optional | Tag from list_tags. |
| `time_zone` | string Optional | IANA time zone, such as America/New_York. Defaults to the portfolio reporting time zone. |

### Example call · tools/call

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

Read · Agent Access enabled and app unlocked

Returns provider dividend events and per-unit amounts for holdings.

Result fields (as applicable) · `holdings`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Optional | Only this asset's events. |

### Example call · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Read · Agent Access enabled and app unlocked

Returns paged dividend records by ex-date, including amounts and booking state.

Result fields (as applicable) · `records` · `next_offset`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- |
| `asset_id` | string Optional | Only this asset's dividends. |
| `end_date` | string Optional | Ex-dividend on or before this day. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optional | Defaults to 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Rows to skip, for the next page. Defaults to 0. minimum = 0 |
| `start_date` | string Optional | Ex-dividend on or after this day. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Optional |  pending · paid · ignored |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews statement corrections together. A stable batch_id permits a matching retry. Reusing it with different arguments fails.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `batch_id` | string Required | Unique, stable statement or correction ID. |
| `cash_entries` | array[object] Optional | — |
| `cash_entries[].amount` | number Required | — |
| `cash_entries[].date` | string Required | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `cash_entries[].cash_account_id` | string Optional | Cash account for a new adjustment. |
| `cash_entries[].cash_entry_id` | string Optional | Existing manual cash adjustment to edit. |
| `cash_entries[].note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Optional | Unique, stable ID for a new adjustment. |
| `date` | string Optional | Statement cutoff day for the cash preview. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Optional |  Cash-dividend arguments from update_dividend_record, without confirmation or accept_provider_revision. |
| `dividends` | array[object] Optional | — |
| `dividends[].asset_id` | string Required | Open or closed holding. |
| `dividends[].ex_dividend_date` | string Required | Ex-dividend date as shown on the statement. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Required |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Required | Payment date as shown on the statement. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Required | Unique, stable dividend ID. |
| `dividends[].withholding_amount` | number Required |  minimum = 0 |
| `dividends[].cash_account_id` | string Optional | Cash receipt account. Omit for income only. |
| `dividends[].currency` | string Optional | Dividend currency. Defaults to the holding currency. |
| `dividends[].eligible_quantity` | number Optional |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Optional | Existing manual adjustments for gross, withholding and fees, in that order. Omit zero legs. |
| `dividends[].fees` | number Optional |  minimum = 0 |
| `dividends[].kind` | string Optional |  regular · special |
| `dividends[].record_id` | string Optional | Existing provider record to replace if necessary. |
| `expected_cash` | object Optional | Cash account ID to expected ending balance. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Optional | Ignore unedited provider records whose ex-day is after the close. Applies to all holdings unless tag_id is given. |
| `tag_id` | string Optional | Restrict affected assets and accounts to this tag from list_tags. |
| `time_zone` | string Optional | Statement IANA time zone, such as America/New_York. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews an exact statement dividend with gross amount, withholding and fees, optionally replacing a matched provider record.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | Open or closed holding. |
| `ex_dividend_date` | string Required | Ex-dividend date as shown on the statement. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Required |  exclusiveMinimum = 0 |
| `payment_date` | string Required | Payment date as shown on the statement. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Required | Unique, stable dividend ID. |
| `withholding_amount` | number Required |  minimum = 0 |
| `cash_account_id` | string Optional | Cash receipt account. Omit for income only. |
| `currency` | string Optional | Dividend currency. Defaults to the holding currency. |
| `eligible_quantity` | number Optional |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Optional | Existing manual adjustments for gross, withholding and fees, in that order. Omit zero legs. |
| `fees` | number Optional |  minimum = 0 |
| `kind` | string Optional |  regular · special |
| `record_id` | string Optional | Existing provider record to replace if necessary. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews selecting the tag group that determines dividend defaults.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tag_group_id` | string | null Required | From list_tags; null for none. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Write · recording permission and confirmed preview

Previews ignoring or restoring a dividend record.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `ignored` | boolean Required | — |
| `record_id` | string Required | From list_dividends. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews changing default dividend settings for a tag or untagged holdings.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- |
| `default_id` | string Required | A tag id of the basis tag group, or untagged; from get_dividend_settings. |
| `cash_accounts` | object Optional | Currency code → cash account id in that currency, or null to clear it. Currencies left out keep theirs. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Optional |  cash · reinvested |
| `update_existing_records` | boolean Optional | Also recalculate existing records at the previous rate. Defaults to false. |
| `withholding_rate` | number | null Optional | A fraction; null withholds nothing. maximum = 1 / minimum = 0 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews editing a dividend’s dates, booking or amounts. Statement records also accept exact gross, withholding and fees.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `record_id` | string Required | From list_dividends. |
| `accept_provider_revision` | boolean Optional | Take the data source's newer values instead; pass nothing else. |
| `amount_per_unit` | number Optional | Dividend per unit before tax, in the record's currency. minimum = 0 |
| `cash_account_id` | string | null Optional | With cash: the cash account it is paid into, in the record's currency; null records it as income only. A receipt that differs from the holding's setting applies to this record alone. |
| `eligible_quantity` | number Optional | Units that qualified on the ex-dividend day. minimum = 0 |
| `fees` | number Optional | Exact fees on a statement dividend. minimum = 0 |
| `gross_amount` | number Optional | Exact total on a statement dividend. exclusiveMinimum = 0 |
| `payment_date` | string Optional | The payment day. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Optional |  cash · reinvested |
| `reinvested_quantity` | number | null Optional | With reinvested: the units it bought; null works them out from the payment day's close. exclusiveMinimum = 0 |
| `withholding_amount` | number Optional | Exact tax on a statement dividend. minimum = 0 |
| `withholding_rate` | number Optional | Tax withheld, as a fraction (0.1 is 10 %). maximum = 1 / minimum = 0 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews changing dividend treatment or withholding for a holding.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | A holding with dividends, from get_dividend_settings. |
| `cash_account_id` | string | null Optional | With cash: the account in the holding's currency; null records dividends as income only. |
| `receipt_method` | string Optional |  cash · reinvested |
| `update_existing_records` | boolean Optional | Also recalculate existing records at the previous rate. Defaults to false (future dividends only). |
| `withholding_rate` | number | null Optional | A fraction; null withholds nothing. maximum = 1 / minimum = 0 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Related guides

- [WorthTrail MCP tool reference](https://worthtrail.app/mcp/tools/)
- [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/)
- [Investment tracking and MCP release history](https://worthtrail.app/changelog/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
