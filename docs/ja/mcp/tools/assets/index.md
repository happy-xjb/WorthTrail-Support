[HTML](https://worthtrail.app/ja/mcp/tools/assets/)

# 保有資産・現金口座・タグ

「保有資産・現金口座・タグ」ツールの権限、入力引数、戻り値、呼び出し例。 v1.4.69 で検証済み。[共通の権限・応答・エラー・再試行ルール](https://worthtrail.app/ja/mcp/tools/#protocol)を確認してください。

## このページのツール

- [`add_cash_account`](https://worthtrail.app/ja/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/ja/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/ja/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/ja/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/ja/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/ja/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/ja/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/ja/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/ja/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/ja/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/ja/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/ja/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/ja/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/ja/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/ja/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/ja/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/ja/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

書き込み · 記録権限とプレビュー確認が必要

開始残高と通貨を指定した現金口座の作成をプレビューします。確定時に asset_id を返します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `balance` | number 必須 | その通貨での残高。 |
| `currency` | string 必須 | ISO 通貨コード（例: CNY、USD）。 |
| `name` | string 必須 | 口座名。 maxLength = 100 / minLength = 1 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `notes` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `tags` | object 任意 | list_tags の名前または ID による {"タググループ": "タグ"} 形式の任意タグ。null で解除、省略グループは維持。未作成のグループ・タグは先に save_tag_group で作成します。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

手動評価資産の作成をプレビューします。確定時に asset_id を返します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `currency` | string 必須 | ISO 通貨コード。 |
| `name` | string 必須 | 資産名。 maxLength = 100 / minLength = 1 |
| `price` | number 必須 | 現在の 1 単位あたり評価額。 exclusiveMinimum = 0 |
| `quantity` | number 必須 | 保有数量。単一資産の場合は 1。 exclusiveMinimum = 0 |
| `average_cost` | number 任意 | 任意の 1 単位あたり原価。 minimum = 0 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `notes` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `symbol` | string 任意 | 任意の略称コード。省略時は資産名を使用。 maxLength = 20 |
| `tags` | object 任意 | list_tags の名前または ID による {"タググループ": "タグ"} 形式の任意タグ。null で解除、省略グループは維持。未作成のグループ・タグは先に save_tag_group で作成します。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

検索結果から市場銘柄の新規建玉をプレビューします（既存同一銘柄の確認含む）。確定時に asset_id を返します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `quantity` | number 必須 | 保有数量。 exclusiveMinimum = 0 |
| `result_id` | string 必須 | search_assets の結果 ID（例: yahooFinance-ETN）。 |
| `allow_duplicate` | boolean 任意 | 既定は false（既保有銘柄の重複追加を拒否）。true にすると別口座など同一銘柄の独立ポジションを追加できます。 |
| `average_cost` | number 任意 | 資産通貨での任意の平均取得単価。未指定時は原価・損益を追跡しません。cash_account_id 指定時は買付単価として必須。 minimum = 0 |
| `cash_account_id` | string 任意 | 支払いに使用する同通貨の任意の現金口座。 |
| `date` | string 任意 | 保有開始日時。ISO 8601 または YYYY-MM-DD（現地正午）。既定は現在時刻。 |
| `fee` | number 任意 | 資産通貨での任意の建玉手数料。初期原価と現金支出に加算されます。average_cost が必須。 minimum = 0 |
| `name` | string 任意 | 市場名の代わりに表示する任意の名前。 maxLength = 100 |
| `notes` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `tags` | object 任意 | list_tags の名前または ID による {"タググループ": "タグ"} 形式の任意タグ。null で解除、省略グループは維持。未作成のグループ・タグは先に save_tag_group で作成します。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

最大 50 件の市場銘柄建玉を事前検証します。確定時は asset_ids を返し、却下時は確認コードなしで rejected と詳細を返します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `items` | array[object] 必須 |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number 必須 | 保有数量。 exclusiveMinimum = 0 |
| `items[].result_id` | string 必須 | search_assets の結果 ID（例: yahooFinance-ETN）。 |
| `items[].allow_duplicate` | boolean 任意 | 既定は false（既保有銘柄の重複追加を拒否）。true にすると別口座など同一銘柄の独立ポジションを追加できます。 |
| `items[].average_cost` | number 任意 | 資産通貨での任意の平均取得単価。未指定時は原価・損益を追跡しません。cash_account_id 指定時は買付単価として必須。 minimum = 0 |
| `items[].cash_account_id` | string 任意 | 支払いに使用する同通貨の任意の現金口座。 |
| `items[].date` | string 任意 | 保有開始日時。ISO 8601 または YYYY-MM-DD（現地正午）。既定は現在時刻。 |
| `items[].fee` | number 任意 | 資産通貨での任意の建玉手数料。初期原価と現金支出に加算されます。average_cost が必須。 minimum = 0 |
| `items[].name` | string 任意 | 市場名の代わりに表示する任意の名前。 maxLength = 100 |
| `items[].notes` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `items[].tags` | object 任意 | list_tags の名前または ID による {"タググループ": "タグ"} 形式の任意タグ。null で解除、省略グループは維持。未作成のグループ・タグは先に save_tag_group で作成します。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

保有銘柄の全量決済と任意の現金決済をプレビューします。決済日は既存取引より後である必要があります。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得した未決済ポジション（現金・定期預金を除く）。 |
| `cash_account_id` | string 任意 | 売却代金を受け取る同通貨の任意の現金口座。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `fee` | number 任意 | 保有通貨での任意の決済手数料。 minimum = 0 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `price` | number 任意 | 1 単位あたり単価。省略時は現在価格。 minimum = 0 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

保有銘柄、現金口座、定期預金とその履歴の完全削除をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

書き込み · 記録権限とプレビュー確認が必要

資産 ID とレコード ID で指定した手動価格 1 件の削除をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | 手動評価資産の ID。 |
| `record_id` | string 必須 | list_asset_prices から取得。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

タググループの削除と、保有資産・負債からのタグ解除をプレビューします。元に戻せません。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `group_id` | string 必須 | list_tags から取得。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

読み取り · Agent Access 有効・アプリロック解除時

手動評価資産の価格履歴とレコード ID を返します。

戻り値フィールド（該当分） · `asset` · `currency` · `current_price` · `prices`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得した手動評価資産。 |

### 呼び出し例 · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

読み取り · Agent Access 有効・アプリロック解除時

決済済みポジションと満期・解約済み定期預金の決済日および実現損益を返します。

戻り値フィールド（該当分） · `positions` · `next_offset`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `end_date` | string 任意 | この日以前に決済されたもののみ。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 任意 | 既定は 200。 maximum = 2000 / minimum = 1 |
| `offset` | integer 任意 | 次ページ取得用にスキップする行数。既定は 0。 minimum = 0 |
| `start_date` | string 任意 | この日以降に決済されたもののみ。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼び出し例 · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

読み取り · Agent Access 有効・アプリロック解除時

削除済み資産・負債と関連レコードの履歴をページ送りで返します。

戻り値フィールド（該当分） · `records` · `next_offset`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `limit` | integer 任意 | 既定は 200。 maximum = 2000 / minimum = 1 |
| `offset` | integer 任意 | 次ページ取得用にスキップする行数。既定は 0。 minimum = 0 |

### 呼び出し例 · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

読み取り · Agent Access 有効・アプリロック解除時

口座別などの分類に使うタググループ、タグ名、ID を返します。

戻り値フィールド（該当分） · `groups`

引数なし。

### 呼び出し例 · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

書き込み · 記録権限とプレビュー確認が必要

指定日の手動単価の記録をプレビューします。最新日の評価額が現在価格に反映されます。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得した手動評価資産。 |
| `price` | number 必須 | 資産通貨での 1 単位あたり評価額。 exclusiveMinimum = 0 |
| `date` | string 任意 | 日付（YYYY-MM-DD）。既定は本日。未来日および資産追加日より前は不可。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

タググループと順序付きタグの作成または更新をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `name` | string 必須 | グループ名（例: 口座、リスク）。 maxLength = 50 / minLength = 1 |
| `tags` | array[string] 必須 | 表示順のタグ一覧。 maxItems = 50 / minItems = 1 |
| `group_id` | string 任意 | 編集対象のタググループ（list_tags から取得）。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

読み取り · Agent Access 有効・アプリロック解除時

一致する市場銘柄と検索結果 ID を返します。データソースや通貨で絞り込めます。

戻り値フィールド（該当分） · `results`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `query` | string 必須 | 銘柄コードまたは銘柄名（例: AAPL、7203.T、贵州茅台）。 maxLength = 100 / minLength = 1 |
| `currency` | string 任意 | 検索結果を絞り込む任意の通貨コード。 |
| `source` | string 任意 | 検索対象を限定する任意のデータソース。 yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

保有資産の名前、タグ、メモ、追加日の変更をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得。 |
| `added_date` | string 任意 | 資産保有（または現金残高）の開始日時。ISO 8601 または YYYY-MM-DD（現地正午）。前倒しは自由、後倒しは初回取引・入出金まで。建玉取引自体の日時変更には update_transaction を使います。 |
| `name` | string 任意 | 新しい名前。市場銘柄で空文字を渡すと市場名に戻ります。 maxLength = 100 |
| `notes` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `tags` | object 任意 | list_tags の名前または ID による {"タググループ": "タグ"} 形式の任意タグ。null で解除、省略グループは維持。未作成のグループ・タグは先に save_tag_group で作成します。 additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

決済済みポジションの編集と実現損益・連動現金の再計算をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_closed_positions から取得した決済済みポジション。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `fee` | number | null 任意 | 保有通貨での新しい決済手数料（null で削除）。決済取引がある場合のみ適用。 minimum = 0 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `price` | number 任意 | 保有通貨での新しい決済単価。 minimum = 0 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## 関連ガイド

- [WorthTrail MCP ツールリファレンス](https://worthtrail.app/ja/mcp/tools/)
- [MCP でポートフォリオを確認し投資取引を記録](https://worthtrail.app/ja/mcp/)
- [リリース履歴](https://worthtrail.app/ja/changelog/)

[App Store でダウンロード](https://apps.apple.com/jp/app/id6777620163)

更新日 2026-12-12
