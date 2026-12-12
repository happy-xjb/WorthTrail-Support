[HTML](https://worthtrail.app/zh/privacy/)

隐私架构

# 隐私政策

WorthTrail 的设计原则是让你的完整净资产始终留在你的设备与个人 iCloud 中，绝不经过开发者服务器。
生效日期：2026 年 11 月 27 日 适用于 WorthTrail iPhone、iPad 与 Mac 版 [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) 零银行登录 不接入 Plaid 或券商账号 本地优先 仅存本机 SwiftData 与私人 iCloud 零追踪广告 无广告、无第三方分析 SDK 完全掌控 加密本地备份，随时彻底删除

## 数据流向一览

清晰列出每一类数据的存储位置，以及它是否会离开你的设备。

| 数据类型 | 存储与处理位置 | 发送给开发者？ | 发送给第三方？ |
| --- | --- | --- | --- |
| 持仓与账本数据 资产、数量、持仓成本、负债、流水、标签、备注、快照 | 你的设备（SwiftData）与可选个人 iCloud（CloudKit 私有库） | 从不 | 仅在开启同步时存于你的 Apple iCloud |
| 行情与汇率查询 搜索词、标的代码、数据源标识、币种代码 | 即时网络请求 | 从不 | 仅发送给你启用的行情服务商 |
| 截图批量导入（OCR） 你选择的券商或基金持仓截图 | 完全在设备本地通过 Apple Vision 识别 | 从不 | 从不 |
| 小组件与应用锁 展示摘要、Face ID、密码锁 | 私有 App Group 与钥匙串（仅存加盐哈希） | 从不 | 从不 |
| 本地 MCP 查询与经确认的账本变更 | 仅限 Mac 本机回环 `127.0.0.1` 或 iOS/iPadOS 私人局域网会话 | 从不 | 仅发送给你主动连接的 AI 客户端 |
| 加密诊断文件 `.wtdiag` 文件（仅在你主动导出时生成） | 存于本地，直至你自行发邮件提交 | 仅在你主动发送给支持邮箱时 | 从不 |
01

## 保存在你设备上的数据

WorthTrail 使用 Apple SwiftData 在你的设备上本地存储资产、数量、持仓成本、负债、加减仓记录、分红、定投计划、标签、备注、设置与历史快照。

开发者不运营任何接收、存储或查看你资产数据的后端服务器，使用 WorthTrail 也无需注册账号。
02

## 可选的个人 iCloud 私有同步

当你开启 iCloud 同步时，资产数据仅通过与你 Apple 账号绑定的个人 Apple CloudKit 私有数据库进行同步。

开发者无法访问你的 CloudKit 私有数据库。同步数据的传输与存储安全遵循 Apple iCloud 的安全与隐私机制。
03

## 行情与汇率数据服务商

当你搜索标的或刷新行情与汇率时，WorthTrail 仅会将必要的搜索词、标的代码、数据源标识和目标币种发送给你在 设置 > 数据源与状态 中启用的服务商。

这些服务商（可能包括 Yahoo Finance、微牛、新浪财经、Binance、OKX、CoinGecko、CoinMarketCap、TWSE、ExchangeRate-API 及支持的部分银行理财数据源）可能接收你的 IP 地址与常规网络信息，并依照各自隐私政策处理。WorthTrail 绝不会向任何行情服务商发送你的持仓数量、成本价或账户余额。
04

## 本地 OCR 识别、小组件、备份与诊断文件

截图批量导入（OCR）：你选择用于批量导入的截图完全通过 Apple 本地 Vision 框架在设备上识别，不会上传至 WorthTrail 服务器。

主屏幕小组件：小组件仅通过 App 私有 App Group 容器读取展示所需的汇总信息；隐私小组件不包含任何资产金额。

本地备份与诊断文件：带密码保护的本地备份在导出前即于设备本地加密。可选的 `.wtdiag` 诊断文件仅在你主动发起排查导出时生成，并在离开 App 前完成加密。
05

## 本地 MCP 服务（iPhone、iPad 与 Mac）

WorthTrail 提供可选的本地 Streamable HTTP MCP 服务，并使用存储在 Apple 钥匙串中的 Bearer Token 鉴权。Mac 端严格绑定本机回环地址 `127.0.0.1`；iPhone 与 iPad 端仅在用户手动开启且 App 保持在前台时，以局域网会话模式运行在私人 Wi-Fi 或个人热点下，拒绝非局域网来源并在切后台或锁屏时自动断开。该服务默认关闭，默认只读，写入需单独开启并经过预览与确认码两步校验。

WorthTrail 不通过云端中转 MCP 请求。局域网连接使用 HTTP，请仅在可信私人网络中使用。连接的 AI 客户端可能按其设置和服务条款将收到的数据发给模型服务商。
06

## 无广告、无追踪、应用内购买与应用锁

WorthTrail 不包含任何广告、跨应用追踪代码或第三方分析 SDK。

应用内购买与订阅完全由 Apple StoreKit 处理。Face ID 与触控 ID 由 iOS/macOS 系统处理，WorthTrail 无法接触生物识别信息。应用密码锁仅在设备上保存加盐加密哈希值。
07

## 数据删除、政策更新与联系我们

卸载 WorthTrail 即可彻底移除设备上的本地数据；iCloud 同步数据可在 Apple iCloud 设置中随时删除；自行导出的备份、Excel、PDF 或诊断文件可在其保存位置删除。

当 App 行为发生变化时，本隐私政策可能会相应更新。如有任何隐私问题，请通过[支持页面](https://worthtrail.app/zh/support/)联系我们，或发送邮件至 [support@worthtrail.app](mailto:support@worthtrail.app)。

最后更新 2026-12-12
