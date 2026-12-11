[HTML](https://worthtrail.app/zh-hant/guides/multi-account-portfolio/)

# 把不同券商和基金平台的資產彙總到一處

可以把不同券商的股票、基金平台的份額、銀行存款和貸款放在同一個總覽裡。帳戶標籤標記每筆資產放在哪裡，系統按主幣別彙總市值。你決定何時更新持倉數量或補錄交易。

## 按帳戶建立檢視

- 建立一個帳戶標籤組，為每個券商、銀行或基金平台設定標籤。每筆持倉和結算現金只錄一次，貸款單獨記在負債裡。
- 同一只 ETF 在兩個券商持有且成本不同，可以分成兩筆持倉，各自加標籤。透過 MCP 建倉時，先核對已有同程式碼持倉，再決定是否允許重複程式碼。
- 選擇主幣別，在總覽看資產和負債，再按帳戶標籤檢視各組。自己兩個現金帳戶之間的劃轉可以記作一筆關聯轉帳。

## 兩個帳戶怎麼核對

把美元 ETF 和美元現金標記為「券商 A」，人民幣基金和現金標記為「平台 B」。彙總用同一主幣別，單筆仍能核對原幣份額和成本。加入定存和未還貸款後，可檢視家庭淨資產。讓 AI 先用 `list_tags` 找到帳戶標籤組，再用 `get_allocation` 檢視各帳戶的資產、負債和淨額。

## 常見問題

### 券商裡的新成交會自動出現嗎？

你需要輸入或匯入成交。自動更新行情會重估已輸入的持倉。可選的私人 iCloud 同步則在自己的 Apple 裝置之間同步 WorthTrail 帳本。

### 有沒有單獨查詢券商帳戶的工具？

帳戶檢視由標籤組、持倉 ID 和現金帳戶 ID 組成。MCP 可以查詢這些資料及分組彙總，沒有券商登入介面。

本文按 WorthTrail 1.4.69 核對，適用於 iOS/iPadOS 17 及以上和 macOS 14 及以上。

## 延伸閱讀

- [看清股票基金持倉、成本與交易損益](https://worthtrail.app/zh-hant/guides/investment-performance/)
- [不連結銀行帳戶，如何在本機管理資產](https://worthtrail.app/zh-hant/guides/no-bank-login-net-worth-tracker/)
- [讓 AI 幫你記一筆股票或基金交易](https://worthtrail.app/zh-hant/guides/ai-investment-tracker/)
- [資產、損益與歷史快照](https://worthtrail.app/zh-hant/mcp/tools/portfolio/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-12
