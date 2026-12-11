[HTML](https://worthtrail.app/zh-hant/guides/ai-investment-tracker/)

# 讓 AI 幫你記一筆股票或基金交易

可以把一筆已成交的股票買賣或基金申贖告訴 AI。用戶端整理成交資訊，WorthTrail 計算持倉和現金如何變化。你核對預覽並同意後，這筆記錄才會進入帳本，與存款、現金和負債一起計入淨資產。

## 先找齊成交憑證上的數字

股票看成交日期、股數、成交價和費用。場外基金看確認份額和成交淨值。只有銀行卡扣款金額時，申購費和待確認份額都可能影響結果。請先讓用戶端列出缺少的欄位，拿到確認單後再記。

## 用一句話記錄股票買入

- 開啟「設定 → Agent 存取」並連線用戶端。先讓它列出持倉，按證券程式碼、幣別和券商標籤確認是哪一筆。新持倉需先建倉。
- 例如對已有美元持倉說「6 月 2 日每股 125 美元買入 10 股，佣金 1 美元，從美元現金帳戶結算，先給我看預覽」。用戶端用持倉 ID、日期、數量、單價、費用和現金帳戶 ID 呼叫 `record_buy`。
- 核對持倉增加 10 股，普通股票這筆支出合計 1,251 美元。你在對話裡同意後，用戶端帶上確認碼提交，再用 `list_transactions` 核對實際記錄。

## 申購與贖回怎樣記

對已有人民幣基金說「按確認淨值 1.25 元申購 800 份，申購費 2 元」或「按 1.30 元贖回 300 份，贖回費 1 元」，並附實際成交日期。前者用 `record_buy`，後者用 `record_sell`。贖回日須有足夠份額。兩筆可以分別預覽，也可以放進一個批次。

## 常見問題

### 能直接給 AI 發成交截圖嗎？

取決於所用用戶端能讀取哪些圖片或檔案。讓它先列出識別結果和不確定項。MCP 接收結構化參數。App 自帶的本機截圖辨識用於匯入持倉。

### 會向券商發起申購或下單嗎？

不會。這裡記錄的是你已經完成的交易，影響 WorthTrail 帳本。公開行情另行更新。

Mac 從 1.4.64 起支援原生交易批次，iPhone 和 iPad 從 1.4.65 起支援區域網連線。規則按 1.4.69 核對。

## 延伸閱讀

- [用 AI 查詢資產並確認投資交易](https://worthtrail.app/zh-hant/mcp/)
- [把歷史交割單整理成一批投資交易](https://worthtrail.app/zh-hant/guides/bulk-investment-transactions/)
- [看清股票基金持倉、成本與交易損益](https://worthtrail.app/zh-hant/guides/investment-performance/)
- [投資交易與現金明細](https://worthtrail.app/zh-hant/mcp/tools/transactions/)
- [投資記帳與 MCP 更新記錄](https://worthtrail.app/zh-hant/changelog/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-11
