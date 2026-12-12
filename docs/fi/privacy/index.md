[HTML](https://worthtrail.app/fi/privacy/)

Tietosuoja-arkkitehtuuri

# Tietosuojakäytäntö

WorthTrail on rakennettu niin, että koko nettovarallisuutesi pysyy omilla laitteillasi ja henkilökohtaisessa iCloudissasi — ei koskaan kehittäjän palvelimella.
Voimaantulopäivä: 27. marraskuuta 2026 Koskee WorthTrailia iPhonessa, iPadissa ja Macissa [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) Ei pankkitunnuksia Ei Plaidia eikä pankkikirjautumista Paikallinen ensin Vain SwiftData & yksityinen iCloud Ei seurantaa Ei mainoksia eikä analytiikka-SDK:ita Sinun hallinnassasi Salatut varmuuskopiot & helppo poisto

## Tietovirta yhdellä silmäyksellä

Missä kukin tietoluokka sijaitsee ja poistuuko se koskaan laitteeltasi.

| Tietoluokka | Sijainti | Lähetetään kehittäjälle? | Lähetetään kolmansille? |
| --- | --- | --- | --- |
| Salkku & kirjanpito Omaisuuserät, määrät, hankintameno, velat, tapahtumat, tunnisteet, muistiinpanot, tilannekuvat | Laitteesi (SwiftData) & valinnainen yksityinen iCloud (CloudKit) | Ei koskaan | Vain Apple iCloud jos otat synkronoinnin käyttöön |
| Kurssit & valuuttakurssit Hakusanat, symbolit, lähdetunnukset, valuuttakoodit | Tilapäinen verkkopyyntö | Ei koskaan | Vain käyttöön ottamillesi markkinatietolähteille |
| Kuvakaappaustuonti (OCR) Valitsemasi välittäjän kuvakaappaukset | Käsitellään paikallisesti Apple Visionilla | Ei koskaan | Ei koskaan |
| Widgetit & sovelluslukko Näyttöyhteenveto, Face ID, pääsykoodi | Yksityinen App Group & Avainnippu (vain suolattu tiiviste) | Ei koskaan | Ei koskaan |
| Paikallinen MCP-palvelin Paikallisten AI-asiakkaiden kyselyt (pois päältä oletuksena) | Vain Mac-loopback `127.0.0.1` tai yksityinen iOS-/iPadOS-lähiverkkoistunto | Ei koskaan | Vain itse yhdistämällesi tekoälyasiakkaalle |
| Salattu diagnostiikka `.wtdiag`-tiedosto (vain omasta viennistäsi) | Paikallisesti kunnes lähetät sen itse | Vain jos lähetät sen tukeen | Ei koskaan |
01

## Laitteellesi tallennetut tiedot

WorthTrail tallentaa omaisuuserät, määrät, hankintamenot, velat, omistusmuutokset, osingot, toistuvat suunnitelmat, tunnisteet, muistiinpanot, asetukset ja historiatilannekuvat paikallisesti laitteellesi Apple SwiftDatalla.

Kehittäjä ei ylläpidä taustapalvelinta, joka vastaanottaisi, tallentaisi tai tarkastelisi salkkuasi, eikä WorthTrail vaadi käyttäjätiliä.
02

## Valinnainen yksityinen iCloud-synkronointi

Jos otat iCloud-synkronoinnin käyttöön, tietosi synkronoidaan yksinomaan Apple-tiliisi liitetyn henkilökohtaisen yksityisen Apple CloudKit -tietokannan kautta.

Kehittäjällä ei ole pääsyä yksityiseen CloudKit-tietokantaasi. Synkronoituja tietoja suojaa Apple iCloudin tietoturva- ja tietosuoja-arkkitehtuuri.
03

## Markkinatietojen ja valuuttakurssien tarjoajat

Kun haet kohdetta tai päivität kursseja ja valuuttakursseja, WorthTrail lähettää vain tarvittavan hakutermin, symbolin, lähdetunnuksen ja valuutan niille palveluntarjoajille, jotka olet ottanut käyttöön kohdassa Asetukset > Tietolähteet ja tila.

Nämä tarjoajat (esim. Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE ja ExchangeRate-API) voivat saada IP-osoitteesi ja tavanomaiset verkkometatiedot omien tietosuojakäytäntöjensä mukaisesti. WorthTrail ei koskaan lähetä määriäsi, hankintamenoasi tai saldojasi.
04

## Paikallinen OCR, widgetit, varmuuskopiot ja diagnostiikka

Kuvakaappausten massatuonti (OCR): valitsemasi kuvat tunnistetaan paikallisesti laitteellasi Applen Vision-kehyksellä eikä niitä ladata WorthTrailin palvelimille.

Widgetit: lukevat vain näyttämiseen tarvittavan yhteenvedon yksityisestä App Group -säiliöstä. Tietosuojawidget ei sisällä rahasummia.

Paikalliset varmuuskopiot & diagnostiikka: salasanasuojatut varmuuskopiot salataan laitteella ennen vientiä. Valinnaiset `.wtdiag`-diagnostiikkatiedostot luodaan vain pyynnöstäsi ja salataan ennen sovelluksesta poistumista.
05

## Paikallinen MCP-palvelin (iPhone, iPad & Mac)

WorthTrail sisältää valinnaisen paikallisen Streamable HTTP MCP -palvelimen, joka todennetaan Apple-avainnippuun tallennetulla Bearer-tunnuksella. Macissa se sidotaan tiukasti osoitteeseen `127.0.0.1` (localhost); iPhonessa ja iPadissa se toimii vain etualan lähiverkkoistuntona yksityisessä Wi-Fi-verkossa tai Oma hotspotissa, torjuu ulkoiset osoitteet ja katkaisee yhteyden taustalla tai lukittaessa. Oletuksena pois päältä, vain luku ilman erillistä lupaa ja vaatii esikatselun sekä vahvistuskoodin jokaiselle muutokselle.

Jos yhdistät paikallisen MCP-palvelimen tekoälyasiakkaaseen (kuten Claude Code tai Codex), asiakkaan noutamia tietoja käsitellään kyseisen asiakkaan ja mallintarjoajan oman tietosuojakäytännön mukaisesti.
06

## Ei mainoksia, ei seurantaa, ostot ja sovelluslukko

WorthTrail ei sisällä mainoksia, sovellusten välistä seurantaa eikä kolmannen osapuolen analytiikka-SDK:ita.

Sovelluksen sisäiset ostot ja tilaukset käsittelee yksinomaan Apple StoreKit. Face ID:tä ja Touch ID:tä hallinnoi iOS/macOS ilman pääsyä biometrisiin tietoihin. Pääsykoodilukko tallentaa laitteelle vain suolatun kryptografisen tiivisteen.
07

## Tietojen poistaminen, päivitykset ja yhteydenotto

Voit poistaa kaikki paikalliset tiedot poistamalla WorthTrailin laitteeltasi. Synkronoidut tiedot hallitaan tai poistetaan Applen iCloud-asetuksista, ja viedyt varmuuskopiot, Excel-, PDF- tai diagnostiikkatiedostot tallennuspaikastaan.

Tätä käytäntöä voidaan päivittää sovelluksen ominaisuuksien muuttuessa. Tietosuojakysymyksissä ota yhteyttä [Tukisivun](https://worthtrail.app/fi/support/) kautta tai sähköpostitse osoitteeseen [support@worthtrail.app](mailto:support@worthtrail.app).

Päivitetty 2026-12-12
