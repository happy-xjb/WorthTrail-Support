[HTML](https://worthtrail.app/ja/mcp/tools/)

# WorthTrail MCP ツールリファレンス

本リファレンスは WorthTrail 1.4.69 の `tools/list` カタログに基づいています。目的のツールを探し、ご自身のポートフォリオ ID を使って呼び出しを構成してください。

## 目的別ツール一覧

- [資産・損益・履歴スナップショット](https://worthtrail.app/ja/mcp/tools/portfolio/) (19) [`create_snapshot`](https://worthtrail.app/ja/mcp/tools/portfolio/#create_snapshot), [`delete_snapshots`](https://worthtrail.app/ja/mcp/tools/portfolio/#delete_snapshots), [`get_allocation`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_allocation), [`get_asset_history`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_asset_history), [`get_cost_basis`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_cost_basis), [`get_daily_earnings`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_daily_earnings), [`get_data_status`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_data_status), [`get_drawdown`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_drawdown), [`get_exchange_rates`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_exchange_rates), [`get_fire`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_fire), [`get_net_worth`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_net_worth), [`get_performance`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_performance), [`get_snapshot_detail`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_snapshot_detail), [`get_snapshots`](https://worthtrail.app/ja/mcp/tools/portfolio/#get_snapshots), [`list_liabilities`](https://worthtrail.app/ja/mcp/tools/portfolio/#list_liabilities), [`list_positions`](https://worthtrail.app/ja/mcp/tools/portfolio/#list_positions), [`list_snapshot_records`](https://worthtrail.app/ja/mcp/tools/portfolio/#list_snapshot_records), [`set_base_currency`](https://worthtrail.app/ja/mcp/tools/portfolio/#set_base_currency), [`update_fire_settings`](https://worthtrail.app/ja/mcp/tools/portfolio/#update_fire_settings)
- [投資取引と現金明細](https://worthtrail.app/ja/mcp/tools/transactions/) (15) [`correct_holding`](https://worthtrail.app/ja/mcp/tools/transactions/#correct_holding), [`delete_transaction`](https://worthtrail.app/ja/mcp/tools/transactions/#delete_transaction), [`list_history`](https://worthtrail.app/ja/mcp/tools/transactions/#list_history), [`list_transactions`](https://worthtrail.app/ja/mcp/tools/transactions/#list_transactions), [`record_batch_transactions`](https://worthtrail.app/ja/mcp/tools/transactions/#record_batch_transactions), [`record_buy`](https://worthtrail.app/ja/mcp/tools/transactions/#record_buy), [`record_cash_change`](https://worthtrail.app/ja/mcp/tools/transactions/#record_cash_change), [`record_cash_fee`](https://worthtrail.app/ja/mcp/tools/transactions/#record_cash_fee), [`record_cash_interest`](https://worthtrail.app/ja/mcp/tools/transactions/#record_cash_interest), [`record_cash_transfer`](https://worthtrail.app/ja/mcp/tools/transactions/#record_cash_transfer), [`record_corporate_action`](https://worthtrail.app/ja/mcp/tools/transactions/#record_corporate_action), [`record_sell`](https://worthtrail.app/ja/mcp/tools/transactions/#record_sell), [`record_unit_yield`](https://worthtrail.app/ja/mcp/tools/transactions/#record_unit_yield), [`update_cash_transaction`](https://worthtrail.app/ja/mcp/tools/transactions/#update_cash_transaction), [`update_transaction`](https://worthtrail.app/ja/mcp/tools/transactions/#update_transaction)
- [保有資産・現金口座・タグ](https://worthtrail.app/ja/mcp/tools/assets/) (17) [`add_cash_account`](https://worthtrail.app/ja/mcp/tools/assets/#add_cash_account), [`add_manual_asset`](https://worthtrail.app/ja/mcp/tools/assets/#add_manual_asset), [`add_market_asset`](https://worthtrail.app/ja/mcp/tools/assets/#add_market_asset), [`add_market_assets`](https://worthtrail.app/ja/mcp/tools/assets/#add_market_assets), [`close_position`](https://worthtrail.app/ja/mcp/tools/assets/#close_position), [`delete_asset`](https://worthtrail.app/ja/mcp/tools/assets/#delete_asset), [`delete_asset_price`](https://worthtrail.app/ja/mcp/tools/assets/#delete_asset_price), [`delete_tag_group`](https://worthtrail.app/ja/mcp/tools/assets/#delete_tag_group), [`list_asset_prices`](https://worthtrail.app/ja/mcp/tools/assets/#list_asset_prices), [`list_closed_positions`](https://worthtrail.app/ja/mcp/tools/assets/#list_closed_positions), [`list_deleted_records`](https://worthtrail.app/ja/mcp/tools/assets/#list_deleted_records), [`list_tags`](https://worthtrail.app/ja/mcp/tools/assets/#list_tags), [`record_asset_price`](https://worthtrail.app/ja/mcp/tools/assets/#record_asset_price), [`save_tag_group`](https://worthtrail.app/ja/mcp/tools/assets/#save_tag_group), [`search_assets`](https://worthtrail.app/ja/mcp/tools/assets/#search_assets), [`update_asset`](https://worthtrail.app/ja/mcp/tools/assets/#update_asset), [`update_closing_record`](https://worthtrail.app/ja/mcp/tools/assets/#update_closing_record)
- [配当と明細照合](https://worthtrail.app/ja/mcp/tools/income/) (12) [`get_dividend_forecast`](https://worthtrail.app/ja/mcp/tools/income/#get_dividend_forecast), [`get_dividend_settings`](https://worthtrail.app/ja/mcp/tools/income/#get_dividend_settings), [`get_reconciliation`](https://worthtrail.app/ja/mcp/tools/income/#get_reconciliation), [`list_dividend_events`](https://worthtrail.app/ja/mcp/tools/income/#list_dividend_events), [`list_dividends`](https://worthtrail.app/ja/mcp/tools/income/#list_dividends), [`record_reconciliation`](https://worthtrail.app/ja/mcp/tools/income/#record_reconciliation), [`record_statement_dividend`](https://worthtrail.app/ja/mcp/tools/income/#record_statement_dividend), [`set_dividend_basis_tag_group`](https://worthtrail.app/ja/mcp/tools/income/#set_dividend_basis_tag_group), [`set_dividend_ignored`](https://worthtrail.app/ja/mcp/tools/income/#set_dividend_ignored), [`update_dividend_default`](https://worthtrail.app/ja/mcp/tools/income/#update_dividend_default), [`update_dividend_record`](https://worthtrail.app/ja/mcp/tools/income/#update_dividend_record), [`update_dividend_setting`](https://worthtrail.app/ja/mcp/tools/income/#update_dividend_setting)
- [負債・定期預金・積立プラン](https://worthtrail.app/ja/mcp/tools/plans/) (16) [`add_liability`](https://worthtrail.app/ja/mcp/tools/plans/#add_liability), [`delete_liability`](https://worthtrail.app/ja/mcp/tools/plans/#delete_liability), [`list_liability_transactions`](https://worthtrail.app/ja/mcp/tools/plans/#list_liability_transactions), [`list_plan_occurrences`](https://worthtrail.app/ja/mcp/tools/plans/#list_plan_occurrences), [`list_recurring_plans`](https://worthtrail.app/ja/mcp/tools/plans/#list_recurring_plans), [`list_term_deposit_events`](https://worthtrail.app/ja/mcp/tools/plans/#list_term_deposit_events), [`list_term_deposits`](https://worthtrail.app/ja/mcp/tools/plans/#list_term_deposits), [`open_term_deposit`](https://worthtrail.app/ja/mcp/tools/plans/#open_term_deposit), [`record_liability_increase`](https://worthtrail.app/ja/mcp/tools/plans/#record_liability_increase), [`record_liability_repayment`](https://worthtrail.app/ja/mcp/tools/plans/#record_liability_repayment), [`save_investment_plan`](https://worthtrail.app/ja/mcp/tools/plans/#save_investment_plan), [`save_repayment_plan`](https://worthtrail.app/ja/mcp/tools/plans/#save_repayment_plan), [`set_liability_balance`](https://worthtrail.app/ja/mcp/tools/plans/#set_liability_balance), [`set_plan_state`](https://worthtrail.app/ja/mcp/tools/plans/#set_plan_state), [`settle_term_deposit`](https://worthtrail.app/ja/mcp/tools/plans/#settle_term_deposit), [`update_liability`](https://worthtrail.app/ja/mcp/tools/plans/#update_liability)
- [オプション契約と決済](https://worthtrail.app/ja/mcp/tools/options/) (4) [`add_option_position`](https://worthtrail.app/ja/mcp/tools/options/#add_option_position), [`record_option_assignment`](https://worthtrail.app/ja/mcp/tools/options/#record_option_assignment), [`record_option_expiration`](https://worthtrail.app/ja/mcp/tools/options/#record_option_expiration), [`search_option_chain`](https://worthtrail.app/ja/mcp/tools/options/#search_option_chain)
- [Agent 変更履歴とバックアップ](https://worthtrail.app/ja/mcp/tools/access/) (4) [`get_backup_status`](https://worthtrail.app/ja/mcp/tools/access/#get_backup_status), [`list_agent_changes`](https://worthtrail.app/ja/mcp/tools/access/#list_agent_changes), [`undo_agent_change`](https://worthtrail.app/ja/mcp/tools/access/#undo_agent_change), [`upload_backup`](https://worthtrail.app/ja/mcp/tools/access/#upload_backup)

## 接続・権限・レスポンス形式

エージェントアクセスを有効にし、WorthTrail のロックを解除して帳簿読み込み完了後に Mac ループバックまたはアクティブな iPhone／iPad LAN エンドポイントへ認証付きリクエストを送信します。`/mcp` への各 POST には最新の Bearer トークンが必要で、書き込みには「エージェントによる変更記録を許可」も必要です。無料枠は資産・現金・負債合計 10 項目までですが、既存保有への取引追加は項目数を消費しません。

各ツールの例は JSON-RPC `tools/call` の `params` を示します。成功した読み取りは `result.structuredContent` に JSON、`content` にテキスト表現を返します。ページング対応ツールは `next_offset` が null になるまで次オフセットを渡します。

書き込みプレビューは `status: needs_confirmation`、`preview`、`confirmation`、`expires_in_seconds` を返します。確認コードの有効時間は既定 10 分（2・5・10・30・60 分を選択可能）です。承認後に同一ツール・同一引数とコードを再送信すると `status: recorded`、`change_id`、`can_undo` を返します。

無効なトークンは HTTP 401、拒否された Origin/Host は 403、引数エラーやロック中は `result.isError`、未定義ツール名は JSON-RPC −32602 となります。HTTP リクエスト本文の上限は 1 MiB（超過時は 413）です。

## 日付・通貨・引数の規約

金額・単価・数量・手数料には JSON 数値を使用し、通貨は対応 ISO コードを指定します。集計の既定は基準通貨、売買は保有通貨に従い、任意の現金口座と連携した決済には同一通貨の現金口座が必要です。取引日時はオフセット付き ISO 8601 を推奨し、`YYYY-MM-DD` のみの場合は現地正午として扱われます。割合は小数（0.05 = 5%）で指定します。

各パラメータ表には必須／任意、ネスト型、制約を記載しています。端末側では `initialize` が `serverInfo.version` を返します。[入力スキーマとアノテーション（schema.json）をダウンロード](https://worthtrail.app/mcp/tools/schema.json)。

共通の currency フィールドは一部ハンドラで特化されています。`search_assets` では省略時に通貨制限なしで検索し、明細配当は既定で保有銘柄の通貨を使用します。

## 取引バッチ・失敗時挙動・再試行

`record_batch_transactions` は 1〜100 個のオブジェクトを受け付けます。対応タイプは `buy`、`sell`、`cash_change`、`cash_interest`、`cash_fee`、`cash_transfer` です。不正行がある場合は `validation_failed` と 0 始まりの行インデックスを返し、確認コードは発行されません。確定中にエラーが発生した場合は直前のポートフォリオ状態へロールバックされます。成功したバッチは 1 単位で取り消し可能です。

通常の売買やバッチには汎用的な重複排除キーがないため、タイムアウト等で応答を失った場合は再送信前に変更ログと取引履歴を確認してください。一方、明細配当と突合ツールは `reference` および `batch_id` による再試行判定を備えており、一致する再送には `already_recorded` と `operation_id` を返します。`add_market_assets` は最大 50 件の一括追加に対応します。

## 購入 1 件のプレビューから確定まで

サンプル UUID を取引日より前に開始された実保有 ID に置き換え、まずプレビューリクエストを送ります。

````
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "record_buy",
    "arguments": {
      "asset_id": "00000000-0000-4000-8000-000000000001",
      "quantity": 10,
      "price": 125,
      "fee": 1,
      "date": "2026-06-02T10:30:00-04:00"
    }
  }
}
````

`structuredContent.preview` で数量・単価・手数料・日時を確認し、承認後に `CODE_FROM_PREVIEW` を有効な確認コードへ置換して同一引数で再送信します。

````
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "record_buy",
    "arguments": {
      "asset_id": "00000000-0000-4000-8000-000000000001",
      "quantity": 10,
      "price": 125,
      "fee": 1,
      "date": "2026-06-02T10:30:00-04:00",
      "confirmation": "CODE_FROM_PREVIEW"
    }
  }
}
````

成功後は `status` と `change_id` を確認し、同じ `asset_id` で `list_transactions` を呼んで反映を確認します。バッチ登録でも `items` 配列の順序を含め同じ 2 段階手順が適用されます。

## 対応通貨コード

AED · AFN · ALL · AMD · AOA · ARS · AUD · AZN · BAM · BBD · BDT · BHD · BMD · BND · BOB · BRL · BSD · BTN · BWP · BYN · BZD · CAD · CDF · CHF · CLP · CNY · COP · CRC · CVE · CZK · DKK · DOP · DZD · EGP · EUR · FJD · GBP · GEL · GHS · GMD · GTQ · GYD · HKD · HNL · HUF · IDR · ILS · INR · IQD · ISK · JMD · JOD · JPY · KES · KGS · KHR · KRW · KWD · KYD · KZT · LAK · LBP · LKR · LRD · LYD · MAD · MDL · MGA · MKD · MMK · MNT · MOP · MRU · MUR · MVR · MWK · MXN · MYR · MZN · NAD · NGN · NIO · NOK · NPR · NZD · OMR · PAB · PEN · PGK · PHP · PKR · PLN · PYG · QAR · RON · RSD · RUB · RWF · SAR · SBD · SCR · SEK · SGD · SLE · SRD · STN · SZL · THB · TJS · TMT · TND · TOP · TRY · TTD · TWD · TZS · UAH · UGX · USD · UYU · UZS · VES · VND · VUV · XAF · XCD · XOF · YER · ZAR · ZMW · ZWG

## 関連ガイド

- [MCP でポートフォリオを確認し投資取引を記録](https://worthtrail.app/ja/mcp/)
- [過去の取引明細を 1 回の承認バッチで記録する](https://worthtrail.app/ja/guides/bulk-investment-transactions/)
- [リリース履歴](https://worthtrail.app/ja/changelog/)

[App Store でダウンロード](https://apps.apple.com/jp/app/id6777620163)

更新日 2026-12-12
