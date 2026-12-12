[HTML](https://worthtrail.app/ja/guides/claude-mcp-net-worth-tracker/)

# Claude Code でポートフォリオを確認し取引を記録

WorthTrail を起動している Mac 上、または iPhone／iPad と同じ信頼できる Wi-Fi・インターネット共有上の PC／Mac から Claude Code を接続できます。まずは「総資産と負債は？」のような読み取りから始め、取引入力が必要なときだけ記録権限を有効にします。

## ターミナルから接続する

- Mac ではエージェントアクセスを開きます。iPhone／iPad ではセッションを開始し、ローカルネットワーク権限を許可したうえで信頼できる Wi-Fi 上で画面を開いたままにします。
- WorthTrail に表示される URL とトークンを使い、下のコマンドでユーザー単位の MCP サーバーを登録します（LAN 接続時は表示 URL に置換）。
- Claude Code で `/mcp` を開いて接続を確認し、書き込みを許可する前に `get_net_worth` と `list_positions` を試します。

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## 初回読み取りから承認付き記録へ

「取得金額が登録されている投資信託はどれ？」と確認したあと、「エージェントによる変更記録を許可」をオンにして「このファンドを単価 8.50 で 12 口追加購入するプレビューを作って」と依頼します。銘柄・日付・単価・現金口座を確認して承認すると、Claude が確認コード付きで確定します。

## Claude Desktop とリモートコネクタの違い

上のコマンドは Claude Code 用です。Anthropic のリモートカスタムコネクタはクラウドから接続するため、端末ローカルの HTTP エンドポイントへは直接到達できません。ローカル到達可能なクライアントランタイムを使用しているか確認してください。[Claude Code MCP ドキュメント](https://code.claude.com/docs/en/mcp) · [Anthropic コネクタ要件](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)。

## よくある質問

### iPhone にアドレスが表示されているのに Claude から接続できません

表示されている LAN アドレスとポートを使い、エージェントアクセス画面を開いたまま最新のトークンを指定しているか確認してください。PC 上の 127.0.0.1 はその PC 自身を指します。

ネイティブ一括取引は Mac 版 1.4.64、iPhone／iPad の LAN セッションは 1.4.65 で追加されました。仕様確認対象：1.4.69。

## 関連ガイド

- [MCP でポートフォリオを確認し投資取引を記録](https://worthtrail.app/ja/mcp/)
- [過去の取引明細を 1 回の承認バッチで記録する](https://worthtrail.app/ja/guides/bulk-investment-transactions/)
- [Codex で株式・投資信託の取引を記録する](https://worthtrail.app/ja/guides/codex-investment-tracking/)
- [投資取引と現金明細](https://worthtrail.app/ja/mcp/tools/transactions/)

[App Store でダウンロード](https://apps.apple.com/jp/app/id6777620163)

更新日 2026-12-12
