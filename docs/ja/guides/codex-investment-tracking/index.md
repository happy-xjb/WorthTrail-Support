[HTML](https://worthtrail.app/ja/guides/codex-investment-tracking/)

# Codex で株式・投資信託の取引を記録する

ローカルの Codex クライアントは Streamable HTTP 経由で WorthTrail を読み取り、取引データを作成できます。Mac のループバックまたは iPhone／iPad のアクティブなプライベート LAN セッションに到達できる PC で設定します。

## PC で Codex を設定する

- WorthTrail でエージェントアクセスを開き、エンドポイントとトークンをコピーして Codex プロセスから参照できる環境変数 `WORTHTRAIL_MCP_TOKEN` に設定します。
- Codex のユーザー設定（`~/.codex/config.toml`）に以下を追加します。iPhone／iPad 接続時は localhost の代わりに端末表示のアドレスへ置き換えてください。
- ローカルの Codex セッションを開き `codex mcp list` を確認したうえで、記録前に保有銘柄と通貨一覧を取得します。

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## 投資信託の解約をプレビューする

「証券 B タグのファンドに対して、50 口・単価 1.20・手数料 0.50 の解約プレビューを作成して」と指示すると、Codex が該当 ID で `record_sell` を呼び出します。約定日と残存口数を確認し、記録許可がオンの状態で承認後、登録結果を照会します。

ローカル明細ファイルを渡す場合は対象ファイルのみアクセスを許可し、曖昧な行は書き込み前に下書き確認してください。[Codex MCP 設定ドキュメント](https://developers.openai.com/codex/mcp/)。

## よくある質問

### Codex を接続すると証券口座での売買権限まで渡されますか？

いいえ。照会および記録許可オン時の WorthTrail 帳簿更新のみで、証券会社の発注認証情報は保持していません。

### 承認した呼び出しが期限切れになった場合は？

現在のセッションとトークンを確認し、新しいプレビューを取得して内容を確認したうえで同一引数＋新コードで送信してください。

ネイティブ一括取引は Mac 版 1.4.64、iPhone／iPad の LAN セッションは 1.4.65 で追加されました。仕様確認対象：1.4.69。

## 関連ガイド

- [MCP でポートフォリオを確認し投資取引を記録](https://worthtrail.app/ja/mcp/)
- [AI アシスタントで株式・投信の取引を記録する](https://worthtrail.app/ja/guides/ai-investment-tracker/)
- [過去の取引明細を 1 回の承認バッチで記録する](https://worthtrail.app/ja/guides/bulk-investment-transactions/)
- [投資取引と現金明細](https://worthtrail.app/ja/mcp/tools/transactions/)

[App Store でダウンロード](https://apps.apple.com/jp/app/id6777620163)

更新日 2026-12-12
