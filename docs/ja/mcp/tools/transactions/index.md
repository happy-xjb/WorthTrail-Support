[HTML](https://worthtrail.app/ja/mcp/tools/transactions/)

# 投資取引と現金明細

「投資取引と現金明細」ツールの権限、入力引数、戻り値、呼び出し例。 v1.4.69 で検証済み。[共通の権限・応答・エラー・再試行ルール](https://worthtrail.app/ja/mcp/tools/#protocol)を確認してください。

## このページのツール

- [`correct_holding`](https://worthtrail.app/ja/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/ja/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/ja/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/ja/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/ja/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/ja/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/ja/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/ja/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/ja/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/ja/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/ja/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/ja/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/ja/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/ja/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/ja/mcp/tools/transactions/#update_transaction)

## `correct_holding`

書き込み · 記録権限とプレビュー確認が必要

指定日時点の実際の保有数量または証券会社報告原価への補正をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得した保有銘柄。 |
| `average_cost` | number 任意 | 資産通貨での 1 単位あたり平均原価。 minimum = 0 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `diluted_cost` | number 任意 | average_cost の代わりに指定する資産通貨での希薄化単価。 minimum = 0 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `quantity` | number 任意 | 指定日時点であるべき合計保有数量。省略時は現在数量を維持（原価のみ補正）。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

対象の保有・現金・負債レコードの削除と残高再計算をプレビューします。この削除は取り消せません。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `transaction_id` | string 必須 | list_transactions または list_liability_transactions から取得。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

読み取り · エージェントアクセス 有効・アプリロック解除時

日付、保有銘柄、負債、カテゴリ、種別で絞り込めるポートフォリオ全体のタイムラインをページ送りで返します。

戻り値フィールド（該当分） · `records` · `next_offset`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 任意 | この資産（保有中・決済済み）に関わるレコードのみ。 |
| `category` | string 任意 |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string 任意 | この日以前。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string 任意 |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string 任意 | この負債に関わるレコードのみ。 |
| `limit` | integer 任意 | 既定は 200。 maximum = 5000 / minimum = 1 |
| `offset` | integer 任意 | 次ページ取得用にスキップする行数。既定は 0。 minimum = 0 |
| `start_date` | string 任意 | この日以降。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼び出し例 · tools/call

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

読み取り · エージェントアクセス 有効・アプリロック解除時

単一保有銘柄の売買・補正履歴、または単一現金口座の入出金明細をレコード ID 付きで返します。

戻り値フィールド（該当分） · `asset` · `cash_account` · `currency` · `trades` · `entries`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions または list_closed_positions の未決済・決済済み保有資産または現金口座。 |
| `limit` | integer 任意 | 既定は 50。 maximum = 500 / minimum = 1 |

### 呼び出し例 · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

書き込み · 記録権限とプレビュー確認が必要

1〜100 行を指定順に事前検証し、行ごとのプレビューまたは validation_failed を返します。バッチ全体が 1 回の確認と 1 件の履歴にまとまります。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `items` | array[object] 必須 | 処理順の取引オブジェクト配列。各要素に type（cash_change / cash_interest / cash_fee / cash_transfer / buy / sell）と対応する単一ツールの引数（confirmation 除く）を指定します。 maxItems = 100 / minItems = 1 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

既存保有銘柄の買付または確定済み投信買付をプレビューします。手数料や同通貨現金口座と連携した決済を伴う場合は単価が必須です。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得した保有銘柄。 |
| `quantity` | number 必須 | 取引数量。 exclusiveMinimum = 0 |
| `cash_account_id` | string 任意 | 買付代金の支払いまたは売却代金の受取に使う同通貨の任意現金口座。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `fee` | number 任意 | 保有通貨での任意取引手数料（手数料・税）。買付では原価と支出に加算、売却では実現損益と受取額から控除。price が必須。 minimum = 0 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `price` | number 任意 | 保有通貨での任意約定単価。未指定時は数量のみ変動し平均原価・実現損益は更新されません。cash_account_id 指定時は必須。 minimum = 0 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

口座通貨での現金入金または出金をプレビューします。符号付き金額を指定します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `amount` | number 必須 | 口座通貨での符号付き金額。 |
| `cash_account_id` | string 必須 | list_positions から取得した現金口座（kind が cash）。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

現金口座から差し引かれる単独の投資費用をプレビューします。正の金額を指定します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `amount` | number 必須 | 口座通貨での正の手数料額。 exclusiveMinimum = 0 |
| `cash_account_id` | string 必須 | 手数料を支払う現金口座（list_positions の kind cash）。 |
| `asset_id` | string 任意 | この費用に関連する任意の保有銘柄（例: ADR 管理費の対象株）。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

現金口座へ入金され投資収益に計上される正の利息をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `amount` | number 必須 | 口座通貨での正の利息額。 exclusiveMinimum = 0 |
| `cash_account_id` | string 必須 | 利息を受け取る現金口座（list_positions の kind cash）。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

現金振替または為替両替の連動明細と手数料をプレビューします。両替時は着金額を指定します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `amount` | number 必須 | 送金元口座から出金する金額（送金元通貨）。 exclusiveMinimum = 0 |
| `from_cash_account_id` | string 必須 | 出金元の口座。 |
| `to_cash_account_id` | string 必須 | 入金先の口座。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `fee` | number 任意 | 手数料口座の通貨で支払う任意の振替・為替手数料。投資費用に計上され、振替と一括で取り消されます。 minimum = 0 |
| `fee_account` | string 任意 | 手数料を負担する口座。異通貨両替は既定 destination、同通貨振替は既定 source。 source · destination |
| `fee_cash_account_id` | string 任意 | 手数料を支払う第三の現金口座（例: HKD→CNY 両替で USD 口座から手数料支払い）。fee_account より優先されます。 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `received_amount` | number 任意 | 入金先口座に着金する金額（入金先通貨）。異通貨両替では必須、同通貨振替では省略または amount と同値。 exclusiveMinimum = 0 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

対象保有銘柄の株式分割・併合・無償割当を権利落ち日と比率でプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得した上場銘柄。 |
| `denominator` | integer 必須 | 変更前株数（例: 1 対 3 分割は 1、5 対 1 併合は 5、10 対 2 無償割当は 10）。numerator と異なる値が必要です。 minimum = 1 |
| `ex_date` | string 必須 | 分割または無償割当が発効する権利落ち日（YYYY-MM-DD）。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer 必須 | 変更後株数（例: 1 対 3 分割は 3、5 対 1 併合は 1、10 対 2 無償割当は 12）。 minimum = 1 |
| `kind` | string 任意 | 任意の処理種別。numerator > denominator なら既定 split、それ以外は reverse_split。 split · reverse_split · bonus_issue |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

保有数量の範囲内での売却または投信解約をプレビューします。単価と原価があれば実現損益を算出します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得した保有銘柄。 |
| `quantity` | number 必須 | 取引数量。 exclusiveMinimum = 0 |
| `cash_account_id` | string 任意 | 買付代金の支払いまたは売却代金の受取に使う同通貨の任意現金口座。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `fee` | number 任意 | 保有通貨での任意取引手数料（手数料・税）。買付では原価と支出に加算、売却では実現損益と受取額から控除。price が必須。 minimum = 0 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `price` | number 任意 | 保有通貨での任意約定単価。未指定時は数量のみ変動し平均原価・実現損益は更新されません。cash_account_id 指定時は必須。 minimum = 0 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

追加口数・株数として受け取る収益をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得した保有銘柄。 |
| `quantity` | number 必須 | 受け取った数量。 exclusiveMinimum = 0 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

対応する現金明細または連動為替振替の編集をプレビューします。有効フィールドは種別により異なります。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `transaction_id` | string 必須 | list_transactions から取得した現金明細 ID。 |
| `amount` | number 任意 | 明細通貨での新しい金額（manualAdjustment は符号付き、openingBalance は 0 以上、振替・両替は 0 超）。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `fee` | number | null 任意 | 振替・為替両替専用。手数料口座通貨での新手数料。null または 0 で付随手数料を削除。 minimum = 0 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `received_amount` | number 任意 | 異通貨両替専用。入金先通貨での新しい受取金額。 exclusiveMinimum = 0 |
| `sent_amount` | number 任意 | 異通貨両替専用。送金元通貨での新しい送金金額。 exclusiveMinimum = 0 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

売買、保有補正、口数収益の編集をプレビューします。編集可能フィールドはレコード種別により異なります。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `transaction_id` | string 必須 | list_transactions から取得した売買または保有補正の ID。 |
| `action` | string 任意 | 既定は現在の売買区分。保有補正には使用不可。 buy · sell |
| `average_cost` | number | null 任意 | 保有補正の 1 単位あたり平均原価。null で市場価格から算出。保有補正専用。 minimum = 0 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `fee` | number | null 任意 | 資産通貨での取引手数料。null または 0 で削除、省略時は維持。保有補正には使用不可。 minimum = 0 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `price` | number | null 任意 | 資産通貨での 1 単位あたり単価。null で削除、省略時は維持。保有補正には使用不可。 minimum = 0 |
| `quantity` | number 任意 | 取引数量（0 超）または保有補正で設定する保有数量。省略時は維持。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

## 関連ガイド

- [WorthTrail MCP ツールリファレンス](https://worthtrail.app/ja/mcp/tools/)
- [MCP でポートフォリオを確認し投資取引を記録](https://worthtrail.app/ja/mcp/)
- [リリース履歴](https://worthtrail.app/ja/changelog/)

[App Store でダウンロード](https://apps.apple.com/jp/app/id6777620163)

更新日 2026-12-12
