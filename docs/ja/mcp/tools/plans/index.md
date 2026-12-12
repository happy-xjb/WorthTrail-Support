[HTML](https://worthtrail.app/ja/mcp/tools/plans/)

# 負債・定期預金・積立プラン

「負債・定期預金・積立プラン」ツールの権限、入力引数、戻り値、呼び出し例。 v1.4.69 で検証済み。[共通の権限・応答・エラー・再試行ルール](https://worthtrail.app/ja/mcp/tools/#protocol)を確認してください。

## このページのツール

- [`add_liability`](https://worthtrail.app/ja/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/ja/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/ja/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/ja/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/ja/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/ja/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/ja/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/ja/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/ja/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/ja/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/ja/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/ja/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/ja/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/ja/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/ja/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/ja/mcp/tools/plans/#update_liability)

## `add_liability`

書き込み · 記録権限とプレビュー確認が必要

開始残高と通貨を指定した負債の作成をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `balance` | number 必須 | 借入残高（完済済みのクレジットカードや与信枠は 0 可）。 minimum = 0 |
| `currency` | string 必須 | ISO 通貨コード。 |
| `name` | string 必須 | 負債名。 maxLength = 100 / minLength = 1 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `notes` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `tags` | object 任意 | list_tags の名前または ID による {"タググループ": "タグ"} 形式の任意タグ。null で解除、省略グループは維持。未作成のグループ・タグは先に save_tag_group で作成します。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

負債とその明細・自動返済プランの完全削除をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `liability_id` | string 必須 | list_liabilities から取得。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

読み取り · Agent Access 有効・アプリロック解除時

負債残高と、返済・増加・残高補正の履歴を返します。

戻り値フィールド（該当分） · `liability` · `balance` · `state` · `transactions`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `liability_id` | string 必須 | list_liabilities から取得。 |
| `limit` | integer 任意 | 既定は 50。 maximum = 500 / minimum = 1 |

### 呼び出し例 · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

読み取り · Agent Access 有効・アプリロック解除時

積立・返済プランの実行履歴をページ送りで返します。

戻り値フィールド（該当分） · `runs` · `next_offset`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `end_date` | string 任意 | 予定日がこの日以前。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 任意 | 既定は 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 任意 | 次ページ取得用にスキップする行数。既定は 0。 minimum = 0 |
| `plan_id` | string 任意 | list_recurring_plans のこのプランの実行履歴のみ。 |
| `plan_kind` | string 任意 |  investment · repayment |
| `start_date` | string 任意 | 予定日がこの日以降。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼び出し例 · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

読み取り · Agent Access 有効・アプリロック解除時

積立投資プランと返済プランを返します。任意で終了済みプランも含められます。

戻り値フィールド（該当分） · `plans`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `include_ended` | boolean 任意 | 終了済みプランも含めます。既定は false。 |

### 呼び出し例 · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

読み取り · Agent Access 有効・アプリロック解除時

利息付与や決済を含む定期預金のライフサイクル履歴をページ送りで返します。

戻り値フィールド（該当分） · `events` · `next_offset`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 任意 | この定期預金のイベントのみ。 |
| `limit` | integer 任意 | 既定は 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 任意 | 次ページ取得用にスキップする行数。既定は 0。 minimum = 0 |

### 呼び出し例 · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

読み取り · Agent Access 有効・アプリロック解除時

定期預金の元本、金利、満期日、決済設定を返します。

戻り値フィールド（該当分） · `term_deposits`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `include_closed` | boolean 任意 | 満期・解約・継続済みの定期預金も含めます。既定は false。 |

### 呼び出し例 · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

書き込み · 記録権限とプレビュー確認が必要

定期預金の開設をプレビューします。期間または満期日と、小数の年利率を指定します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `annual_rate` | number 必須 | 名目年利率（小数）。例: 0.0215 は 2.15%。 maximum = 1 / minimum = 0 |
| `currency` | string 必須 | ISO 通貨コード。 |
| `name` | string 必須 | 商品名。 maxLength = 100 / minLength = 1 |
| `principal` | number 必須 |  exclusiveMinimum = 0 |
| `at_maturity` | string 任意 | 既定は confirm_manually（満期時にユーザーが金額を確認）。 confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string 任意 | 元本の出金元となる任意の現金口座。 |
| `institution` | string 任意 | 任意の銀行または金融機関名。 maxLength = 100 |
| `interest_destination` | string 任意 | 利息の受取先。cash_account 指定時は payout_cash_account_id が必須。既定は add_to_deposit。 add_to_deposit · cash_account · external |
| `interest_frequency` | string 任意 | 既定は at_maturity（満期時受取）。 at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string 任意 |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `payout_cash_account_id` | string 任意 | 利息および満期償還金を受け取る現金口座。 |
| `start_date` | string 任意 | YYYY-MM-DD。既定は本日、未来日は不可。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object 任意 | list_tags の名前または ID による {"タググループ": "タグ"} 形式の任意タグ。null で解除、省略グループは維持。未作成のグループ・タグは先に save_tag_group で作成します。 additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer 任意 |  maximum = 18250 / minimum = 1 |
| `term_months` | integer 任意 |  maximum = 600 / minimum = 1 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

既存負債を正の金額で増加させる操作をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `amount` | number 必須 | 負債に追加する金額。 exclusiveMinimum = 0 |
| `liability_id` | string 必須 | list_liabilities から取得した有効な負債。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

返済および任意の現金口座からの出金をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `amount` | number 必須 | 返済額（借入残高以下）。 exclusiveMinimum = 0 |
| `liability_id` | string 必須 | list_liabilities から取得した有効な負債。 |
| `cash_account_id` | string 任意 | 返済資金の出金元となる任意の現金口座。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

積立投資プランの新規作成または更新をプレビューします。新規時は対象銘柄と金額または数量が必要です。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `amount` | number 任意 | 1 回あたりの買付金額（fixed_quantity の場合は数量）。新規プランでは必須。 exclusiveMinimum = 0 |
| `amount_mode` | string 任意 | 定額投資（既定）または定量買付を選択。 fixed_amount · fixed_quantity |
| `asset_id` | string 任意 | 買付対象銘柄（list_positions から取得）。新規プランでは必須。 |
| `cash_account_id` | string 任意 | 支払元となる同通貨の任意現金口座。編集時に null で解除。 |
| `day_of_month` | integer 任意 | 毎月プランの実行日。日数が短い月は月末。既定は開始日の日付。 maximum = 31 / minimum = 1 |
| `end_date` | string | null 任意 | 任意の終了日（YYYY-MM-DD）。編集時に null で解除。 |
| `fixed_price` | number 任意 | 市場価格の代わりに毎回使用する固定買付価格。手動評価資産では必須。 exclusiveMinimum = 0 |
| `frequency` | string 任意 | 新規プランでは必須。 daily · weekly · biweekly · monthly |
| `plan_id` | string 任意 | 編集対象のプラン（list_recurring_plans から取得）。 |
| `start_date` | string 任意 | 開始日（YYYY-MM-DD、本日以降）。新規プランの既定は本日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string 任意 | ローカル時刻 HH:mm。既定は 09:00。 pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer 任意 | 毎週・隔週プランの曜日（1=日曜 … 7=土曜）。既定は開始日の曜日。 maximum = 7 / minimum = 1 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

返済プランの新規作成または更新をプレビューします。新規時は対象負債と返済額が必要です。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `allows_negative_cash` | boolean 任意 | 現金口座がマイナスになっても返済を継続するか。既定は false。 |
| `amount` | number 任意 | 1 回あたりの返済額。新規プランでは必須。 exclusiveMinimum = 0 |
| `cash_account_id` | string 任意 | 支払元となる同通貨の任意現金口座。編集時に null で解除。 |
| `day_of_month` | integer 任意 | 毎月プランの実行日。日数が短い月は月末。既定は開始日の日付。 maximum = 31 / minimum = 1 |
| `end_date` | string | null 任意 | 任意の終了日（YYYY-MM-DD）。編集時に null で解除。 |
| `frequency` | string 任意 | 新規プランでは必須。 daily · weekly · biweekly · monthly |
| `liability_id` | string 任意 | list_liabilities から取得。新規プランでは必須。 |
| `plan_id` | string 任意 | 編集対象のプラン（list_recurring_plans から取得）。 |
| `start_date` | string 任意 | 開始日（YYYY-MM-DD、本日以降）。新規プランの既定は本日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string 任意 | ローカル時刻 HH:mm。既定は 09:00。 pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer 任意 | 毎週・隔週プランの曜日（1=日曜 … 7=土曜）。既定は開始日の曜日。 maximum = 7 / minimum = 1 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

実際の借入残高への補正をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `balance` | number 必須 | その日付時点の借入残高。 minimum = 0 |
| `liability_id` | string 必須 | list_liabilities から取得。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

定期プランの一時停止、再開、終了をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `plan_id` | string 必須 | list_recurring_plans から取得。 |
| `state` | string 必須 |  paused · active · ended |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

満期決済または中途解約をプレビューします。一部解約時は元本額が必要です。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_term_deposits から取得した定期預金の asset_id。 |
| `kind` | string 必須 |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string 任意 | 資金を受け取る同通貨の任意の現金口座。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `fee` | number 任意 |  minimum = 0 |
| `interest` | number 任意 | 同時に受け取った利息。 minimum = 0 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `penalty` | number 任意 | 中途解約違約金（該当する場合）。 minimum = 0 |
| `principal` | number 任意 | 引き出す元本額。既定は全額。partial_withdrawal では必須。 exclusiveMinimum = 0 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

負債の名前、開始日、メモ、タグの編集をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `liability_id` | string 必須 | list_liabilities から取得。 |
| `name` | string 任意 | 新しい名前。 maxLength = 100 / minLength = 1 |
| `notes` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `start_date` | string 任意 | 期首残高の開始日時（ISO 8601 または YYYY-MM-DD で正午）。省略時は維持。現在時刻、初回明細、自動返済開始日より後にはできません。 |
| `tags` | object 任意 | list_tags の名前または ID による {"タググループ": "タグ"} 形式の任意タグ。null で解除、省略グループは維持。未作成のグループ・タグは先に save_tag_group で作成します。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## 関連ガイド

- [WorthTrail MCP ツールリファレンス](https://worthtrail.app/ja/mcp/tools/)
- [MCP でポートフォリオを確認し投資取引を記録](https://worthtrail.app/ja/mcp/)
- [リリース履歴](https://worthtrail.app/ja/changelog/)

[App Store でダウンロード](https://apps.apple.com/jp/app/id6777620163)

更新日 2026-12-12
