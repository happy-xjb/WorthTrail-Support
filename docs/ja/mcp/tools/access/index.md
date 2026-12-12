[HTML](https://worthtrail.app/ja/mcp/tools/access/)

# Agent 変更履歴とバックアップ

「Agent 変更履歴とバックアップ」ツールの権限、入力引数、戻り値、呼び出し例。 v1.4.69 で検証済み。[共通の権限・応答・エラー・再試行ルール](https://worthtrail.app/ja/mcp/tools/#protocol)を確認してください。

## このページのツール

- [`get_backup_status`](https://worthtrail.app/ja/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/ja/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/ja/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/ja/mcp/tools/access/#upload_backup)

## `get_backup_status`

読み取り · Agent Access 有効・アプリロック解除時

明示的バックアップ用の iCloud 利用可否、バックアップ日時、ローカル変更状態を返します。

戻り値フィールド（該当分） · `icloud_account` · `icloud_available` · `changed_since_last_upload`

引数なし。

### 呼び出し例 · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

読み取り · Agent Access 有効・アプリロック解除時

最近のローカル Agent 変更履歴と取消可否を返します。

戻り値フィールド（該当分） · `changes`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `limit` | integer 任意 | 既定は 20。 maximum = 200 / minimum = 1 |

### 呼び出し例 · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

書き込み · 記録権限とプレビュー確認が必要

取消可能な変更の取り消しをプレビューします。取消操作自体は新たな取消可能ログを作成しません。

戻り値フィールド（該当分） · `status` · `preview`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `change_id` | string 必須 | list_agent_changes から取得。 |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

書き込み · 記録権限とプレビュー確認が必要

プライベート iCloud データベースへのバックアップ送信をプレビューします。新しいクラウドバックアップがある場合は送信が阻止されることがあります。

戻り値フィールド（該当分） · `status` · `preview` · `change_id` · `can_undo`

| 引数 | 型と必須区分 | 意味・既定値・制約 |
| --- | --- | --- |
| `confirmation` | string 任意 | 本ツールのプレビューで返された確認コード。プレビュー取得時は省略します。 |

### 呼び出し例 · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## 関連ガイド

- [WorthTrail MCP ツールリファレンス](https://worthtrail.app/ja/mcp/tools/)
- [MCP でポートフォリオを確認し投資取引を記録](https://worthtrail.app/ja/mcp/)
- [リリース履歴](https://worthtrail.app/ja/changelog/)

[App Store でダウンロード](https://apps.apple.com/jp/app/id6777620163)

更新日 2026-12-12
