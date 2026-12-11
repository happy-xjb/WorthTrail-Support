[HTML](https://worthtrail.app/fi/guides/ai-investment-tracker/)

# Kirjaa osake- ja rahastokaupat tekoälyavustajalla

Kerro yhdistetylle avustajalle, mitä ostit tai myit. WorthTrail löytää vaikutuksen sijoituspäiväkirjaasi ja palauttaa esikatselun. Sinä päätät, tallennatko sen. Tuloksena oleva omistus on käteisen, talletusten ja nettovarallisuuden rinnalla.

## Aloita kaupan vahvistuksesta

Osakeostoa varten tarvitset sijoitusaseman, kaupantekopäivän ja osakkeiden lukumäärän. Sisällytä täyttöhinta ja provisio kustannusten seuraamiseksi. Jos kyseessä on sijoitusrahasto, käytä vahvistuksessa vahvistettuja osuuksia ja kaupankäyntiä NAV. Pelkästään pankistasi veloitettu summa voi sisältää maksun tai kattaa tilauksen, joka odottaa edelleen kohdentamista.

## Lauseesta tallennettuun kauppaan

- Ota Agenttien käyttöoikeus käyttöön kohdassa WorthTrail ja yhdistä asiakkaasi. Pyydä sitä listaamaan paikat. Yhdistä symboli, valuutta ja tilitunniste. Jos kyseessä on uusi tila, määritä ensin sen avausasema.
- Jos haluat olemassa olevan USD-aseman, kokeile ”Tallenna kesäkuun 2 10 osakkeen ostoni hintaan 125 dollaria 1 dollarin välityspalkkiolla. Näytä ensin esikatselu.” Välittäjä käyttää numeroa `record_buy` tilatunnuksesi, määrän, hinnan, maksun ja päivämäärän kanssa. Yhdistetyn kassatilin on oltava kohdassa USD.
- Tarkista 10-osakkeen korotus ja maksu. Kantaosakkeilla ja sidottuilla maksuilla kassavirta on 1,251 dollaria. Hyväksy keskustelussa. Asiakassovellus toistaa puhelun vahvistuskoodilla. Tarkista merkintä painikkeella `list_transactions`.

## Rahasto-osuuksien osto ja lunastus

Olemassa olevan CNY rahaston kohdalla "Tilaa 800 vahvistettuja osuuksia hintaan NAV 1.25, ¥2 maksulla" on kohdistettu osoitteeseen `record_buy`. “Lunasta 300 yksikköä osoitteessa NAV 1.30, maksu ¥1” karttaa `record_sell`. Ilmoita todelliset toteutuspäivät. Tarkista nämä erikseen tai pyydä yhden erän esikatselu. Myynti vaatii riittävästi yksiköitä kaupantekopäivänä.

## Usein kysytyt kysymykset

### Voiko avustajani lukea kuvakaappauksen?

Se riippuu asiakassovelluksesta ja tiedostomuodosta. Pyydä sitä purkamaan luonnostaulukko ja merkitsemään lukukelvottomat kentät. WorthTrail MCP vastaanottaa jäsennellyt argumentit. Sovelluksen erillinen kuvakaappausten maahantuoja luo omistuksia.

### Tekeekö se live-tilauksen?

Ei. Muutos päivittää henkilökohtaisen kirjanpitosi. Lainaukset voivat päivittää itsenäisesti. Välittäjäkirjautuminen ja tilauksen reititysyhteys ovat tämän työnkulun ulkopuolella.

Natiivitapahtumaerät saapuivat Macille vuonna 1.4.64. iPhone ja iPad LAN-istunnot saapuivat vuonna 1.4.65. Säännöt tarkistettu 1.4.69 mukaan.

## Aiheeseen liittyvät oppaat

- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Kirjaa tiliotteen kaupat yhtenä eränä](https://worthtrail.app/fi/guides/bulk-investment-transactions/)
- [Selvitä, miten omistukset ja tuotto ovat muuttuneet](https://worthtrail.app/fi/guides/investment-performance/)
- [Arvopaperikaupat ja käteistapahtumat](https://worthtrail.app/fi/mcp/tools/transactions/)
- [Salkun ja MCP:n versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
