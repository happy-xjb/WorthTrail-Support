[HTML](https://worthtrail.app/zh-hant/privacy/)

隱私架構

# 隱私權政策

WorthTrail 的設計宗旨是讓你的完整淨資產始終留存在你的裝置與個人 iCloud 中，絕不經過開發者伺服器。
生效日期：2026 年 11 月 27 日 適用於 WorthTrail iPhone、iPad 與 Mac 版 [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) 零銀行登入 不串接 Plaid 或券商帳號 本機優先 僅存本機 SwiftData 與私人 iCloud 零追蹤廣告 無廣告、無第三方分析 SDK 完全掌控 加密本機備份，隨時徹底刪除

## 資料流向一覽

清楚說明各類資料的儲存位置，以及是否會離開你的裝置。

| 資料類型 | 儲存與處理位置 | 傳送給開發者？ | 傳送給第三方？ |
| --- | --- | --- | --- |
| 持倉與帳本資料 資產、數量、持倉成本、負債、交易、標籤、備註、快照 | 你的裝置（SwiftData）與選用個人 iCloud（CloudKit 私有庫） | 從不 | 僅於開啟同步時存於你的 Apple iCloud |
| 報價與匯率查詢 搜尋關鍵字、代碼、來源識別碼、幣別代碼 | 即時網路請求 | 從不 | 僅傳送給你啟用的市場資料來源 |
| 截圖批次匯入（OCR） 你選取的券商或基金截圖 | 完全於裝置本機透過 Apple Vision 辨識 | 從不 | 從不 |
| 小工具與應用程式鎖 顯示摘要、Face ID、密碼鎖 | 私有 App Group 與鑰匙圈（僅存加鹽雜湊） | 從不 | 從不 |
| 本機 MCP 服務 本機 AI 用戶端查詢（預設關閉） | 僅限 Mac 本機回環 `127.0.0.1` 或 iOS/iPadOS 私人區網工作階段 | 從不 | 僅傳送給你主動連線的 AI 用戶端 |
| 加密診斷檔案 `.wtdiag` 檔案（僅於主動匯出時產生） | 儲存於本機，直至你自行寄信提交 | 僅於你主動寄給支援信箱時 | 從不 |
01

## 儲存在你裝置上的資料

WorthTrail 使用 Apple SwiftData 於你的裝置本機儲存資產、數量、持倉成本、負債、部位調整紀錄、股息、定期投資計畫、標籤、備註、設定與歷史快照。

開發者不營運任何接收、儲存或檢視你投資組合的後端伺服器，使用 WorthTrail 亦無需建立使用者帳號。
02

## 選用的個人 iCloud 私有同步

若你啟用 iCloud 同步，資料僅透過與你 Apple 帳號綁定的個人 Apple CloudKit 私有資料庫進行同步。

開發者無法存取你的 CloudKit 私有資料庫。同步資料之安全性遵循 Apple iCloud 的安全與隱私架構。
03

## 市場資料與匯率服務商

當你搜尋標的或更新報價與匯率時，WorthTrail 僅會傳送必要的搜尋詞、代碼、來源識別碼與目標幣別給你於 設定 > 資料來源與狀態 中啟用的來源。

這些服務商（可能包括 Yahoo Finance、Webull、新浪財經、Binance、OKX、CoinGecko、CoinMarketCap、TWSE 與 ExchangeRate-API）可能接收你的 IP 位址與一般網路中繼資料，並依各自隱私權政策處理。WorthTrail 絕不傳送你的持股數量、持倉成本或帳戶餘額。
04

## 裝置端 OCR、小工具、備份與診斷檔案

截圖批次匯入（OCR）：你選取的截圖完全透過 Apple 裝置端 Vision 框架本機辨識，不會上傳至 WorthTrail 伺服器。

主畫面小工具：僅透過 App 私有 App Group 容器讀取顯示所需摘要；隱私小工具不包含任何金額。

本機備份與診斷檔案：受密碼保護的本機備份在匯出前即於裝置本機加密。選用的 `.wtdiag` 診斷檔案僅於你主動發起匯出時產生，並於離開 App 前加密。
05

## 本機 MCP 服務（iPhone、iPad 與 Mac）

WorthTrail 提供選用的本機 Streamable HTTP MCP 服務，並以儲存於 Apple 鑰匙圈的 Bearer Token 驗證。Mac 端嚴格綁定本機回環位址 `127.0.0.1`；iPhone 與 iPad 端僅於使用者手動開啟且 App 保持在前景時，在私人 Wi-Fi 或個人熱點以區網工作階段運行，拒絕非區網來源並在切背景或鎖定時自動中斷。該服務預設關閉、預設唯讀，寫入須另行開啟並經預覽與確認碼兩步驟驗證。

若你主動將本機 MCP 服務連線至外部 AI 用戶端（如 Claude Code 或 Codex），你指示該用戶端查詢的資料將遵循該用戶端與模型供應商自身的隱私權政策。
06

## 無廣告、無追蹤、購買與應用程式鎖

WorthTrail 不包含任何廣告、跨 App 追蹤或第三方分析 SDK。

App 內購買與訂閱全數由 Apple StoreKit 處理。Face ID 與 Touch ID 由 iOS/macOS 處理，WorthTrail 無法存取生物辨識資訊。密碼鎖僅於裝置本機儲存加鹽加密雜湊值。
07

## 資料刪除、政策更新與聯絡方式

刪除 WorthTrail 即可移除裝置本機所有資料；iCloud 同步資料可於 Apple iCloud 設定中管理或刪除；匯出的備份、Excel、PDF 或診斷檔案可於其儲存位置刪除。

當 App 行為有所變更時，本政策可能隨之更新。如有任何隱私疑問，請透過[支援頁面](https://worthtrail.app/zh-hant/support/)聯絡我們，或寄信至 [support@worthtrail.app](mailto:support@worthtrail.app)。

最後更新 2026-12-12
