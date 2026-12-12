[HTML](https://worthtrail.app/ja/mcp/)

Model Context Protocol · iPhone・iPad・Mac

# MCP でポートフォリオを確認し投資取引を記録

WorthTrail は Model Context Protocol（MCP）サーバーを内蔵しています。Claude Code や Codex から純資産・保有銘柄・損益を読み取り、記録権限を有効にすれば株式売買や投資信託の購入・解約、現金移動を 1〜100 件単位でプレビュー承認のうえ記録できます。
[WorthTrail をダウンロード](https://apps.apple.com/jp/app/id6777620163) [FAQ を読む](https://worthtrail.app/ja/faq/)

## 各処理の実行場所

自然言語の解釈や、対応形式のスクリーンショット・明細からの行抽出はクライアント側が行います。MCP が受け取るのは構造化された数値・日付・保有 ID のみです。Mac はループバック接続を受け付け、iPhone／iPad（1.4.65+）はエージェントアクセス画面を開いている間、同一の信頼できる Wi-Fi またはインターネット共有上の PC／Mac から接続できます。クラウドホスト型のリモートコネクタはこのローカルアドレスへ直接到達できません。

帳簿は端末に保存され、任意でプライベート iCloud 同期を利用できます。無料プランでも資産・現金・負債合計 10 項目まで MCP を利用可能です（iOS/iPadOS 17+、macOS 14+ 対応）。[ツールリファレンスを見る](https://worthtrail.app/ja/mcp/tools/)。

## 約定明細から帳簿記録までの流れ

- 株式購入：「6 月 2 日に $125 で 10 株買い増し、手数料 $1」。`list_positions` で対象銘柄と同一通貨の決済口座を特定し、`record_buy` を呼び出します。
- 投資信託の購入・解約：確定口数・基準価額・手数料・約定日・通貨を指定して既存保有に対し `record_buy` / `record_sell` を行います。
- 複数取引や過去の取引報告書：対応クライアントに日付順の表を抽出させ、既存履歴と突合のうえ `record_batch_transactions` へ送信します。
- プレビュー内容を確認して承認すると、クライアントがワンタイム確認コード付きで再送信します。記録後は `list_history`、`get_cost_basis`、`get_net_worth` で結果を確認できます。

## 接続仕様

| 項目 | 仕様 |
| --- | --- |
| トランスポート | Streamable HTTP — Mac：`127.0.0.1` ループバック限定／iPhone・iPad：ローカルネットワークセッション（信頼できる Wi-Fi またはインターネット共有のみ） |
| 既定エンドポイント | Mac：`http://127.0.0.1:47821/mcp` · iPhone・iPad：`http://<local-ip>:47821/mcp`（ポートは設定で 1024–65535 の範囲で変更可能） |
| 認証 | `Authorization: Bearer <token>`（トークンは Apple キーチェーンに保存され、いつでも再生成可能） |
| 稼働条件 | Mac：WorthTrail 起動中かつエージェントアクセス有効時 · iPhone・iPad：フォアグラウンド表示中のみ（バックグラウンド移行やロックで自動停止） |
| 料金 | 無料プランに標準付属（MCP に追加課金なし。新規資産追加には最大 10 項目の無料上限が適用） |

## 接続手順

WorthTrail の設定 → エージェントアクセスを開いて接続を有効にし、画面に表示されたアドレスを使います。下例は Mac 既定の `http://127.0.0.1:47821/mcp` を使用しています。iPhone／iPad の場合はエージェントアクセス画面を開いたまま、表示された URL に置き換えてください（同一の信頼できる Wi-Fi またはインターネット共有が必要）。`YOUR_KEYCHAIN_TOKEN` は表示された Bearer トークンへ置換してください。

### Claude Desktop

Claude Desktop で `npx` を実行できるよう Node.js をインストールしてください。Mac の `~/Library/Application Support/Claude/claude_desktop_config.json` または Windows の `%APPDATA%\Claude\claude_desktop_config.json` の `mcpServers` に `worthtrail` を追加し、Claude Desktop を再起動します。この例は PC 上で動作するサードパーティ製ブリッジ `mcp-remote` を使用します。クラウド型カスタムコネクタはこのローカルアドレスへ到達できません。

````
{
  "mcpServers": {
    "worthtrail": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote@0.18.1",
        "http://127.0.0.1:47821/mcp",
        "--transport",
        "http-only",
        "--allow-http",
        "--header",
        "Authorization:Bearer YOUR_KEYCHAIN_TOKEN"
      ]
    }
  }
}
````

### Claude Code

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp \
  --header "Authorization: Bearer YOUR_KEYCHAIN_TOKEN"
````

### Codex

`~/.codex/config.toml` · `%USERPROFILE%\.codex\config.toml`

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
http_headers = { Authorization = "Bearer YOUR_KEYCHAIN_TOKEN" }
````

## AI アシスタントができること

### 保有資産とパフォーマンスの読み取り

- 現在の純資産、総資産、負債、取得金額、前日比（`get_net_worth`）
- 株式・ETF・暗号資産・オプション・定期預金・手動資産の保有状況と負債一覧（`list_positions`、`list_liabilities`）
- 過去のスナップショットと日次保有内訳（`get_snapshots`、`get_snapshot_detail`）
- 期間パフォーマンス、資金加重リターン曲線、銘柄別の日次損益（`get_performance`、`get_daily_earnings`）
- 配当、積立計画、取引履歴、FIRE 達成試算

### 承認付きの取引記録

- 初期設定は無効—読み取りを有効にしても書き込みは自動で有効になりません。
- 2 段階確認：最初の呼び出しで人間が読めるプレビューと短期有効の確認コードを返します。承認後、クライアントがそのコードを添えて再送信した場合のみ適用されます。
- 売買・残高調整・資産・負債・計画の記録および取り消し（Undo）に対応し、設定内に変更ログを保持します。

## 試せる質問例

- 「現在の純資産合計と、今月のポートフォリオ増減を教えてください。」
- 「過去 90 日間で損益への寄与が最も大きかった銘柄はどれですか？」
- 「年間の予想配当と預金利息はいくらで、FIRE 生活費の何％をカバーできますか？」
- 「本日 AAPL を $225 で 10 株購入した記録をプレビュー表示し、承認するまで確定しないでください。」

## セキュリティ保護

4 つの安全ガードレール
| 既定でオフ | WorthTrail 内でエージェントアクセスをオンにするまで接続できません。 |
| キーチェーン Bearer トークン | WorthTrail に表示されるトークンが必要です。設定からいつでも再生成できます。 |
| 既定は読み取り専用 | 変更を提案させるには記録許可を別途有効にする必要があります。 |
| プレビューと確認コード | 変更プレビューを確認して承認した後、クライアントがワンタイムコード付きで同一リクエストを再送信します。 |

- ローカル限定のネットワーク境界：Mac では `127.0.0.1` のみを待ち受け、iPhone／iPad では厳格な `Host`・`Origin` 許可リスト付きでプライベート LAN のみを受け付け、画面を離れるかロックすると自動停止します。
- LAN 接続は HTTP 上で Bearer トークン認証を行います。必ず信頼できるプライベート Wi-Fi またはインターネット共有を使用してください。クライアントが受け取った結果は各クライアントの規約に従いモデル提供元へ送信される場合があります。
- アプリロック連動：WorthTrail がロックされている間はリクエストを拒否します。
- プロンプトインジェクション対策：ツール説明で銘柄名・タグ・メモを命令ではなく純粋なデータとして扱うよう明示しています。
- 即時失効：スイッチを切る、ポートを変える、またはキーチェーンのトークンをリセットすれば全クライアントを即座に切断できます。

## 関連ガイド

- [WorthTrail MCP ツールリファレンス](https://worthtrail.app/ja/mcp/tools/)
- [AI アシスタントで株式・投信の取引を記録する](https://worthtrail.app/ja/guides/ai-investment-tracker/)
- [過去の取引明細を 1 回の承認バッチで記録する](https://worthtrail.app/ja/guides/bulk-investment-transactions/)
- [Claude Code でポートフォリオを確認し取引を記録](https://worthtrail.app/ja/guides/claude-mcp-net-worth-tracker/)
- [Codex で株式・投資信託の取引を記録する](https://worthtrail.app/ja/guides/codex-investment-tracking/)
- [プライバシーポリシー](https://worthtrail.app/ja/privacy/)
- [リリース履歴](https://worthtrail.app/ja/changelog/)
- [セキュリティ保護](https://worthtrail.app/ja/mcp/#security)

更新日 2026-12-12
