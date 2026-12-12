[HTML](https://worthtrail.app/privacy/)

Privacy and data handling

# Privacy Policy

WorthTrail is built so your complete net worth stays on your devices and your personal iCloud—never on a developer server.
Effective date: November 27, 2026 Applies to WorthTrail for iPhone, iPad, and Mac [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) No bank logins No Plaid or brokerage credentials Local-first SwiftData + private iCloud only No tracking No ads or third-party analytics SDKs Your control Encrypted backups & instant deletion

## Data flow at a glance

Exactly where each category of information lives and whether it ever leaves your device.

| Data category | Where it lives | Sent to the developer? | Sent to third parties? |
| --- | --- | --- | --- |
| Portfolio and ledger Assets, quantities, cost basis, liabilities, transactions, tags, notes, snapshots | Your device (SwiftData) & optional personal iCloud (CloudKit private DB) | Never | Only Apple iCloud if you turn on sync |
| Market quotes and exchange rates Search keywords, ticker symbols, provider IDs, currency codes | Transient network request | Never | Only to market data providers you enable |
| Screenshot import (OCR) Broker / fund screenshots you choose to scan | Processed locally on-device via Apple Vision | Never | Never |
| Widgets and app lock Display summary, Face ID, passcode lock | Private App Group & Keychain (salted hash only) | Never | Never |
| Local MCP Queries and approved ledger changes | Mac loopback `127.0.0.1` or iOS/iPadOS private LAN session only | Never | Only to the AI client you explicitly connect |
| Encrypted diagnostics `.wtdiag` file (only if you choose to export) | Saved locally until you email it yourself | Only if you send it to support | Never |
01

## Data stored on your device

WorthTrail stores your assets, quantities, cost basis, liabilities, position-adjustment records, dividends, recurring plans, tags, notes, settings, and historical snapshots locally on your device using Apple SwiftData.

The developer does not operate any backend server that receives, stores, or inspects your portfolio data, and WorthTrail does not require creating a user account.
02

## Optional private iCloud sync

If you enable iCloud sync, your portfolio data syncs exclusively through your personal Apple CloudKit private database associated with your Apple Account.

The developer has no access to your private CloudKit database. Synced data is governed by Apple’s iCloud security and privacy architecture.
03

## Market data and exchange rate providers

When you search for an asset or refresh prices and exchange rates, WorthTrail sends only the necessary search term, symbol, provider identifier, and requested currency to the market-data providers you have enabled under Settings > Data Sources & Status.

These providers—which may include Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE, ExchangeRate-API, and supported bank wealth product feeds—may receive your IP address and standard network metadata and process them under their own privacy policies. WorthTrail never sends your portfolio quantities, cost basis, or account balances to any market-data provider.
04

## On-device OCR, widgets, backups, and diagnostics

Screenshot Batch Import (OCR): Images you select for batch import are recognized locally on your device using Apple’s on-device Vision framework and are not uploaded to WorthTrail servers.

Widgets: WorthTrail Home Screen widgets read only the summary data required for display through the app’s private App Group container. The Privacy Widget omits all monetary amounts.

Local Backups & Diagnostics: Password-protected local backups are encrypted on your device before export. Optional `.wtdiag` diagnostic files are generated only when you initiate an export to help troubleshoot an issue and are encrypted before leaving the app.
05

## Local MCP server on iPhone, iPad, and Mac

WorthTrail includes an optional local Streamable HTTP MCP server authenticated with a Bearer token stored in your Apple Keychain. On Mac it binds strictly to `127.0.0.1` (localhost); on iPhone and iPad it runs only as a foreground local-network session on your private Wi-Fi or Personal Hotspot, rejects non-LAN addresses, and disconnects automatically when you switch apps or lock your device. It is disabled by default, read-only unless you separately enable write access, and requires a two-step preview and confirmation code for every write.

WorthTrail does not relay MCP requests through a cloud service. The private-network endpoint uses HTTP. Any data returned to an AI client may be sent to its model provider according to the client’s settings and policies.
06

## Ads, tracking, purchases, and app lock

WorthTrail contains no advertising, no cross-app tracking, and no third-party analytics SDKs.

In-app purchases and subscriptions are processed exclusively by Apple StoreKit. Face ID and Touch ID are handled by iOS/macOS, and biometric data is never accessible to WorthTrail. Passcode lock stores only a salted cryptographic hash on your device.
07

## Deleting your data, policy updates, and contact

You can remove all local data at any time by deleting WorthTrail from your device. You can manage or remove iCloud-synced data through your device’s Apple iCloud settings, and delete any exported backup, Excel, PDF, or diagnostic files wherever you saved them.

This privacy policy may be updated when app capabilities change. If you have any privacy questions, please reach out via the [Support page](https://worthtrail.app/support/) or email [support@worthtrail.app](mailto:support@worthtrail.app).

Updated 2026-12-12
