[HTML](https://worthtrail.app/da/privacy/)

Privatlivsarkitektur

# Privatlivspolitik

WorthTrail er bygget så hele din formue bliver på dine enheder og i din personlige iCloud — aldrig på en udviklerserver.
Ikrafttrædelsesdato: 27. november 2026 Gælder for WorthTrail til iPhone, iPad og Mac [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) Intet banklogin Intet Plaid eller bankoplysninger Lokal-først Kun SwiftData & privat iCloud Ingen sporing Ingen reklamer eller analyse-SDK'er Din kontrol Krypterede kopier & nem sletning

## Dataflow i overblik

Hvor hver datakategori ligger, og om den nogensinde forlader din enhed.

| Datakategori | Hvor den bor | Sendes til udvikler? | Sendes til tredjepart? |
| --- | --- | --- | --- |
| Portefølje & bogføring Aktiver, antal, kostpris, forpligtelser, handler, tags, noter, snapshots | Din enhed (SwiftData) & valgfri privat iCloud (CloudKit) | Aldrig | Kun Apple iCloud hvis du slår synk til |
| Kurser & valutakurser Søgeord, symboler, kilde-ID, valutakoder | Midlertidig netværksforespørgsel | Aldrig | Kun til de markedsdatakilder du aktiverer |
| Skærmbilledeimport (OCR) Mæglerskærmbilleder du vælger at scanne | Behandles lokalt via Apple Vision | Aldrig | Aldrig |
| Widgets & applås Visningsoversigt, Face ID, adgangskode | Privat App Group & Nøglering (kun saltet hash) | Aldrig | Aldrig |
| Lokal MCP-server Forespørgsler fra lokale AI-klienter (slået fra som standard) | Kun Mac-loopback `127.0.0.1` eller privat iOS-/iPadOS-LAN-session | Aldrig | Kun til den AI-klient du selv forbinder |
| Krypteret diagnostik `.wtdiag`-fil (kun ved egen eksport) | Gemt lokalt indtil du selv mailer den | Kun hvis du sender den til support | Aldrig |
01

## Data gemt på din enhed

WorthTrail gemmer aktiver, antal, kostpris, forpligtelser, beholdningsjusteringer, udbytte, gentagne planer, tags, noter, indstillinger og historiske snapshots lokalt på din enhed via Apple SwiftData.

Udvikleren driver ingen backend-server, der modtager, lagrer eller tilgår din portefølje, og WorthTrail kræver ingen brugerkonto.
02

## Valgfri privat iCloud-synkronisering

Hvis du aktiverer iCloud-synkronisering, synkroniseres dine data udelukkende gennem din personlige private Apple CloudKit-database tilknyttet din Apple-konto.

Udvikleren har ingen adgang til din private CloudKit-database. Synkroniserede data er underlagt Apples sikkerheds- og privatlivsarkitektur for iCloud.
03

## Udbydere af markedsdata og valutakurser

Når du søger efter et aktiv eller opdaterer kurser og valutakurser, sender WorthTrail kun det nødvendige søgeord, symbol, kilde-ID og den ønskede valuta til de udbydere, du har aktiveret under Indstillinger > Datakilder & Status.

Disse udbydere (f.eks. Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE og ExchangeRate-API) kan modtage din IP-adresse og almindelige netværksmetadata i henhold til deres egne privatlivspolitikker. WorthTrail sender aldrig dine antal, kostpriser eller saldi.
04

## Lokal OCR, widgets, sikkerhedskopier og diagnostik

Skærmbilledeimport (OCR): valgte billeder aflæses lokalt på enheden med Apple Vision og uploades aldrig til WorthTrails servere.

Widgets: læser kun den nødvendige oversigt via den private App Group-container. Privatlivswidgetten udelader alle beløb.

Lokale sikkerhedskopier & diagnostik: adgangskodebeskyttede sikkerhedskopier krypteres lokalt før eksport. Valgfrie `.wtdiag`-filer genereres kun på din anmodning og krypteres, før de forlader appen.
05

## Lokal MCP-server (iPhone, iPad & Mac)

WorthTrail indeholder en valgfri lokal Streamable HTTP MCP-server godkendt med Bearer-token i Apple Nøglering. På Mac bindes den strengt til `127.0.0.1` (localhost); på iPhone og iPad kører den kun som forgrundssession på privat Wi-Fi eller internetdeling, afviser eksterne adresser og afbryder automatisk i baggrunden eller ved låsning. Slået fra som standard, skrivebeskyttet medmindre skrivning aktiveres separat, og kræver forhåndsvisning + bekræftelseskode for hver ændring.

Hvis du forbinder den lokale MCP-server til en AI-klient (f.eks. Claude Code eller Codex), behandles de data, du beder klienten hente, efter den pågældende klients og modeludbyders egen privatlivspolitik.
06

## Ingen reklamer, ingen sporing, køb og applås

WorthTrail indeholder ingen reklamer, ingen sporing på tværs af apps og ingen tredjeparts analyse-SDK'er.

Køb i appen og abonnementer håndteres udelukkende af Apple StoreKit. Face ID og Touch ID håndteres af iOS/macOS uden adgang til biometriske data. Adgangskodelåsen gemmer kun et saltet kryptografisk hash.
07

## Sletning af data, opdateringer og kontakt

Du fjerner alle lokale data ved at slette WorthTrail fra din enhed. Synkroniserede data administreres eller slettes i Apples iCloud-indstillinger, og eksporterede sikkerhedskopier, Excel-, PDF- eller diagnostikfiler slettes der, hvor du gemte dem.

Denne politik kan blive opdateret, når appens funktioner ændres. Ved spørgsmål om privatliv kan du bruge [Supportsiden](https://worthtrail.app/da/support/) eller skrive til [support@worthtrail.app](mailto:support@worthtrail.app).

Opdateret 2026-12-12
