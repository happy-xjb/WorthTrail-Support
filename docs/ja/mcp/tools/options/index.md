[HTML](https://worthtrail.app/ja/mcp/tools/options/)

# オプション契約と決済

「オプション契約と決済」ツールの権限、入力引数、戻り値、呼び出し例。 v1.4.69 で検証済み。[共通の権限・応答・エラー・再試行ルール](https://worthtrail.app/ja/mcp/tools/#protocol)を確認してください。

## このページのツール

- [`add_option_position`](https://worthtrail.app/ja/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/ja/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/ja/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/ja/mcp/tools/options/#search_option_chain)

## `add_option_position`

書き込み · 記録権限とプレビュー確認が必要

検索結果または手動契約条件からロング/ショート建玉をプレビューします。asset_id を返します。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `premium` | number 必須 | 契約通貨での約定プレミアム（1 株あたり）。 minimum = 0 |
| `quantity` | integer 必須 | 0 以外の整数契約数。正はロング（買建）、負はショート（売建）。 |
| `cash_account_id` | string 任意 | 任意の同通貨現金口座。ロングは (数量×プレミアム×乗数+手数料) を支払い、ショートは (|数量|×プレミアム×乗数−手数料) を受け取ります。 |
| `currency` | string 任意 | 手動入力時の契約通貨 ISO コード。既定は USD。 |
| `current_price` | number 任意 | 手動・過去契約の現在 1 株あたり時価プレミアム（任意）。既定は premium。 minimum = 0 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `expiration` | string 任意 | 満期日 YYYY-MM-DD（result_id 省略時は必須）。過去履歴の補完では過去日も指定可。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number 任意 | 契約通貨での任意の建玉手数料。 minimum = 0 |
| `multiplier` | number 任意 | 手動入力時の契約乗数（1 契約あたり株数）。既定は 100。 exclusiveMinimum = 0 |
| `name` | string 任意 | 表示名の上書き（任意）。 maxLength = 100 |
| `notes` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `result_id` | string 任意 | 市場連動契約では search_option_chain の ID を指定。手動入力時は省略します。 |
| `side` | string 任意 | オプション種別: call または put（result_id 省略時は必須）。 call · put |
| `strike` | number 任意 | 1 株あたり権利行使価格（result_id 省略時は必須）。 exclusiveMinimum = 0 |
| `tags` | object 任意 | list_tags の名前または ID による {"タググループ": "タグ"} 形式の任意タグ。null で解除、省略グループは維持。未作成のグループ・タグは先に save_tag_group で作成します。 additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string 任意 | 原資産ティッカー（result_id 省略時は必須、例: AMD）。 maxLength = 30 / minLength = 1 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

権利割当・権利行使、原資産の受渡、任意の現金口座と連携した決済をプレビューします。原資産と契約方向を一致させてください。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得した未決済オプション建玉。 |
| `adjust_stock_cost_by_premium` | boolean 任意 | 株式取得時にオプションの純プレミアムを株式取得金額へ組み入れ（IBKR 方式）、オプション実現損益を 0 にします。既定は true。 |
| `cash_account_id` | string 任意 | 株式取得代金の支払いまたは売却代金の受取に使う同通貨の任意現金口座。 |
| `create_manual_underlying` | boolean 任意 | underlying_asset_id や underlying_result_id なしで株式を取得する際、true で手動評価株ポジションを作成します。既定は false。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `kind` | string 任意 | ショートは既定 assignment、ロングは既定 exercise。 assignment · exercise |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `stock_fee` | number 任意 | 株式受渡側の任意手数料。 minimum = 0 |
| `underlying_asset_id` | string 任意 | 原資産株式の既存保有ポジション。売却時は必須。買付時は underlying_asset_id、underlying_result_id、create_manual_underlying: true のいずれかを指定。 |
| `underlying_result_id` | string 任意 | 株式買付時に新規市場連動ポジションを作成するための search_assets 結果 ID（取引所・データソースを保持）。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

書き込み · 記録権限とプレビュー確認が必要

無価値で満期失効したオプションの決済をプレビューします（任意で手数料指定可）。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `asset_id` | string 必須 | list_positions から取得した未決済オプション建玉。 |
| `date` | string 任意 | 発生日時。ISO 8601（オフセットなしは端末ローカル時刻）または YYYY-MM-DD（当日正午）。既定は現在時刻、未来日時は不可。 |
| `fee` | number 任意 | 契約通貨での任意の満期・決済手数料。 minimum = 0 |
| `note` | string 任意 | WorthTrail に表示される任意のメモ。 maxLength = 500 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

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

読み取り · エージェントアクセス 有効・アプリロック解除時

原資産のオプション満期日と一致する契約を検索結果 ID 付きで返します。

戻り値フィールド（該当分） · `underlying` · `expirations` · `contracts`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `underlying` | string 必須 | 原資産ティッカー（例: AMD、KO、META、AAPL）。 maxLength = 30 / minLength = 1 |
| `expiration` | string 任意 | 任意の満期日（YYYY-MM-DD）。省略時は利用可能な満期日と直近チェーンを返します。 pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number 任意 | 権利行使価格の上限フィルタ（任意）。 minimum = 0 |
| `min_strike` | number 任意 | 権利行使価格の下限フィルタ（任意）。 minimum = 0 |
| `side` | string 任意 | call または put での絞り込み（任意）。 call · put |
| `source` | string 任意 | オプションデータソース。既定は yahooFinance。 yahooFinance · webull |

### 呼び出し例 · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## 関連ガイド

- [WorthTrail MCP ツールリファレンス](https://worthtrail.app/ja/mcp/tools/)
- [MCP でポートフォリオを確認し投資取引を記録](https://worthtrail.app/ja/mcp/)
- [リリース履歴](https://worthtrail.app/ja/changelog/)

[App Store でダウンロード](https://apps.apple.com/jp/app/id6777620163)

更新日 2026-12-12
