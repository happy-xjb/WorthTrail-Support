[HTML](https://worthtrail.app/ja/mcp/tools/income/)

# 配当と明細照合

「配当と明細照合」ツールの権限、入力引数、戻り値、呼び出し例。 v1.4.69 で検証済み。[共通の権限・応答・エラー・再試行ルール](https://worthtrail.app/ja/mcp/tools/#protocol)を確認してください。

## このページのツール

- [`get_dividend_forecast`](https://worthtrail.app/ja/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/ja/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/ja/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/ja/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/ja/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/ja/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/ja/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/ja/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/ja/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/ja/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/ja/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/ja/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

読み取り · Agent Access 有効・アプリロック解除時

今後 12 か月間の確定および予測配当を月別・支払別・銘柄別に返します。

戻り値フィールド（該当分） · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

引数なし。

### 呼び出し例 · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

読み取り · Agent Access 有効・アプリロック解除時

銘柄別およびタグ既定の配当計上設定を返します。

戻り値フィールド（該当分） · `basis_tag_group` · `defaults` · `holdings`

引数なし。

### 呼び出し例 · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

読み取り · Agent Access 有効・アプリロック解除時

明細締日時点の保有数量・現金残高と、指定した期待値との差異を返します。

戻り値フィールド（該当分） · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `date` | string 必須 | 明細締日（当日含む）。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string 任意 | 対象現金をこの口座に限定します。タグ未指定時はこの口座で決済される証券も含みます。 |
| `expected_cash` | object 任意 | 口座 ID から期待期末残高への対応表。 additionalProperties = {"type": "number"} |
| `expected_quantities` | object 任意 | 資産 ID から期待期末数量への対応表。省略された銘柄は比較しません。 additionalProperties = {"type": "number"} |
| `limit` | integer 任意 | 既定は 200。 maximum = 2000 / minimum = 1 |
| `offset` | integer 任意 | 次ページ取得用にスキップする行数。既定は 0。 minimum = 0 |
| `start_date` | string 任意 | 照合対象となる明細履歴の開始日（当日含む）。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string 任意 | list_tags から取得したタグ。 |
| `time_zone` | string 任意 | IANA タイムゾーン（例: America/New_York）。既定はポートフォリオの報告タイムゾーン。 |

### 呼び出し例 · tools/call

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

読み取り · Agent Access 有効・アプリロック解除時

データソース提供の配当イベントと 1 単位あたり配当額を返します。

戻り値フィールド（該当分） · `holdings`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 任意 | この資産のイベントのみ。 |

### 呼び出し例 · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

読み取り · Agent Access 有効・アプリロック解除時

権利落ち日順の配当レコード（金額・計上状態含む）をページ送りで返します。

戻り値フィールド（該当分） · `records` · `next_offset`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 任意 | この資産の配当のみ。 |
| `end_date` | string 任意 | 権利落ち日がこの日以前。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 任意 | 既定は 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 任意 | 次ページ取得用にスキップする行数。既定は 0。 minimum = 0 |
| `start_date` | string 任意 | 権利落ち日がこの日以降。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string 任意 |  pending · paid · ignored |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

明細照合の調整を一括プレビューします。安定した batch_id で同一内容の再試行が可能で、引数変更時の再利用は失敗します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `batch_id` | string 必須 | 一意で安定した明細または補正バッチ ID。 |
| `cash_entries` | array[object] 任意 | — |
| `cash_entries[].amount` | number 必須 | — |
| `cash_entries[].date` | string 必須 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `cash_entries[].cash_account_id` | string 任意 | 新規調整を行う現金口座。 |
| `cash_entries[].cash_entry_id` | string 任意 | 編集対象の既存手動現金調整レコード。 |
| `cash_entries[].note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `cash_entries[].reference` | string 任意 | 新規調整行の一意で安定した ID。 |
| `date` | string 任意 | 現金プレビュー用の明細締日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] 任意 |  update_dividend_record の現金配当引数（confirmation と accept_provider_revision を除く）。 |
| `dividends` | array[object] 任意 | — |
| `dividends[].asset_id` | string 必須 | 保有中または決済済みの銘柄。 |
| `dividends[].ex_dividend_date` | string 必須 | 明細記載の権利落ち日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number 必須 |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string 必須 | 明細記載の支払日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string 必須 | 一意で安定した配当 ID。 |
| `dividends[].withholding_amount` | number 必須 |  minimum = 0 |
| `dividends[].cash_account_id` | string 任意 | 受取現金口座。収益のみ計上する場合は省略。 |
| `dividends[].currency` | string 任意 | 配当通貨。省略時は保有銘柄の通貨を使用。 |
| `dividends[].eligible_quantity` | number 任意 |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] 任意 | 税引前・源泉税・手数料の既存手動調整 ID をこの順で指定。ゼロ項目は省略。 |
| `dividends[].fees` | number 任意 |  minimum = 0 |
| `dividends[].kind` | string 任意 |  regular · special |
| `dividends[].record_id` | string 任意 | 必要に応じて置き換える既存プロバイダ記録。 |
| `expected_cash` | object 任意 | 現金口座 ID と期待期末残高の対応表。 additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean 任意 | 決済後に権利落ち日がある未編集プロバイダ記録を無視します。tag_id 未指定時は全保有銘柄が対象。 |
| `tag_id` | string 任意 | 対象資産・口座を list_tags のこのタグに限定します。 |
| `time_zone` | string 任意 | 明細の IANA タイムゾーン（例: America/New_York）。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

税引前金額・源泉税・手数料を厳密に指定する明細配当をプレビューし、必要に応じて一致するプロバイダ記録を置き換えます。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | 保有中または決済済みの銘柄。 |
| `ex_dividend_date` | string 必須 | 明細記載の権利落ち日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number 必須 |  exclusiveMinimum = 0 |
| `payment_date` | string 必須 | 明細記載の支払日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string 必須 | 一意で安定した配当 ID。 |
| `withholding_amount` | number 必須 |  minimum = 0 |
| `cash_account_id` | string 任意 | 受取現金口座。収益のみ計上する場合は省略。 |
| `currency` | string 任意 | 配当通貨。省略時は保有銘柄の通貨を使用。 |
| `eligible_quantity` | number 任意 |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] 任意 | 税引前・源泉税・手数料の既存手動調整 ID をこの順で指定。ゼロ項目は省略。 |
| `fees` | number 任意 |  minimum = 0 |
| `kind` | string 任意 |  regular · special |
| `record_id` | string 任意 | 必要に応じて置き換える既存プロバイダ記録。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

配当の既定ルールを決定する基準タググループの選択をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `tag_group_id` | string | null 必須 | list_tags から取得。null で指定なし。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

書き込み · 記録権限とプレビュー確認が必要

配当レコードの無視または復元をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `ignored` | boolean 必須 | — |
| `record_id` | string 必須 | list_dividends から取得。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

タグまたは未分類銘柄に対する既定の配当設定の変更をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `default_id` | string 必須 | 基準タググループのタグ ID または untagged（get_dividend_settings から取得）。 |
| `cash_accounts` | object 任意 | 通貨コードから同通貨現金口座 ID への対応表（null で解除、省略通貨は維持）。 additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string 任意 |  cash · reinvested |
| `update_existing_records` | boolean 任意 | 旧税率で計上済みの既存レコードも再計算します。既定は false。 |
| `withholding_rate` | number | null 任意 | 小数で表す税率。null は源泉徴収なし。 maximum = 1 / minimum = 0 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

配当の日付、計上方法、金額の編集をプレビューします。明細配当では税引前・源泉税・手数料の厳密値も指定できます。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `record_id` | string 必須 | list_dividends から取得。 |
| `accept_provider_revision` | boolean 任意 | データソースの最新改定値を採用します。他の引数は同時に渡さないでください。 |
| `amount_per_unit` | number 任意 | レコード通貨での 1 単位あたり税引前配当。 minimum = 0 |
| `cash_account_id` | string | null 任意 | 現金受取時の同通貨口座。null で収益のみ計上。銘柄設定と異なる場合はこのレコードのみに適用。 |
| `eligible_quantity` | number 任意 | 権利落ち日時点で配当対象となった数量。 minimum = 0 |
| `fees` | number 任意 | 明細配当の厳密な手数料。 minimum = 0 |
| `gross_amount` | number 任意 | 明細配当の厳密な税引前総額。 exclusiveMinimum = 0 |
| `payment_date` | string 任意 | 支払日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string 任意 |  cash · reinvested |
| `reinvested_quantity` | number | null 任意 | 再投資で取得した数量。null の場合は支払日終値から算出。 exclusiveMinimum = 0 |
| `withholding_amount` | number 任意 | 明細配当の厳密な源泉税額。 minimum = 0 |
| `withholding_rate` | number 任意 | 源泉税率（小数、0.1 は 10%）。 maximum = 1 / minimum = 0 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

特定保有銘柄の配当処理方法や源泉税率の変更をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | get_dividend_settings から取得した配当対象銘柄。 |
| `cash_account_id` | string | null 任意 | 現金受取時の同通貨口座。null で収益のみ計上。 |
| `receipt_method` | string 任意 |  cash · reinvested |
| `update_existing_records` | boolean 任意 | 旧税率の既存レコードも再計算します。既定は false（今後の配当のみ）。 |
| `withholding_rate` | number | null 任意 | 小数で表す税率。null は源泉徴収なし。 maximum = 1 / minimum = 0 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## 関連ガイド

- [WorthTrail MCP ツールリファレンス](https://worthtrail.app/ja/mcp/tools/)
- [MCP でポートフォリオを確認し投資取引を記録](https://worthtrail.app/ja/mcp/)
- [リリース履歴](https://worthtrail.app/ja/changelog/)

[App Store でダウンロード](https://apps.apple.com/jp/app/id6777620163)

更新日 2026-12-12
