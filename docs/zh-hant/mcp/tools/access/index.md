[HTML](https://worthtrail.app/zh-hant/mcp/tools/access/)

# Agent 變更紀錄與備份

「Agent 變更紀錄與備份」工具的權限、輸入參數、結果與呼叫範例。 已依 v1.4.69 核對。請先閱讀[權限、回應、錯誤與重試規則](https://worthtrail.app/zh-hant/mcp/tools/#protocol)。

## 本頁工具

- [`get_backup_status`](https://worthtrail.app/zh-hant/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/zh-hant/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/zh-hant/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/zh-hant/mcp/tools/access/#upload_backup)

## `get_backup_status`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回 iCloud 可用性、備份時間、本機修改狀態，適用於手動備份檢查。

傳回欄位（依紀錄類型） · `icloud_account` · `icloud_available` · `changed_since_last_upload`

無輸入參數。

### 呼叫範例 · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

讀取 · 需開啟 Agent 存取並解鎖 App

傳回本裝置的 Agent 變更紀錄和能否撤銷的標誌。

傳回欄位（依紀錄類型） · `changes`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- |
| `limit` | integer 可選 | 預設 20。 maximum = 200 / minimum = 1 |

### 呼叫範例 · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

寫入 · 需開啟記錄權限並確認預覽

預覽撤銷一條仍可撤銷的變更。成功後不會為撤銷再建立一條可撤銷記錄。

傳回欄位（依紀錄類型） · `status` · `preview`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- |
| `change_id` | string 必填 | 從 list_agent_changes 獲取。 |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

寫入 · 需開啟記錄權限並確認預覽

預覽將本機組合備份到私人 iCloud，檢查可用性及較新的雲端備份。

傳回欄位（依紀錄類型） · `status` · `preview` · `change_id` · `can_undo`

| 參數 | 類型與必填狀態 | 含義、預設值與限制 |
| --- | --- | --- | --- | --- |
| `confirmation` | string 可選 | 本工具預覽傳回的確認碼。首次請求預覽時省略。 |

### 呼叫範例 · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## 延伸閱讀

- [MCP 工具參考](https://worthtrail.app/zh-hant/mcp/tools/)
- [用 AI 查詢資產並確認投資交易](https://worthtrail.app/zh-hant/mcp/)
- [投資記帳與 MCP 更新記錄](https://worthtrail.app/zh-hant/changelog/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-11
