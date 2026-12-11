[HTML](https://worthtrail.app/mcp/tools/plans/)

# Liabilities, deposits and recurring plans

Permissions, inputs, results and example calls for Liabilities, deposits and recurring plans. Verified against v1.4.69. Read the [shared permission, response, error and retry rules](https://worthtrail.app/mcp/tools/#protocol).

## Tools on this page

- [`add_liability`](https://worthtrail.app/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/mcp/tools/plans/#update_liability)

## `add_liability`

Write · recording permission and confirmed preview

Previews creating a liability at its opening balance and currency.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- |
| `balance` | number Required | Amount owed (0 is allowed for a paid-off credit card or line of credit). minimum = 0 |
| `currency` | string Required | ISO currency code. |
| `name` | string Required | Liability name. maxLength = 100 / minLength = 1 |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `notes` | string Optional | Optional notes shown in WorthTrail. maxLength = 500 |
| `tags` | object Optional | Optional tags as {"tag group": "tag"}, by name or id from list_tags; null clears a group and groups left out keep their tag. A group or tag that does not exist yet is created first with save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews permanent deletion of a liability, its ledger and automatic repayment plan.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Required | From list_liabilities. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Read · Agent Access enabled and app unlocked

Returns the liability balance and records for repayments, increases and corrections.

Result fields (as applicable) · `liability` · `balance` · `state` · `transactions`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `liability_id` | string Required | From list_liabilities. |
| `limit` | integer Optional | Defaults to 50. maximum = 500 / minimum = 1 |

### Example call · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Read · Agent Access enabled and app unlocked

Returns paged occurrences of investment and repayment plans.

Result fields (as applicable) · `runs` · `next_offset`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `end_date` | string Optional | Due on or before this day. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optional | Defaults to 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Rows to skip, for the next page. Defaults to 0. minimum = 0 |
| `plan_id` | string Optional | Only this plan's runs, from list_recurring_plans. |
| `plan_kind` | string Optional |  investment · repayment |
| `start_date` | string Optional | Due on or after this day. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Example call · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Read · Agent Access enabled and app unlocked

Returns investment and repayment plans, optionally including ended plans.

Result fields (as applicable) · `plans`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `include_ended` | boolean Optional | Also list ended plans. Defaults to false. |

### Example call · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Read · Agent Access enabled and app unlocked

Returns paged deposit lifecycle events including interest and settlement.

Result fields (as applicable) · `events` · `next_offset`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- |
| `asset_id` | string Optional | Only this deposit's events. |
| `limit` | integer Optional | Defaults to 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Rows to skip, for the next page. Defaults to 0. minimum = 0 |

### Example call · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Read · Agent Access enabled and app unlocked

Returns term deposits, principal, rates, maturity and settlement details.

Result fields (as applicable) · `term_deposits`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- |
| `include_closed` | boolean Optional | Also list matured, withdrawn and renewed deposits. Defaults to false. |

### Example call · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Write · recording permission and confirmed preview

Previews opening a term deposit. Supply a term or maturity date and a fractional annual rate.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- |
| `annual_rate` | number Required | Nominal annual rate as a fraction: 0.0215 is 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Required | ISO currency code. |
| `name` | string Required | Product name. maxLength = 100 / minLength = 1 |
| `principal` | number Required |  exclusiveMinimum = 0 |
| `at_maturity` | string Optional | Defaults to confirm_manually: WorthTrail asks the user to confirm the amount. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Optional | Optional cash account the principal comes from. |
| `institution` | string Optional | Optional bank or provider. maxLength = 100 |
| `interest_destination` | string Optional | Where interest goes; cash_account needs payout_cash_account_id. Defaults to add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Optional | Defaults to at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Optional |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Optional | Optional notes shown in WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Optional | Cash account that receives interest and the payout at maturity. |
| `start_date` | string Optional | YYYY-MM-DD; defaults to today. Cannot be in the future. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Optional | Optional tags as {"tag group": "tag"}, by name or id from list_tags; null clears a group and groups left out keep their tag. A group or tag that does not exist yet is created first with save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Optional |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Optional |  maximum = 600 / minimum = 1 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews increasing an existing liability by a positive amount.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Required | Amount added to the debt. exclusiveMinimum = 0 |
| `liability_id` | string Required | An active liability, from list_liabilities. |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews a repayment and optional funding from a cash account.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Required | Amount repaid; no more than is owed. exclusiveMinimum = 0 |
| `liability_id` | string Required | An active liability, from list_liabilities. |
| `cash_account_id` | string Optional | Optional cash account the repayment comes out of. |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews a new or updated investment plan. New plans require the holding and an amount or quantity.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Optional | Money per purchase, or units with fixed_quantity. Required for a new plan. exclusiveMinimum = 0 |
| `amount_mode` | string Optional | Invest a fixed amount of money (default) or buy a fixed number of units. fixed_amount · fixed_quantity |
| `asset_id` | string Optional | The position to buy, from list_positions. Required for a new plan. |
| `cash_account_id` | string Optional | Optional cash account in the same currency that pays; null removes it when editing. |
| `day_of_month` | integer Optional | For monthly; a shorter month uses its last day. Defaults to the start date's day. maximum = 31 / minimum = 1 |
| `end_date` | string | null Optional | Optional last day, YYYY-MM-DD; null removes it when editing. |
| `fixed_price` | number Optional | Buy at this price every time instead of the market price. Required for manually valued assets. exclusiveMinimum = 0 |
| `frequency` | string Optional | Required for a new plan. daily · weekly · biweekly · monthly |
| `plan_id` | string Optional | Optional plan to edit, from list_recurring_plans. |
| `start_date` | string Optional | First day, YYYY-MM-DD; today or later. Defaults to today for a new plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Optional | Local time HH:mm. Defaults to 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Optional | 1 is Sunday … 7 is Saturday, for weekly and biweekly. Defaults to the start date's weekday. maximum = 7 / minimum = 1 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews a new or updated repayment plan. New plans require a liability and amount.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `allows_negative_cash` | boolean Optional | Keep paying when the cash account would go below zero. Defaults to false. |
| `amount` | number Optional | Amount repaid each time. Required for a new plan. exclusiveMinimum = 0 |
| `cash_account_id` | string Optional | Optional cash account in the same currency that pays; null removes it when editing. |
| `day_of_month` | integer Optional | For monthly; a shorter month uses its last day. Defaults to the start date's day. maximum = 31 / minimum = 1 |
| `end_date` | string | null Optional | Optional last day, YYYY-MM-DD; null removes it when editing. |
| `frequency` | string Optional | Required for a new plan. daily · weekly · biweekly · monthly |
| `liability_id` | string Optional | From list_liabilities. Required for a new plan. |
| `plan_id` | string Optional | Optional plan to edit, from list_recurring_plans. |
| `start_date` | string Optional | First day, YYYY-MM-DD; today or later. Defaults to today for a new plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Optional | Local time HH:mm. Defaults to 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Optional | 1 is Sunday … 7 is Saturday, for weekly and biweekly. Defaults to the start date's weekday. maximum = 7 / minimum = 1 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews a correction to the balance actually owed.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `balance` | number Required | The amount owed on that date. minimum = 0 |
| `liability_id` | string Required | From list_liabilities. |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews pausing, resuming or ending a recurring plan.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `plan_id` | string Required | From list_recurring_plans. |
| `state` | string Required |  paused · active · ended |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews maturity or early withdrawal. A partial withdrawal requires principal.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Required | The deposit's asset_id, from list_term_deposits. |
| `kind` | string Required |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Optional | Optional cash account in the same currency that receives the money. |
| `date` | string Optional | When it happened: ISO 8601 (local time if no offset), or YYYY-MM-DD for noon that day. Defaults to now. Cannot be in the future. |
| `fee` | number Optional |  minimum = 0 |
| `interest` | number Optional | Interest received with it. minimum = 0 |
| `note` | string Optional | Optional note shown in WorthTrail. maxLength = 500 |
| `penalty` | number Optional | Early-withdrawal penalty, if any. minimum = 0 |
| `principal` | number Optional | Principal taken out; defaults to all of it. Required for partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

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

Write · recording permission and confirmed preview

Previews editing a liability’s name, start date, notes or tags.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Required | From list_liabilities. |
| `name` | string Optional | New name. maxLength = 100 / minLength = 1 |
| `notes` | string Optional | Optional notes shown in WorthTrail. maxLength = 500 |
| `start_date` | string Optional | Opening balance start time: ISO 8601 (local time without an offset), or YYYY-MM-DD for noon. Omit to keep the current start. Cannot be later than now, the first subsequent entry or any automatic repayment plan start. |
| `tags` | object Optional | Optional tags as {"tag group": "tag"}, by name or id from list_tags; null clears a group and groups left out keep their tag. A group or tag that does not exist yet is created first with save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Related guides

- [WorthTrail MCP tool reference](https://worthtrail.app/mcp/tools/)
- [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/)
- [Investment tracking and MCP release history](https://worthtrail.app/changelog/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
