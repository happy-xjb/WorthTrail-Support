[HTML](https://worthtrail.app/zh-hant/guides/codex-investment-tracking/)

# 用 Codex 核對持倉、輸入股票基金交易

在本機執行的 Codex 可以透過 Streamable HTTP 查詢 WorthTrail，也可以在授權後記錄交易。電腦需要能存取本機 Mac 的迴路位址，或 iPhone、iPad 正在執行的區域網會話。

## 配置本機 Codex

- 開啟 WorthTrail 的「Agent 存取」，複製端點，把權杖放入啟動 Codex 時可讀取的環境變數 `WORTHTRAIL_MCP_TOKEN`。
- 在使用者設定檔 `~/.codex/config.toml` 中加入下方配置。連線 iPhone 或 iPad 時，將本機地址改為裝置上顯示的地址。權杖儲存在自己的電腦上。
- 用 `codex mcp list` 檢查配置，在本機會話中讓 Codex 列出持倉與幣別，先驗證讀取。

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## 預覽一筆基金贖回

例如「找到平台 B 裡的這隻基金，按 1.20 元預覽贖回 50 份，手續費 0.50 元」。Codex 用匹配到的 ID 呼叫 `record_sell`。檢查成交日期、剩餘份額和結算帳戶。允許寫入後，在對話中明確確認，最後讓它回查流水。

如需解析交割單，可將相關檔案交給能讀取該格式的用戶端，先讓它列出有疑問的行。[Codex MCP 配置文件](https://developers.openai.com/codex/mcp/)。

## 常見問題

### 連線後能操作真實證券帳戶嗎？

只能查詢和更新你授權存取的 WorthTrail 帳本。該服務沒有券商下單權限。

### 確認碼過期怎麼辦？

檢查會話與權杖，重新請求預覽，核對後再用新確認碼和原參數提交。

Mac 從 1.4.64 起支援原生交易批次，iPhone 和 iPad 從 1.4.65 起支援區域網連線。規則按 1.4.69 核對。

## 延伸閱讀

- [用 AI 查詢資產並確認投資交易](https://worthtrail.app/zh-hant/mcp/)
- [讓 AI 幫你記一筆股票或基金交易](https://worthtrail.app/zh-hant/guides/ai-investment-tracker/)
- [把歷史交割單整理成一批投資交易](https://worthtrail.app/zh-hant/guides/bulk-investment-transactions/)
- [投資交易與現金明細](https://worthtrail.app/zh-hant/mcp/tools/transactions/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-12
