[HTML](https://worthtrail.app/ja/mcp/tools/portfolio/)

# 資産・損益・履歴スナップショット

「資産・損益・履歴スナップショット」ツールの権限、入力引数、戻り値、呼び出し例。 v1.4.69 で検証済み。[共通の権限・応答・エラー・再試行ルール](https://worthtrail.app/ja/mcp/tools/#protocol)を確認してください。

## このページのツール

- [`create_snapshot`](https://worthtrail.app/ja/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/ja/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/ja/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/ja/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/ja/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/ja/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/ja/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

書き込み · 記録権限とプレビュー確認が必要

本日の手動スナップショット保存をプレビューします。本日の既存手動レコードは上書きされます。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

書き込み · 記録権限とプレビュー確認が必要

スナップショット ID による削除をプレビューします。元に戻せません。自動履歴は再補完される場合があります。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `snapshot_ids` | array[string] 必須 | list_snapshot_records から取得した ID 一覧。 maxItems = 500 / minItems = 1 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

読み取り · Agent Access 有効・アプリロック解除時

タググループ内の各タグ（未分類を含む）ごとに、所属資産・負債、純額、構成比を集計します。

戻り値フィールド（該当分） · `tag_group` · `total_assets` · `groups`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `tag_group_id` | string 必須 | list_tags から取得。 |
| `currency` | string 任意 | 金額表示に使う ISO 通貨コード。既定はユーザーの基準通貨。 |

### 呼び出し例 · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

読み取り · Agent Access 有効・アプリロック解除時

保有中・決済済み・削除済み資産の日別数量、価格、原価、評価額、未受領配当を返します。

戻り値フィールド（該当分） · `asset_id` · `days` · `next_offset`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions、list_closed_positions、またはスナップショットから取得。 |
| `currency` | string 任意 | 金額表示に使う ISO 通貨コード。既定はユーザーの基準通貨。 |
| `end_date` | string 任意 | 終了日（当日含む）。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 任意 | 既定は 500。 maximum = 5000 / minimum = 1 |
| `offset` | integer 任意 | 次ページ取得用にスキップする行数。既定は 0。 minimum = 0 |
| `start_date` | string 任意 | 開始日（当日含む）。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼び出し例 · tools/call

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

読み取り · Agent Access 有効・アプリロック解除時

原価記録のある保有銘柄の原価、評価額、実現・含み損益、および決済済み銘柄の損益を返します。

戻り値フィールド（該当分） · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `currency` | string 任意 | 金額表示に使う ISO 通貨コード。既定はユーザーの基準通貨。 |

### 呼び出し例 · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

読み取り · Agent Access 有効・アプリロック解除時

カレンダー期間ごとの損益、収益率、期末評価額を返します。任意で銘柄別の寄与度を含められます。

戻り値フィールド（該当分） · `period` · `scope` · `periods` · `next_offset`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 任意 | scope が asset のときに使用。 |
| `currency` | string 任意 | 金額表示に使う ISO 通貨コード。既定はユーザーの基準通貨。 |
| `end_date` | string 任意 | 開始日がこの日以前の期間のみ返します。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean 任意 | 各資産・負債の寄与度も列挙します。1 回の呼び出しで最大 400 期間。 |
| `limit` | integer 任意 | 既定は 400。 maximum = 5000 / minimum = 1 |
| `offset` | integer 任意 | 次ページ取得用にスキップする行数。既定は 0。 minimum = 0 |
| `period` | string 任意 | 既定は day。 day · week · month · year |
| `scope` | string 任意 | 既定は net_worth。asset は asset_id（未決済・決済済み可）、tag は tag_group_id（単一タグ指定時は tag_id も）が必要です。 net_worth · total_assets · asset · tag |
| `start_date` | string 任意 | 開始日がこの日以降の期間のみ返します。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 任意 | scope が tag のときに使用（list_tags から取得）。 |
| `tag_id` | string 任意 | scope が tag のときの単一タグ。グループ全体を対象にする場合は省略。 |

### 呼び出し例 · tools/call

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

読み取り · Agent Access 有効・アプリロック解除時

気配値の更新状況、有効なデータソース、履歴の欠損、バックフィル進捗を返します。

戻り値フィールド（該当分） · `quotes` · `incomplete_history_days` · `price_history_gaps`

引数なし。

### 呼び出し例 · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

読み取り · Agent Access 有効・アプリロック解除時

現在および最大ドローダウンと、各下落局面の高値・安値・回復日を返します。

戻り値フィールド（該当分） · `current_drawdown` · `maximum_drawdown` · `declines`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `range` | string 必須 | 1W・1M・3M・6M・1Y は現在まで、MTD・YTD は月初・年初から、ALL は全期間、CUSTOM は start_date と end_date が必要です。 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string 任意 | scope が asset のときに使用。 |
| `currency` | string 任意 | 金額表示に使う ISO 通貨コード。既定はユーザーの基準通貨。 |
| `end_date` | string 任意 | CUSTOM 期間の終了日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean 任意 | 日次のドローダウンも返します。既定は false。 |
| `scope` | string 任意 | 既定は net_worth。asset は asset_id（未決済・決済済み可）、tag は tag_group_id（単一タグ指定時は tag_id も）が必要です。 net_worth · total_assets · asset · tag |
| `start_date` | string 任意 | CUSTOM 期間の開始日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 任意 | scope が tag のときに使用（list_tags から取得）。 |
| `tag_id` | string 任意 | scope が tag のときの単一タグ。グループ全体を対象にする場合は省略。 |

### 呼び出し例 · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

読み取り · Agent Access 有効・アプリロック解除時

対 USD および基準通貨の為替レートとソース情報を返します。日付指定時は保存済みレートを返します。

戻り値フィールド（該当分） · `units_per_usd` · `value_in_base_currency` · `base_currency`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `date` | string 任意 | 過去の日付。その日の日次レコードのレートを返します。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼び出し例 · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

読み取り · Agent Access 有効・アプリロック解除時

FIRE の前提条件、対象範囲、目標額、不労所得、達成見込みを返します。

戻り値フィールド（該当分） · `settings` · `counted_scope` · `counted` · `passive_income`

引数なし。

### 呼び出し例 · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

読み取り · Agent Access 有効・アプリロック解除時

報告通貨ベースの純資産、総資産、総負債、件数、および取得原価が記録された保有銘柄の含み損益を返します。

戻り値フィールド（該当分） · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `currency` | string 任意 | 金額表示に使う ISO 通貨コード。既定はユーザーの基準通貨。 |

### 呼び出し例 · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

読み取り · Agent Access 有効・アプリロック解除時

指定期間の開始・終了評価額、変動額、投資収益率を返します。履歴不足時は null になる場合があります。CUSTOM は両日付が必要です。

戻り値フィールド（該当分） · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `range` | string 必須 | 1W・1M・3M・6M・1Y は現在まで、MTD・YTD は月初・年初から、ALL は全期間、CUSTOM は start_date と end_date が必要です。 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string 任意 | scope が asset のときに使用。 |
| `currency` | string 任意 | 金額表示に使う ISO 通貨コード。既定はユーザーの基準通貨。 |
| `curve` | string 任意 | value（既定）は評価額推移、earnings は開始日からの累計損益推移を返します。 value · earnings |
| `end_date` | string 任意 | CUSTOM 期間の終了日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean 任意 | すべてのチャートデータ点も返します。既定は false。 |
| `scope` | string 任意 | 既定は net_worth。asset は asset_id（未決済・決済済み可）、tag は tag_group_id（単一タグ指定時は tag_id も）が必要です。 net_worth · total_assets · asset · tag |
| `start_date` | string 任意 | CUSTOM 期間の開始日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string 任意 | scope が tag のときに使用（list_tags から取得）。 |
| `tag_id` | string 任意 | scope が tag のときの単一タグ。グループ全体を対象にする場合は省略。 |

### 呼び出し例 · tools/call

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

読み取り · Agent Access 有効・アプリロック解除時

指定スナップショットの保有資産、負債、為替レート、価格ソース、完全性を返します。

戻り値フィールド（該当分） · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `currency` | string 任意 | 金額表示に使う ISO 通貨コード。既定はユーザーの基準通貨。 |
| `date` | string 任意 | 対象日。その日の日次レコードを使用します。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string 任意 | list_snapshot_records から取得したレコード。 |

### 呼び出し例 · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

読み取り · Agent Access 有効・アプリロック解除時

日付ごとの純資産・資産・負債の推移と元データ日数を返します。max_points でサンプリング数を制御します。

戻り値フィールド（該当分） · `currency` · `day_count` · `points`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `currency` | string 任意 | 金額表示に使う ISO 通貨コード。既定はユーザーの基準通貨。 |
| `end_date` | string 任意 | 終了日（当日含む）。既定は本日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer 任意 | 既定は 120。 maximum = 20000 / minimum = 2 |
| `start_date` | string 任意 | 開始日（当日含む）。既定は最古のレコード日。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼び出し例 · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

読み取り · Agent Access 有効・アプリロック解除時

報告通貨での負債合計と個別の負債レコードを返します。

戻り値フィールド（該当分） · `currency` · `total` · `liabilities`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `currency` | string 任意 | 金額表示に使う ISO 通貨コード。既定はユーザーの基準通貨。 |

### 呼び出し例 · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

読み取り · Agent Access 有効・アプリロック解除時

未決済の保有銘柄と現金の ID、原通貨、数量、評価額、原価、構成比、タグを返します。currency で報告通貨を指定します。

戻り値フィールド（該当分） · `currency` · `as_of` · `positions`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `category` | string 任意 | 指定カテゴリの保有資産のみ。custom は現金・定期預金・手動評価資産を含みます。 stock · bond · option · future · fund · crypto · custom |
| `currency` | string 任意 | 金額表示に使う ISO 通貨コード。既定はユーザーの基準通貨。 |

### 呼び出し例 · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

読み取り · Agent Access 有効・アプリロック解除時

スナップショット詳細取得や削除に使う日付付きレコード ID と作成元を返します。

戻り値フィールド（該当分） · `currency` · `records`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `end_date` | string 任意 | 終了日（YYYY-MM-DD）。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer 任意 | 既定は 100。 maximum = 500 / minimum = 1 |
| `start_date` | string 任意 | 開始日（YYYY-MM-DD）。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### 呼び出し例 · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

書き込み · 記録権限とプレビュー確認が必要

ポートフォリオの報告基準通貨の変更をプレビューします。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `currency` | string 必須 | ISO 4217 通貨コード（例: USD、JPY、CNY）。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

書き込み · 記録権限とプレビュー確認が必要

FIRE 前提条件の変更をプレビューします。年間支出は基準通貨、各種率は小数で指定します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `annual_contribution` | number | null 任意 | 基準通貨での年間追加投資額。null は過去 12 か月の外部純流入から自動算出。 minimum = 0 |
| `annual_spending` | number 任意 | 基準通貨での年間支出額。 exclusiveMinimum = 0 |
| `birth_year` | integer | null 任意 | plan_to_age と併用して目標年齢まで計画。両方 null の場合は取崩率のみで算出。 |
| `expected_return` | number 任意 | 予測計算専用の年利回り（小数）。 exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean 任意 | 今後 12 か月間の配当を不労所得に含めます。 |
| `include_interest` | boolean 任意 | 今後 12 か月間の定期預金利息を不労所得に含めます。 |
| `plan_to_age` | integer | null 任意 | 計画の目標年齢（現在年齢より先である必要あり）。 |
| `withdrawal_rate` | number 任意 | 取崩率（小数、0.04 は 4% ルール）。0.03・0.035・0.04 や任意の値を指定可。 exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## 関連ガイド

- [WorthTrail MCP ツールリファレンス](https://worthtrail.app/ja/mcp/tools/)
- [MCP でポートフォリオを確認し投資取引を記録](https://worthtrail.app/ja/mcp/)
- [リリース履歴](https://worthtrail.app/ja/changelog/)

[App Store でダウンロード](https://apps.apple.com/jp/app/id6777620163)

更新日 2026-12-12
