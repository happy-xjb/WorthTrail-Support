[HTML](https://worthtrail.app/zh-hant/guides/claude-mcp-net-worth-tracker/)

# 用 Claude Code 查詢資產並記一筆交易

在能連線 WorthTrail 的電腦上執行 Claude Code。先問「我的總資產和負債各是多少」，確認讀到了自己的帳本，再按需開啟記錄變動。

## 在電腦上建立連線

- Mac 開啟「Agent 存取」。iPhone 或 iPad 先允許本機網路權限，開啟前臺會話，停留在該頁面，並與電腦連到同一可信 Wi-Fi 或個人熱點。
- 從設定頁複製端點和權杖。下面是 Mac 預設地址的示例。連線手機時改為手機上顯示的完整網址，權杖替換為自己的值。
- 在 Claude Code 裡用 `/mcp` 檢查連線。先請它呼叫 `get_net_worth` 和 `list_positions`。

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## 從查詢到確認

先問「我的哪些基金有成本記錄？」隨後開啟「允許 Agent 記錄變動」，讓它「給這筆持倉按每份 8.50 的成交價增加 12 份，先給我看預覽」。核對持倉、成交日期、幣別和現金帳戶。你同意後，Claude 用相同參數和確認碼提交，再查該持倉的流水。

## Claude Desktop 與遠端連接器

上述終端命令配置 Claude Code。Claude Desktop 聊天中的遠端自定義連接器由 Anthropic 雲端發起連線，無法直接存取你的迴環或私網地址。請選能從本機存取端點的用戶端執行方式。[Claude Code MCP 文件](https://code.claude.com/docs/en/mcp) · [Anthropic 連接器要求](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)。

## 常見問題

### 手機顯示了網址，為什麼還是連不上？

使用頁面顯示的區域網地址和埠，保持前臺會話，並確認權杖仍有效。在電腦上填 127.0.0.1 只會連到電腦自身。

Mac 從 1.4.64 起支援原生交易批次，iPhone 和 iPad 從 1.4.65 起支援區域網連線。規則按 1.4.69 核對。

## 延伸閱讀

- [用 AI 查詢資產並確認投資交易](https://worthtrail.app/zh-hant/mcp/)
- [把歷史交割單整理成一批投資交易](https://worthtrail.app/zh-hant/guides/bulk-investment-transactions/)
- [用 Codex 核對持倉、輸入股票基金交易](https://worthtrail.app/zh-hant/guides/codex-investment-tracking/)
- [投資交易與現金明細](https://worthtrail.app/zh-hant/mcp/tools/transactions/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-11
