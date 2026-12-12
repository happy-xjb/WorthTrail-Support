[HTML](https://worthtrail.app/fi/guides/investment-performance/)

# Ymmärrä, mikä muutti omistuksiasi ja tuottoasi

WorthTrail näyttää, mitä omistat tänään ja miten salkkusi on kehittynyt ajan myötä. Alkuperäinen hankintameno ja hinnoitellut kaupat tukevat hankintamenoraportointia; päivittäiset tiedot ja rahavirrat muodostavat P&L-kalenterin ja tuottokäyrän.

## Myynnin vaikutus jäljelle jäävään omistukseen

Aloita 10 osakkeella, joiden kirjattu hankintahinta on 100 $ kappaleelta. Myy neljä hintaan 110 $ kappaleelta 2 $ myyntikululla. Ilman muita oikaisuja toteutunut voitto on 38 $. Jäljelle jää kuusi osaketta; 110 $ kurssilla niiden realisoitumaton voitto on 60 $. Myöhemmät kurssimuutokset vaikuttavat vain näihin kuuteen avoimeen osakkeeseen.

## Mistä löydät luvut

- Syötä alkumäärä ja hankintameno, ja kirjaa ostot ja myynnit todellisilla hinnoilla ja kuluilla. Pelkkä kappalemääräinen myynti ilman hintaa ei pysty laskemaan toteutunutta voittoa.
- Avaa Tuotto nähdäksesi kustannuserittelyn, P&L-kalenterin tai jakson tuottokäyrän. Varmista, että aikaväli ja rajaus vastaavat kysymystäsi.
- MCP:n kautta voit kutsua `get_cost_basis` hankintamenollisia omistuksia ja suljettuja tuloksia varten, tai `get_daily_earnings` kalenterin P&L-lukuihin. Käytä `get_performance`-työkalua parametrilla `range: 1M` kuukausinäkymää varten.

## Erota sijoitustuotto omista talletuksista

Talletus kasvattaa tilin saldoa, mutta tuottolaskenta oikaisee pääomavirrat. Nettovarallisuuden muutos voi sisältää myös velkoja ja valuuttakurssien liikkeitä. Tarkista aina perusvaluutta, hintahistoria ja raportointijakso lukuja täsmäyttäessäsi.

## Usein kysytyt kysymykset

### Miksi voittoluku puuttuu?

Omistuksilla ilman kirjattua hankintamenoa voi silti olla markkina-arvo, mutta hankintamenoraportti näyttää vain hankintamenolliset omistukset. Jakson muutos voi myös puuttua, jos historiaa ei vielä ole riittävästi.

Tarkistettu WorthTrail-versiolla 1.4.69 (iOS/iPadOS 17+ ja macOS 14+).

## Liittyvät oppaat

- [Näe eri välittäjien omistukset yhdessä käteisen ja velkojen kanssa](https://worthtrail.app/fi/guides/multi-account-portfolio/)
- [Kirjaa osake- ja rahastokaupat tekoälyavustajan avulla](https://worthtrail.app/fi/guides/ai-investment-tracker/)
- [Salkku, tuotto ja tilannekuvat](https://worthtrail.app/fi/mcp/tools/portfolio/)
- [Versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
