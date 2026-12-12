[HTML](https://worthtrail.app/ja/privacy/)

プライバシーとデータ管理

# プライバシーポリシー

WorthTrail は、あなたの純資産データを開発者サーバーではなく、あなた自身の端末とプライベート iCloud のみに保つよう設計されています。
発効日：2026 年 11 月 27 日 対象：iPhone・iPad・Mac 版 WorthTrail [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) 銀行連携なし Plaid や証券ログイン情報不要 ローカル優先 SwiftData と個人 iCloud のみ トラッキングなし 広告・第三者分析 SDK なし 完全な管理権 暗号化バックアップと即時削除

## データフロー概要

各データがどこに保存され、端末外へ送信されるかどうかの一覧です。

| データ区分 | 保存場所 | 開発者へ送信？ | 第三者へ送信？ |
| --- | --- | --- | --- |
| ポートフォリオと帳簿 資産、数量、取得金額、負債、取引、タグ、メモ、スナップショット | 端末内（SwiftData）および任意の個人 iCloud（CloudKit プライベート DB） | 送信しません | 同期を有効にした場合のみ Apple iCloud |
| 市場価格と為替レート 検索語、銘柄コード、プロバイダー ID、通貨コード | 一時的なネットワーク通信 | 送信しません | 有効化した市場データ提供元のみ |
| スクリーンショット取り込み（OCR） スキャン用に選択した画像 | Apple Vision により端末内で完結処理 | 送信しません | 送信しません |
| ウィジェットとアプリロック 表示用サマリー、Face ID、パスコードロック | プライベート App Group およびキーチェーン（ソルト付きハッシュのみ） | 送信しません | 送信しません |
| ローカル MCP 照会と承認済みの帳簿変更 | Mac ループバック `127.0.0.1` または iOS/iPadOS プライベート LAN セッション限定 | 送信しません | 明示的に接続した AI クライアントのみ |
| 暗号化診断ファイル `.wtdiag`（自ら書き出した場合のみ） | 自分でメール送信するまで端末内に保存 | サポートへ送信した場合のみ | 送信しません |
01

## 端末に保存されるデータ

WorthTrail は資産、数量、取得金額、負債、取引・調整履歴、配当、積立計画、タグ、メモ、設定、過去スナップショットを Apple SwiftData を用いて端末内に保存します。

開発者はポートフォリオデータを収集・保存・閲覧するバックエンドサーバーを運用しておらず、ユーザーアカウントの作成も不要です。
02

## 任意のプライベート iCloud 同期

iCloud 同期を有効にすると、データはあなたの Apple Account に紐づく個人用 Apple CloudKit プライベートデータベースのみを通じて同期されます。

開発者はプライベート CloudKit データベースへアクセスできません。同期データは Apple の iCloud セキュリティおよびプライバシー設計に従って保護されます。
03

## 市場データおよび為替レート提供元

銘柄検索や価格・為替更新を行う際、WorthTrail は設定 > データソースとステータスで有効化した提供元に対し、必要な検索語、銘柄コード、プロバイダー ID、通貨コードのみを送信します。

Yahoo Finance、Webull、Sina Finance、Binance、OKX、CoinGecko、CoinMarketCap、TWSE、ExchangeRate-API 等は、IP アドレスや一般的なネットワークメタデータを各社のプライバシーポリシーに従って受け取る場合があります。保有数量、取得金額、口座残高が市場データ提供元へ送信されることはありません。
04

## 端末内 OCR・ウィジェット・バックアップ・診断

スクリーンショット一括取り込み（OCR）：選択した画像は Apple のオンデバイス Vision フレームワークで端末内解析され、WorthTrail のサーバーへアップロードされません。

ウィジェット：ホーム画面ウィジェットはアプリ専用の App Group コンテナ経由で表示に必要な集計値のみを読み取ります。プライバシーウィジェットは金額を一切表示しません。

ローカルバックアップと診断：パスワード保護バックアップは書き出し前に端末内で暗号化されます。任意の `.wtdiag` 診断ファイルも書き出し時に暗号化されます。
05

## iPhone・iPad・Mac のローカル MCP サーバー

WorthTrail は Apple キーチェーン保存の Bearer トークンで認証する任意のローカル Streamable HTTP MCP サーバーを備えています。Mac では `127.0.0.1`（localhost）限定、iPhone／iPad では信頼できるプライベート Wi-Fi またはインターネット共有上のフォアグラウンドセッション限定で動作し、アプリ切替や画面ロックで自動切断されます。既定はオフかつ読み取り専用で、書き込みには別途許可と 2 段階のプレビュー確認コードが必要です。

WorthTrail は MCP 通信をクラウド中継しません。プライベートネットワーク接続は HTTP を使用します。AI クライアントへ返されたデータは、そのクライアントの設定と規約に従ってモデル提供元へ送信される場合があります。
06

## 広告・トラッキング・課金・アプリロック

WorthTrail に広告、アプリ間トラッキング、第三者分析 SDK は含まれていません。

アプリ内課金とサブスクリプションはすべて Apple StoreKit で処理されます。Face ID／Touch ID は OS 側で処理され、生体情報に WorthTrail がアクセスすることはありません。パスコードロックはソルト付き暗号ハッシュのみを保存します。
07

## データの削除・改定・お問い合わせ

端末から WorthTrail を削除すればローカルデータはすべて消去されます。iCloud 同期データは端末の Apple iCloud 設定から管理・削除でき、書き出したバックアップや Excel・PDF・診断ファイルも保存先からいつでも削除できます。

本ポリシーは機能変更に伴い更新される場合があります。ご質問は [サポートページ](https://worthtrail.app/ja/support/) または [support@worthtrail.app](mailto:support@worthtrail.app) までご連絡ください。

更新日 2026-12-12
