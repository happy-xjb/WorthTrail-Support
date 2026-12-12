[HTML](https://worthtrail.app/sv/privacy/)

Integritetsarkitektur

# Integritetspolicy

WorthTrail är byggt så att hela din nettoförmögenhet stannar på dina enheter och i ditt privata iCloud — aldrig på någon utvecklarserver.
Gäller från: 27 november 2026 Gäller för WorthTrail på iPhone, iPad och Mac [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) Ingen banklogin Inget Plaid eller bankuppgifter Lokal-först Endast SwiftData & privat iCloud Ingen spårning Ingen reklam eller analys-SDK:er Din kontroll Krypterade kopior & enkel radering

## Dataflöde i korthet

Var varje datakategori lagras och om den någonsin lämnar din enhet.

| Datakategori | Var den lagras | Skickas till utvecklaren? | Skickas till tredje part? |
| --- | --- | --- | --- |
| Portfölj & bokföring Tillgångar, antal, anskaffningsvärde, skulder, affärer, taggar, anteckningar, snapshots | Din enhet (SwiftData) & valfri privat iCloud (CloudKit) | Aldrig | Endast Apple iCloud om du aktiverar synk |
| Kurser & växelkurser Sökord, symboler, käll-ID, valutakoder | Tillfällig nätverksförfrågan | Aldrig | Endast till de kurskällor du aktiverar |
| Skärmbildsimport (OCR) Mäklarskärmbilder du väljer att skanna | Bearbetas lokalt via Apple Vision | Aldrig | Aldrig |
| Widgetar & applås Visningssammanfattning, Face ID, lösenord | Privat App Group & Nyckelhanterare (endast saltad hash) | Aldrig | Aldrig |
| Lokal MCP-server Frågor från lokala AI-klienter (av som standard) | Endast Mac-loopback `127.0.0.1` eller privat iOS-/iPadOS-LAN-session | Aldrig | Endast till den AI-klient du själv ansluter |
| Krypterad diagnostik `.wtdiag`-fil (endast vid egen export) | Sparad lokalt tills du själv mejlar den | Endast om du skickar den till support | Aldrig |
01

## Data som lagras på din enhet

WorthTrail lagrar tillgångar, antal, anskaffningsvärde, skulder, positionsjusteringar, utdelningar, sparplaner, taggar, anteckningar, inställningar och historiska ögonblicksbilder lokalt på din enhet med Apple SwiftData.

Utvecklaren driver ingen server som tar emot, lagrar eller ser din portfölj, och WorthTrail kräver inget användarkonto.
02

## Valfri privat iCloud-synkronisering

Om du aktiverar iCloud-synkronisering synkas din data enbart via din personliga privata Apple CloudKit-databas kopplad till ditt Apple-konto.

Utvecklaren har ingen åtkomst till din privata CloudKit-databas. Synkroniserad data skyddas enligt Apples säkerhets- och integritetsarkitektur för iCloud.
03

## Leverantörer av marknadsdata och växelkurser

När du söker efter en tillgång eller uppdaterar kurser och växelkurser skickar WorthTrail endast nödvändigt sökord, symbol, käll-ID och begärd valuta till de leverantörer du aktiverat under Inställningar > Datakällor och status.

Dessa leverantörer (t.ex. Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE och ExchangeRate-API) kan ta emot din IP-adress och normala nätverksmetadata enligt sina egna integritetspolicyer. WorthTrail skickar aldrig antal, anskaffningsvärden eller saldon.
04

## Lokal OCR, widgetar, säkerhetskopior och diagnostik

Skärmbildsimport (OCR): bilder du väljer läses av lokalt på enheten med Apple Vision och laddas aldrig upp till WorthTrails servrar.

Widgetar: läser endast nödvändig sammanfattning från den privata App Group-behållaren. Integritetswidgeten innehåller inga belopp.

Lokala säkerhetskopior & diagnostik: lösenordsskyddade kopior krypteras på enheten före export. Valfria `.wtdiag`-filer skapas bara när du själv exporterar och krypteras innan de lämnar appen.
05

## Lokal MCP-server (iPhone, iPad & Mac)

WorthTrail innehåller en valfri lokal Streamable HTTP MCP-server autentiserad med Bearer-token i Apple Nyckelring. På Mac binds den strikt till `127.0.0.1` (localhost); på iPhone och iPad körs den endast som en förgrundssession på privat Wi-Fi eller internetdelning, avvisar externa adresser och kopplar ned automatiskt i bakgrunden eller vid låsning. Avstängd som standard, skrivskyddad tills skrivning aktiveras separat och kräver förhandsgranskning + bekräftelsekod för varje ändring.

Om du ansluter den lokala MCP-servern till en AI-klient (t.ex. Claude Code eller Codex) hanteras de uppgifter du ber klienten hämta enligt den klientens och modellleverantörens egen integritetspolicy.
06

## Ingen reklam, ingen spårning, köp och applås

WorthTrail innehåller ingen reklam, ingen spårning mellan appar och inga analys-SDK:er från tredje part.

Köp i appen och prenumerationer hanteras enbart av Apple StoreKit. Face ID och Touch ID hanteras av iOS/macOS utan att WorthTrail får tillgång till biometri. Lösenordslåset lagrar endast en saltad kryptografisk hash.
07

## Radera data, uppdateringar och kontakt

Du tar bort all lokal data genom att radera WorthTrail från enheten. Synkad data hanteras eller raderas via Apples iCloud-inställningar, och exporterade säkerhetskopior, Excel-, PDF- eller diagnostikfiler där du sparat dem.

Denna policy kan uppdateras när appens funktioner ändras. Vid frågor, besök vår [Supportsida](https://worthtrail.app/sv/support/) eller mejla [support@worthtrail.app](mailto:support@worthtrail.app).

Uppdaterad 2026-12-12
