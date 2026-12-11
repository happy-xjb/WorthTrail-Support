[HTML](https://worthtrail.app/zh-hant/guides/investment-performance/)

# 看清股票基金持倉、成本與交易損益

持倉告訴你現在有多少，成本和已成交記錄用來計算賺虧。WorthTrail 將賣出的已實現損益、剩餘持倉的浮動損益和按日累計的期間收益分別展示。

## 賣出後還剩多少成本

假設 10 股的單位成本為 100 美元，按每股 110 美元賣出 4 股，賣出手續費 2 美元。在沒有其他調整的情況下，這筆已實現收益是 38 美元。剩下 6 股，若報價仍為 110 美元，浮動收益為 60 美元。後續股價影響的是剩餘持倉。

## 從帳本找到相應數字

- 填好期初份額和成本，按實際成交價、手續費記錄買賣。只有數量的賣出記錄無法計算該次已實現收益。
- 開啟「損益表現」，按需要檢視成本、收益日曆或期間曲線。對比時確認統計範圍、日期與幣別一致。
- 透過 MCP，`get_cost_basis` 可以檢視有成本記錄的持倉與已平倉結果；`get_daily_earnings` 檢視日曆損益；`get_performance` 選 `1M` 可查近一個月表現。

## 入金之後為什麼淨資產和收益不同

新增本金會提高餘額，計算期間收益時會調整資金流入流出的影響。淨資產還會受到負債和外幣折算的影響。與券商核對時，同時檢查幣別、歷史價格是否齊全和報告期間。

## 常見問題

### 為什麼有市值卻沒有損益？

沒有記錄成本的資產可以有市值，但不能據此推算買入成本。成本頁會單列有成本的持倉；歷史記錄不足時，區間變化也可能為空。

本文按 WorthTrail 1.4.69 核對，適用於 iOS/iPadOS 17 及以上和 macOS 14 及以上。

## 延伸閱讀

- [把不同券商和基金平台的資產彙總到一處](https://worthtrail.app/zh-hant/guides/multi-account-portfolio/)
- [讓 AI 幫你記一筆股票或基金交易](https://worthtrail.app/zh-hant/guides/ai-investment-tracker/)
- [資產、損益與歷史快照](https://worthtrail.app/zh-hant/mcp/tools/portfolio/)
- [投資記帳與 MCP 更新記錄](https://worthtrail.app/zh-hant/changelog/)

[前往 App Store 下載](https://apps.apple.com/app/id6777620163)

最後更新 2026-12-11
