[HTML](https://worthtrail.app/de/privacy/)

Datenschutzarchitektur

# Datenschutzrichtlinie

WorthTrail ist so konzipiert, dass Ihr gesamtes Nettovermögen auf Ihren Geräten und in Ihrer persönlichen iCloud bleibt – niemals auf einem Entwickler-Server.
Stand: 27. November 2026 Gilt für WorthTrail auf iPhone, iPad und Mac [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) Kein Bank-Login Kein Plaid, keine Zugangsdaten Lokal zuerst Nur SwiftData & private iCloud Kein Tracking Keine Werbung, keine Analyse-SDKs Volle Kontrolle Verschlüsselte Backups & Löschung

## Datenfluss auf einen Blick

Wo jede Datenkategorie gespeichert wird und ob sie jemals Ihr Gerät verlässt.

| Datenkategorie | Speicherort | An Entwickler? | An Dritte? |
| --- | --- | --- | --- |
| Portfolio & Vermögensbuch Positionen, Stückzahlen, Einstand, Verbindlichkeiten, Etiketten, Notizen, Snapshots | Ihr Gerät (SwiftData) & optionale private iCloud (CloudKit) | Niemals | Nur Apple iCloud bei aktiviertem Sync |
| Marktdaten & Wechselkurse Suchbegriffe, Symbole, Anbieter-IDs, Währungscodes | Temporäre Netzwerkanfrage | Niemals | Nur an von Ihnen aktivierte Kursanbieter |
| Screenshot-Import (OCR) Gewählte Depot-Screenshots | Vollständig lokal per Apple Vision | Niemals | Niemals |
| Widgets & App-Sperre Anzeige-Zusammenfassung, Face ID, Passwort | Private App Group & Schlüsselbund (nur gesalzener Hash) | Niemals | Niemals |
| Lokaler MCP-Server Abfragen lokaler KI-Clients (standardmäßig aus) | Nur Mac-Loopback `127.0.0.1` oder private iOS-/iPadOS-LAN-Sitzung | Niemals | Nur an den von Ihnen verbundenen KI-Client |
| Verschlüsselte Diagnosedatei `.wtdiag` (nur auf Ihren Exportwunsch) | Lokal bis zum eigenen E-Mail-Versand | Nur wenn Sie sie an den Support senden | Niemals |
01

## Auf Ihrem Gerät gespeicherte Daten

WorthTrail speichert Vermögenswerte, Stückzahlen, Anschaffungskosten, Verbindlichkeiten, Positionsanpassungen, Dividenden, Sparpläne, Etiketten, Notizen, Einstellungen und historische Snapshots lokal mittels Apple SwiftData auf Ihrem Gerät.

Der Entwickler betreibt keinen Backend-Server, der Ihre Portfoliodaten empfängt, speichert oder einsieht. Für WorthTrail ist kein Benutzerkonto erforderlich.
02

## Optionaler privater iCloud-Sync

Wenn Sie den iCloud-Sync aktivieren, werden Ihre Daten ausschließlich über Ihre persönliche private Apple CloudKit-Datenbank synchronisiert.

Der Entwickler hat keinen Zugriff auf Ihre private CloudKit-Datenbank. Synchronisierte Daten unterliegen der Sicherheits- und Datenschutzarchitektur von Apple iCloud.
03

## Marktdaten- und Wechselkursanbieter

Wenn Sie nach einem Wertpapier suchen oder Kurse aktualisieren, sendet WorthTrail nur den notwendigen Suchbegriff, das Symbol, die Anbieterkennung und die gewünschte Währung an die von Ihnen unter Einstellungen > Datenquellen aktivierten Anbieter.

Diese Anbieter (z. B. Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE und ExchangeRate-API) erhalten ggf. Ihre IP-Adresse und übliche Netzwerk-Metadaten gemäß ihren eigenen Datenschutzrichtlinien. WorthTrail übermittelt niemals Ihre Stückzahlen, Einstandskurse oder Kontostände.
04

## Lokales OCR, Widgets, Backups & Diagnose

Screenshot-Massenimport (OCR): Ausgewählte Bilder werden lokal über Apples Vision-Framework auf dem Gerät ausgewertet und nicht auf WorthTrail-Server hochgeladen.

Widgets: Home-Screen-Widgets lesen nur die erforderliche Zusammenfassung über die private App Group. Das Datenschutz-Widget enthält keine Geldbeträge.

Lokale Backups & Diagnose: Passwortgeschützte Backups werden vor dem Export lokal verschlüsselt. Optionale `.wtdiag`-Diagnosedateien entstehen nur auf Ihren ausdrücklichen Export hin und werden vor dem Verlassen der App verschlüsselt.
05

## Lokaler MCP-Server (iPhone, iPad & Mac)

WorthTrail enthält einen optionalen lokalen Streamable-HTTP-MCP-Server mit Bearer-Token aus dem Apple-Schlüsselbund. Auf dem Mac bindet er strikt an `127.0.0.1` (Localhost); auf iPhone und iPad läuft er nur als Vordergrund-LAN-Sitzung im privaten WLAN oder persönlichen Hotspot, lehnt externe IP-Adressen ab und trennt sich im Hintergrund oder bei Sperre automatisch. Standardmäßig deaktiviert, schreibgeschützt und mit zweistufiger Vorschau-Bestätigung für jede Änderung.

Wenn Sie den lokalen MCP-Server mit einem KI-Client (z. B. Claude Code oder Codex) verbinden, unterliegen die von Ihnen abgefragten Daten den Datenschutzrichtlinien des jeweiligen KI-Clients und Modellanbieters.
06

## Keine Werbung, kein Tracking, Käufe & App-Sperre

WorthTrail enthält keine Werbung, kein App-übergreifendes Tracking und keine Analyse-SDKs Dritter.

In-App-Käufe und Abonnements werden ausschließlich über Apple StoreKit abgewickelt. Face ID und Touch ID werden von iOS/macOS verarbeitet; biometrische Daten sind für WorthTrail unzugänglich. Die Passwortsperre speichert lediglich einen gesalzenen kryptografischen Hash.
07

## Datenlöschung, Änderungen & Kontakt

Lokale Daten entfernen Sie jederzeit durch Löschen der App. Synchronisierte Daten können in den Apple iCloud-Einstellungen gelöscht werden, exportierte Backup-, Excel-, PDF- oder Diagnosedateien direkt an ihrem Speicherort.

Diese Richtlinie kann bei Funktionsänderungen aktualisiert werden. Bei Fragen erreichen Sie uns über die [Support-Seite](https://worthtrail.app/de/support/) oder per E-Mail an [support@worthtrail.app](mailto:support@worthtrail.app).

Aktualisiert am 2026-12-12
