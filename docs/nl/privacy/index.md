[HTML](https://worthtrail.app/nl/privacy/)

Privacyarchitectuur

# Privacybeleid

WorthTrail is zo ontworpen dat uw volledige nettovermogen op uw eigen apparaten en persoonlijke iCloud blijft — nooit op een server van de ontwikkelaar.
Ingangsdatum: 27 november 2026 Van toepassing op WorthTrail voor iPhone, iPad en Mac [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) Geen banklogin Geen Plaid of bankinloggegevens Local-first Alleen SwiftData & privé iCloud Geen tracking Geen advertenties of analyse-SDK's Eigen regie Versleutelde back-ups & verwijdering

## Gegevensstroom in één oogopslag

Waar elke categorie gegevens staat en of deze ooit uw apparaat verlaat.

| Gegevenscategorie | Waar opgeslagen | Naar ontwikkelaar? | Naar derden? |
| --- | --- | --- | --- |
| Portefeuille & overzicht Bezittingen, aantallen, aankoopwaarde, schulden, transacties, labels, notities, snapshots | Uw apparaat (SwiftData) & optioneel privé iCloud (CloudKit) | Nooit | Alleen Apple iCloud als u sync aanzet |
| Koersen & wisselkoersen Zoektermen, symbolen, bron-ID's, valutacodes | Tijdelijk netwerkverzoek | Nooit | Alleen naar door u ingeschakelde bronnen |
| Schermafbeelding-import (OCR) Door u gekozen brokerschermafbeeldingen | Volledig lokaal via Apple Vision | Nooit | Nooit |
| Widgets & vergrendeling Weergavesamenvatting, Face ID, wachtwoord | Privé App Group & Sleutelhanger (alleen gezouten hash) | Nooit | Nooit |
| Lokale MCP-server Vragen van lokale AI-clients (standaard uit) | Alleen Mac-loopback `127.0.0.1` of privé iOS-/iPadOS-LAN-sessie | Nooit | Alleen naar de door u gekoppelde AI-client |
| Versleutelde diagnose `.wtdiag`-bestand (alleen bij eigen export) | Lokaal tot u het zelf mailt | Alleen als u het naar support stuurt | Nooit |
01

## Gegevens opgeslagen op uw apparaat

WorthTrail slaat uw bezittingen, aantallen, aankoopwaarde, schulden, positiewijzigingen, dividenden, beleggingsplannen, labels, notities, instellingen en historische snapshots lokaal op via Apple SwiftData.

De ontwikkelaar exploiteert geen server die uw portefeuille ontvangt, opslaat of inziet, en WorthTrail vereist geen gebruikersaccount.
02

## Optionele privé iCloud-synchronisatie

Als u iCloud-synchronisatie inschakelt, worden gegevens uitsluitend gesynchroniseerd via uw persoonlijke privé Apple CloudKit-database gekoppeld aan uw Apple Account.

De ontwikkelaar heeft geen toegang tot uw privé CloudKit-database. Gesynchroniseerde gegevens vallen onder de beveiligings- en privacyarchitectuur van Apple iCloud.
03

## Aanbieders van marktgegevens en wisselkoersen

Wanneer u een belegging zoekt of koersen en wisselkoersen ververst, stuurt WorthTrail uitsluitend de benodigde zoekterm, het symbool, de bron-ID en de gevraagde valuta naar de aanbieders die u hebt ingeschakeld onder Instellingen > Gegevensbronnen.

Deze aanbieders (zoals Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE en ExchangeRate-API) kunnen uw IP-adres en standaard netwerkgegevens ontvangen volgens hun eigen privacybeleid. WorthTrail stuurt nooit uw aantallen, aankoopwaarde of saldi.
04

## Lokale OCR, widgets, back-ups en diagnose

Bulkimport via schermafbeelding (OCR): geselecteerde afbeeldingen worden lokaal op uw apparaat herkend met Apple Vision en nooit geüpload naar WorthTrail-servers.

Widgets: lezen alleen de benodigde samenvatting via de privé App Group-container. De privacywidget bevat geen bedragen.

Lokale back-ups & diagnose: wachtwoordbeveiligde back-ups worden voor export lokaal versleuteld. Optionele `.wtdiag`-bestanden worden alleen op uw verzoek aangemaakt en voor verzending versleuteld.
05

## Lokale MCP-server (iPhone, iPad & Mac)

WorthTrail bevat een optionele lokale Streamable HTTP MCP-server met Bearer-token in je Apple Sleutelhanger. Op Mac bindt hij strikt aan `127.0.0.1` (localhost); op iPhone en iPad draait hij alleen als voorgrond-LAN-sessie op privé-wifi of persoonlijke hotspot, weigert externe IP’s en verbreekt automatisch op de achtergrond of bij vergrendeling. Standaard uitgeschakeld, alleen-lezen tenzij apart geactiveerd en met tweestapsbevestiging voor elke wijziging.

Als u deze lokale server koppelt aan een AI-client (zoals Claude Code of Codex), vallen de gegevens die u door die client laat opvragen onder het privacybeleid van die client en modelaanbieder.
06

## Geen advertenties, geen tracking, aankopen en app-vergrendeling

WorthTrail bevat geen advertenties, geen cross-app tracking en geen analyse-SDK's van derden.

In-app aankopen en abonnementen worden uitsluitend verwerkt door Apple StoreKit. Face ID en Touch ID worden afgehandeld door iOS/macOS zonder toegang tot biometrische gegevens. De wachtwoordvergrendeling slaat uitsluitend een gezouten cryptografische hash op.
07

## Gegevens verwijderen, wijzigingen en contact

U verwijdert alle lokale gegevens door WorthTrail van uw apparaat te verwijderen. Gesynchroniseerde gegevens beheert of verwijdert u via de Apple iCloud-instellingen, en geëxporteerde back-ups, Excel-, PDF- of diagnosebestanden waar u ze hebt opgeslagen.

Dit beleid kan worden bijgewerkt bij functiewijzigingen. Voor privacyvragen kunt u terecht op de [Ondersteuningspagina](https://worthtrail.app/nl/support/) of mailen naar [support@worthtrail.app](mailto:support@worthtrail.app).

Bijgewerkt op 2026-12-12
