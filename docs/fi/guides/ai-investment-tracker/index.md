[HTML](https://worthtrail.app/fi/guides/ai-investment-tracker/)

# Kirjaa osake- ja rahastokaupat tekoälyavustajan avulla

Kerro yhdistetylle avustajalle, mitä ostit tai myit. WorthTrail laskee vaikutuksen sijoituspäiväkirjaasi ja palauttaa esikatselun. Sinä päätät, tallennetaanko kirjaus. Päivitetty omistus näkyy kassatiliesi, määräaikaistalletustesi ja velkojesi rinnalla nettovarallisuudessa.

## Aloita kauppalaskelmasta

Osakeostoon tarvitset omistuksen, kauppapäivän ja osakkeiden määrän. Lisää toteutushinta ja välityspalkkio hankintamenon seurantaa varten. Sijoitusrahastossa käytä vahvistuksessa mainittua osuusmäärää ja toteutunutta osuuden arvoa (NAV). Pelkkä pankkitililtä veloitettu summa voi jo sisältää kulun tai liittyä vielä vahvistamattomaan toimeksiantoon.

## Yhdestä lauseesta kirjattuun kauppaan

- Ota Agenttien käyttöoikeus käyttöön WorthTrailissa ja yhdistä asiakasohjelmasi. Pyydä sitä listaamaan omistuksesi ja tarkista tunnus, valuutta ja tilitunniste. Jos kyseessä on uusi omistus, luo ensin sen avauspositio.
- Olemassa olevalle USD-omistukselle voit kokeilla: ”Kirjaa 2. kesäkuuta tekemäni osto: 10 osaketta hintaan 125 $, välityspalkkio 1 $. Näytä esikatselu ensin.” Agentti kutsuu työkalua `record_buy` omistuksen tunnisteella, määrällä, hinnalla, kululla ja päivämäärällä. Linkitetyn kassatilin on oltava USD-määräinen.
- Tarkista 10 osakkeen lisäys ja kulu. Tavallisilla osakkeilla ja linkitetyllä kassatilillä kassavirta ulos on 1 251 $. Hyväksy kirjaus keskustelussa, jolloin asiakasohjelma toistaa kutsun vahvistuskoodin kanssa. Tarkista kirjaus komennolla `list_transactions`.

## Rahaston merkintä ja lunastus

Olemassa olevalle CNY-rahastolle ”Merkitse 800 vahvistettua osuutta arvolla 1,25, kulu 2 ¥” vastaa kutsua `record_buy`. ”Lunasta 300 osuutta arvolla 1,30, kulu 1 ¥” vastaa kutsua `record_sell`. Ilmoita todelliset toteutuspäivät. Voit tarkistaa ne erikseen tai pyytää yhden eräesikatselun. Myynti edellyttää riittävää osuusmäärää kauppapäivänä.

## Usein kysytyt kysymykset

### Osaako avustajani lukea kuvakaappauksen?

Se riippuu asiakasohjelmasta ja tiedostomuodosta. Pyydä sitä poimimaan luonnostaulukko ja merkitsemään epäselvät kentät. WorthTrail MCP vastaanottaa jäsenneltyjä parametreja; suoraan kuvakaappauksista omistuksia luo sovelluksen oma laitteella toimiva kuvakaappaustuonti.

### Lähettääkö tämä oikean pörssitoimeksiannon?

Ei. Muutos päivittää ainoastaan henkilökohtaista kirjanpitoasi. Markkinahinnat päivittyvät itsenäisesti. Välittäjäkirjautuminen ja toimeksiantojen reititys eivät kuulu tähän työnkulkuun.

Natiivit tapahtumaerät tulivat Maciin versiossa 1.4.64 ja iPhonen sekä iPadin lähiverkkoistunnot versiossa 1.4.65. Säännöt tarkistettu versiolle 1.4.69.

## Liittyvät oppaat

- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Kirjaa historiallisten kauppojen tiliote yhdessä tarkistetussa erässä](https://worthtrail.app/fi/guides/bulk-investment-transactions/)
- [Ymmärrä, mikä muutti omistuksiasi ja tuottoasi](https://worthtrail.app/fi/guides/investment-performance/)
- [Sijoitustapahtumat ja kassatilit](https://worthtrail.app/fi/mcp/tools/transactions/)
- [Versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
