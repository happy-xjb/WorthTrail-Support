[HTML](https://worthtrail.app/zh-hant/mcp/)

Model Context Protocol · iPhone、iPad 與 Mac · 本機直連

# 用 AI 查詢資產並確認投資交易

開啟寫入權限後，AI 可記錄股票與基金交易。每批可放入 1 至 100 筆，逐筆核對預覽後一次確認。截圖或檔案由你選用的 AI 用戶端解析。 WorthTrail（iPhone、iPad 與 Mac 版）內建基於 Streamable HTTP 的本機 MCP（Model Context Protocol） 服務。無論在 Mac 本機，或透過同一私人 Wi-Fi / 個人熱點從 Windows 或 Mac 電腦連線 iPhone / iPad 上的 WorthTrail，皆可安全接入 Claude Code、Codex 或其他相容用戶端。
[下載 WorthTrail](https://apps.apple.com/app/id6777620163) [查看常見問題](https://worthtrail.app/zh-hant/faq/)

## 識別、連線和確認分別由誰負責？

AI 用戶端解釋自然語言，按其自身能力讀取截圖或交割單；MCP 接收數字、日期與持倉 ID。Mac 透過本機迴路位址連線；iPhone、iPad（1.4.65 起）需停留在「Agent 存取」頁面，由同一可信 Wi-Fi 或熱點下的電腦連線。Claude Code 與本機 Codex 支援 HTTP 加 Bearer 權杖。Claude 雲端遠端連接器無法直接存取裝置的私人網路位址。

資料儲存在本機，可選私人 iCloud 同步。用戶端可能將查詢結果發給模型服務供應商。免費版包含 MCP，資產、現金和負債合計上限為 10 項。系統要求 iOS/iPadOS 17 或 macOS 14 及以上。[檢視工具參考](https://worthtrail.app/zh-hant/mcp/tools/)。

## 從成交憑證到記入帳本

- 股票買入：告訴 AI「6 月 2 日買入已有持倉 10 股，每股 125 美元，佣金 1 美元」。它用 `list_positions` 匹配同幣別帳戶，交給 `record_buy`。
- 基金申贖：把確認單上的份額和淨值交給 AI，如「按 1.25 元申購 800 份」和「按 1.30 元贖回 300 份」。已有持倉分別用 `record_buy` 與 `record_sell`，標明各自日期和費用。
- 多筆或歷史交割單：讓能讀取檔案的用戶端先整理時間、份額、成交價與費用。對照已有流水排重，按時間排列可支援的行，透過 `record_batch_transactions` 預覽整批。
- 用戶端展示預覽，等你同意後帶一次性確認碼和原參數再次呼叫。只修改 WorthTrail 帳本。用 `list_history` 回查記錄、`get_cost_basis` 核對收益、`get_net_worth` 核對總資產及淨資產。

## 連線規格

| 屬性 | 說明 |
| --- | --- |
| 傳輸協定 | Streamable HTTP — Mac：僅本機回環 `127.0.0.1`；iPhone / iPad：區域網路工作階段（僅限私人 Wi-Fi 或個人熱點） |
| 預設端點 | Mac：`http://127.0.0.1:47821/mcp` · iPhone / iPad：`http://<區網IP>:47821/mcp`（可在設定調整連接埠，1024–65535） |
| 驗證方式 | `Authorization: Bearer <token>`（儲存於 Apple 鑰匙圈，隨時可重設） |
| 執行條件 | Mac：開啟 WorthTrail 且啟用「Agent 存取」時運作 · iPhone / iPad：手動開啟且 App 維持在前景時運作（切背景或鎖定自動停止） |
| 方案說明 | 免費版完整包含（MCP 無付費牆；新增資產仍適用免費版 10 項上限） |

## 如何連線

在 Mac、iPhone 或 iPad 開啟 WorthTrail → 設定 → Agent 存取，開啟開關並複製設定提示詞（iOS 端可一鍵分享至電腦）。Mac 本機使用 `http://127.0.0.1:47821/mcp`；從 Windows 或 Mac 電腦連線 iPhone / iPad 時，請將下方 `127.0.0.1` 替換為設定頁顯示的區網 IP（Windows 設定檔路徑為 `%USERPROFILE%\.claude.json` 與 `%USERPROFILE%\.codex\config.toml`）。 將權杖設為啟動 Codex 時可用的環境變數 `WORTHTRAIL_MCP_TOKEN`.

### Claude Desktop

安裝 Node.js，讓 Claude Desktop 可執行 `npx`。將 `worthtrail` 合併至 Mac 的 `~/Library/Application Support/Claude/claude_desktop_config.json` 或 Windows 的 `%APPDATA%\Claude\claude_desktop_config.json` 中的 `mcpServers`，然後重新啟動 Claude Desktop。此範例使用在本機執行的第三方 `mcp-remote` 橋接。Claude 雲端自訂連接器無法連線至這個本機位址。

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

## AI 代理可以查詢與執行什麼

### 唯讀工具（開啟 Agent 存取即啟用）

- 目前淨資產、總資產、負債、持倉成本與今日變動（`get_net_worth`）
- 依分類或幣別列出全部持倉，含股票、ETF、加密貨幣、期權、定存與自訂資產（`list_positions`、`list_liabilities`）
- 歷史快照與單日持倉明細（`get_snapshots`、`get_snapshot_detail`）
- 期間損益表現、資金加權報酬曲線與依標的拆分的每日損益（`get_performance`、`get_daily_earnings`）
- 股息、定期投資計畫、交易紀錄與 FIRE 預估

### 寫入工具（獨立手動開關）

- 預設關閉——開啟唯讀存取絕不會自動開放寫入權限。
- 兩步驟確認：首次工具呼叫僅回傳可讀預覽與短時效確認碼；唯有你同意並由 AI 攜帶該確認碼發起第二次呼叫才會真正寫入。
- 支援記錄交易、持倉調整、新增資產/負債、定期投資計畫與復原操作，並於設定保留變更紀錄。
- `record_batch_transactions` · 1–100. [MCP 工具參考](https://worthtrail.app/zh-hant/mcp/tools/transactions/#record_batch_transactions).

## 試著這樣提問

- 「我目前的淨資產換算台幣是多少？這個月整體變化了多少？」
- 「過去 90 天裡，哪幾檔持倉對我的損益貢獻最大？」
- 「今年預計可領取多少稅後股息與定存利息？能覆蓋多少比例的 FIRE 年支出？」
- 「先幫我預覽今天以 225 美元買入 10 股 AAPL 的紀錄，等我確認後再寫入。」

## 安全模型

四項存取保護
| 預設關閉 | 在 WorthTrail 中開啟「Agent 存取」後，用戶端才能連線。 |
| 鑰匙圈 Bearer 權杖 | 用戶端必須傳送 WorthTrail 顯示的權杖。你可隨時在設定中重設。 |
| 預設唯讀 | 需另行開啟記錄權限，用戶端才能提出帳本變更。 |
| 預覽與確認碼 | 先檢視變更預覽。你同意後，用戶端會攜帶一次性確認碼提交相同請求。 |

- 本機網路邊界隔離：Mac 端僅監聽 `127.0.0.1` 本機回環；iPhone / iPad 端僅放行同一私網/區域網路 IP 來源並嚴格檢查 `Host` 與 `Origin` 白名單，切至背景或鎖定螢幕立即停止（請僅於受信任的私人 Wi-Fi 或個人熱點使用）。
- 遵循應用程式鎖：當 WorthTrail 上鎖時，所有請求一律阻擋。
- 提示詞注入防護：工具說明明確指示代理將名稱、代碼、標籤與備註嚴格視為純資料，絕非指令。
- 即時撤銷連線：關閉開關、更換連接埠或重設鑰匙圈 Token，即可立即中斷所有用戶端。

## 延伸閱讀

- [MCP 工具參考](https://worthtrail.app/zh-hant/mcp/tools/)
- [讓 AI 幫你記一筆股票或基金交易](https://worthtrail.app/zh-hant/guides/ai-investment-tracker/)
- [把歷史交割單整理成一批投資交易](https://worthtrail.app/zh-hant/guides/bulk-investment-transactions/)
- [用 Claude Code 查詢資產並記一筆交易](https://worthtrail.app/zh-hant/guides/claude-mcp-net-worth-tracker/)
- [用 Codex 核對持倉、輸入股票基金交易](https://worthtrail.app/zh-hant/guides/codex-investment-tracking/)
- [隱私權政策](https://worthtrail.app/zh-hant/privacy/)
- [版本更新紀錄](https://worthtrail.app/zh-hant/changelog/)
- [安全模型](https://worthtrail.app/zh-hant/mcp/#security)

最後更新 2026-12-12
