[HTML](https://worthtrail.app/no/privacy/)

Personvernarkitektur

# Personvernerklæring

WorthTrail er bygget slik at hele nettoformuen din forblir på enhetene dine og i din personlige iCloud — aldri på en utviklerserver.
Ikrafttredelsesdato: 27. november 2026 Gjelder for WorthTrail på iPhone, iPad og Mac [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) Ingen banklogin Ingen Plaid eller bankopplysninger Lokal-først Kun SwiftData & privat iCloud Ingen sporing Ingen reklame eller analyse-SDK-er Din kontroll Krypterte kopier & enkel sletting

## Dataflyt på et øyeblikk

Hvor hver datakategori ligger og om den noen gang forlater enheten din.

| Datakategori | Hvor den lagres | Sendes til utvikler? | Sendes til tredjepart? |
| --- | --- | --- | --- |
| Portefølje & oversikt Eiendeler, antall, kostpris, forpliktelser, handler, tagger, notater, snapshots | Enheten din (SwiftData) & valgfri privat iCloud (CloudKit) | Aldri | Kun Apple iCloud hvis du slår på synk |
| Kurser & valutakurser Søkeord, symboler, kilde-ID, valutakoder | Midlertidig nettverksforespørsel | Aldri | Kun til markedsdatakildene du aktiverer |
| Skjermbildeimport (OCR) Meglerskjermbilder du velger å skanne | Behandles lokalt via Apple Vision | Aldri | Aldri |
| Widgeter & applås Visningssammendrag, Face ID, passord | Privat App Group & Nøkkelring (kun saltet hash) | Aldri | Aldri |
| Lokal MCP-server Forespørsler fra lokale AI-klienter (av som standard) | Kun Mac-loopback `127.0.0.1` eller privat iOS-/iPadOS-LAN-økt | Aldri | Kun til AI-klienten du selv kobler til |
| Kryptert diagnostikk `.wtdiag`-fil (kun ved egen eksport) | Lagret lokalt til du selv sender e-post | Kun hvis du sender den til støtte | Aldri |
01

## Data lagret på enheten din

WorthTrail lagrer eiendeler, antall, kostpris, forpliktelser, beholdningsjusteringer, utbytte, gjentakende planer, tagger, notater, innstillinger og historiske øyeblikksbilder lokalt på enheten din med Apple SwiftData.

Utvikleren driver ingen server som mottar, lagrer eller ser porteføljen din, og WorthTrail krever ingen brukerkonto.
02

## Valgfri privat iCloud-synkronisering

Hvis du aktiverer iCloud-synkronisering, synkroniseres dataene dine utelukkende gjennom din personlige private Apple CloudKit-database knyttet til Apple-kontoen din.

Utvikleren har ingen tilgang til din private CloudKit-database. Synkroniserte data følger Apples sikkerhets- og personvernarkitektur for iCloud.
03

## Leverandører av markedsdata og valutakurser

Når du søker etter en eiendel eller oppdaterer kurser og valutakurser, sender WorthTrail kun nødvendig søkeord, symbol, kilde-ID og ønsket valuta til leverandørene du har aktivert under Innstillinger > Datakilder og status.

Disse leverandørene (f.eks. Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE og ExchangeRate-API) kan motta IP-adressen din og vanlige nettverksmetadata i henhold til egne personvernerklæringer. WorthTrail sender aldri antall, kostpris eller saldoer.
04

## Lokal OCR, widgeter, sikkerhetskopier og diagnostikk

Skjermbildeimport (OCR): bilder du velger leses lokalt på enheten med Apple Vision og lastes aldri opp til WorthTrails servere.

Widgeter: leser kun nødvendig sammendrag via den private App Group-beholderen. Personvernwidgeten utelater alle pengebeløp.

Lokale sikkerhetskopier & diagnostikk: passordbeskyttede kopier krypteres lokalt før eksport. Valgfrie `.wtdiag`-filer opprettes kun på din forespørsel og krypteres før de forlater appen.
05

## Lokal MCP-server (iPhone, iPad & Mac)

WorthTrail inneholder en valgfri lokal Streamable HTTP MCP-server autentisert med Bearer-token i Apple Nøkkelring. På Mac bindes den strengt til `127.0.0.1` (localhost); på iPhone og iPad kjører den kun som forgrunnsøkt på privat Wi-Fi eller delt internett, avviser eksterne adresser og kobler fra automatisk i bakgrunnen eller ved låsing. Slått av som standard, skrivebeskyttet med mindre skriving aktiveres separat, og krever forhåndsvisning + bekreftelseskode for hver endring.

Hvis du kobler den lokale MCP-serveren til en AI-klient (f.eks. Claude Code eller Codex), håndteres dataene du ber klienten hente i henhold til denne klientens og modellleverandørens egen personvernerklæring.
06

## Ingen reklame, ingen sporing, kjøp og applås

WorthTrail inneholder ingen reklame, ingen sporing på tvers av apper og ingen tredjeparts analyse-SDK-er.

Kjøp i appen og abonnementer behandles utelukkende av Apple StoreKit. Face ID og Touch ID håndteres av iOS/macOS uten tilgang til biometriske data. Passordlåsen lagrer kun en saltet kryptografisk hash.
07

## Sletting av data, oppdateringer og kontakt

Du fjerner alle lokale data ved å slette WorthTrail fra enheten. Synkroniserte data administreres eller slettes i Apples iCloud-innstillinger, og eksporterte sikkerhetskopier, Excel-, PDF- eller diagnostikkfiler der du lagret dem.

Denne erklæringen kan oppdateres ved endringer i appen. Ved spørsmål om personvern kan du bruke [Støttesiden](https://worthtrail.app/no/support/) eller skrive til [support@worthtrail.app](mailto:support@worthtrail.app).

Oppdatert 2026-12-12
