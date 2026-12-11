[HTML](https://worthtrail.app/fi/mcp/tools/transactions/)

# Arvopaperikaupat ja käteistapahtumat

Arvopaperikaupat ja käteistapahtumat. Käyttöoikeudet, parametrit, tulokset ja esimerkkikutsut. Tarkistettu versiolle v1.4.69. Lue [käyttöoikeuksia, vastauksia, virheitä ja uudelleenyrityksiä koskevat ohjeet](https://worthtrail.app/fi/mcp/tools/#protocol).

## Tämän sivun työkalut

- [`correct_holding`](https://worthtrail.app/fi/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/fi/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/fi/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/fi/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/fi/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/fi/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/fi/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/fi/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/fi/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/fi/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/fi/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/fi/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/fi/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/fi/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/fi/mcp/tools/transactions/#update_transaction)

## `correct_holding`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: päivätty korjaus todelliseen hallussapitomäärään tai sen välittäjän ilmoittamaan hintaan.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- |
| `asset_id` | string Pakollinen | Tila, alkaen list_positions. |
| `average_cost` | number Valinnainen | Keskimääräinen yksikköhinta omaisuuden valuutassa. minimum = 0 |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `diluted_cost` | number Valinnainen | Laimennettu yksikköhinta omaisuuserän valuutassa average_cost sijaan. minimum = 0 |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `quantity` | number Valinnainen | Määritettynä päivänä tosiasiallisesti omistettujen yksiköiden kokonaismäärä. Jos jätetään pois, määrä pysyy ennallaan ja vain kustannus korjataan. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "correct_holding",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 20,
    "average_cost": 125
  }
}
````

## `delete_transaction`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: tukikelpoisen osuuden, kassa- tai velatietueen poistaminen ja sen saldon uudelleenlaskenta. Tätä poistoa ei voi kumota.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Pakollinen | Alkaen list_transactions tai list_liability_transactions. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää sivutun portfolion laajuisen aikajanan, joka on suodatettu päivämäärän, omistuksen, vastuun, luokan tai lajin mukaan.

Tuloskentät (soveltuvin osin) · `records` · `next_offset`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- |
| `asset_id` | string Valinnainen | Vain tietueet, jotka liittyvät tähän omaisuuteen, avoimet tai suljetut. |
| `category` | string Valinnainen |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Valinnainen | Tänä päivänä tai sitä ennen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Valinnainen |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Valinnainen | Vain tallenteet, jotka sisältävät tämän vastuun. |
| `limit` | integer Valinnainen | Oletusarvo on 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valinnainen | Ohitettavat rivit seuraavalle sivulle. Oletusarvo on 0. minimum = 0 |
| `start_date` | string Valinnainen | Tämän päivän aikana tai sen jälkeen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_history",
  "arguments": {
    "start_date": "2026-06-01",
    "end_date": "2026-06-30"
  }
}
````

## `list_transactions`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää yhden tilan kaupat ja korjaukset tai yhden kassatilin kirjaukset, mukaan lukien tietuetunnukset.

Tuloskentät (soveltuvin osin) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Avoin tai suljettu säilytys- tai kassatili, alkaen list_positions tai list_closed_positions. |
| `limit` | integer Valinnainen | Oletusarvo on 50. maximum = 500 / minimum = 1 |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tarkistaa 1–100 tapahtumat toimitetussa tilauksessa. Tulos sisältää esikatselun jokaiselle riville tai validation_failed. Koko erä käyttää yhtä vahvistusta ja tuottaa yhden merkinnän agentin muutoslokiin.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- |
| `items` | array[object] Pakollinen | Luettelo toteutusjärjestyksessä olevista tapahtumista. Jokainen rivi vaatii type (cash_change, cash_interest, cash_fee, cash_transfer, buy tai sell) ja vastaavan yksittäisen työkalun parametrit. Jätä pois confirmation jokaisen rivin sisältä. maxItems = 100 / minItems = 1 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_batch_transactions",
  "arguments": {
    "items": [
      {
        "type": "buy",
        "asset_id": "00000000-0000-4000-8000-000000000001",
        "quantity": 5,
        "price": 80,
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "date": "2026-06-02"
      },
      {
        "type": "cash_fee",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 2,
        "date": "2026-06-03"
      },
      {
        "type": "cash_interest",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 4,
        "date": "2026-06-04"
      }
    ]
  }
}
````

## `record_buy`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Näyttää esikatselun osakeostosta tai vahvistetusta rahasto-osuuksien merkinnästä olemassa olevassa asemassa. Määritä toteutushinta kirjattaessa palkkioita tai suoritettaessa käteistilin kautta samassa valuutassa.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Tila, alkaen list_positions. |
| `quantity` | number Pakollinen | Osuuksia vaihdettiin. exclusiveMinimum = 0 |
| `cash_account_id` | string Valinnainen | Valinnainen käteistili samassa valuutassa, joka maksaa oston tai vastaanottaa myynnin. |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `fee` | number Valinnainen | Valinnainen transaktiopalkkio (palkkio/vero) sijoitusposition valuutassa. Lisää ostokustannusperusteeseen ja kassavirtaan; vähennetään realisoituneista myyntivoitoista ja käteisvaroista. Vaatii hintaa. minimum = 0 |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `price` | number Valinnainen | Valinnainen yksikköhinta sijoitusposition valuutassa. Ilman sitä sijoitusasema muuttuu, mutta sen keskihinta ei, eikä myynti kirjaa toteutunutta voittoa. Pakollinen cash_account_id kanssa. minimum = 0 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_buy",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 10,
    "price": 125,
    "fee": 1,
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "date": "2026-06-02T10:30:00-04:00"
  }
}
````

## `record_cash_change`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: käteistalletus tai -nosto tilin valuutassa. Käytä allekirjoitettua summaa.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Pakollinen | Allekirjoitettu summa tilin valuutassa. |
| `cash_account_id` | string Pakollinen | Kassatilin tunnus. Käytä list_positions ja valitse tietue painikkeella kind = cash. |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_cash_change",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 500
  }
}
````

## `record_cash_fee`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: erillinen investointikulu, joka vähennetään käteisestä. Tarjoa positiivinen maksusumma.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Pakollinen | Positiivinen maksusumma tilin valuutassa. exclusiveMinimum = 0 |
| `cash_account_id` | string Pakollinen | Sen tilin tunnus, jolta maksu on vähennetty. Käytä list_positions ja valitse tietue painikkeella kind = cash. |
| `asset_id` | string Valinnainen | Tämän maksun valinnainen hallussapito liittyy (esimerkiksi ADR-säilytysmaksuun). |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_cash_fee",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 2
  }
}
````

## `record_cash_interest`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: positiivinen korko hyvitetään käteisellä ja sisältyy sijoitustuottoihin.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Pakollinen | Positiivinen korkosumma tilin valuutassa. exclusiveMinimum = 0 |
| `cash_account_id` | string Pakollinen | Korolla hyvitetyn tilin tunnus. Käytä list_positions ja valitse tietue painikkeella kind = cash. |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_cash_interest",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 4
  }
}
````

## `record_cash_transfer`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: linkitetty käteissiirto tai FX-osuudet ja provisio. Toimituskohde etenee FX.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Pakollinen | Lähdetililtä lähtevä summa lähdevaluutassa. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Pakollinen | Tilille rahat jäävät. |
| `to_cash_account_id` | string Pakollinen | Tilille, jolle rahat saapuvat. |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `fee` | number Valinnainen | Valinnainen siirto tai FX provisio, joka maksetaan maksutilin valuutassa. Se lasketaan investointikuluksi ja kumoutuu siirrossa. minimum = 0 |
| `fee_account` | string Valinnainen | Tili veloitti maksun. Valuuttamuunnoksen oletusarvo on destination. Samassa valuutassa olevien siirtojen oletusarvo on source. source · destination |
| `fee_cash_account_id` | string Valinnainen | Valinnainen kolmannen osapuolen käteistili, joka maksaa maksun (esim. USD provisio HKD→CNY-vaihdosta). Ohittaa fee_account. |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `received_amount` | number Valinnainen | Määrä, joka saapuu kohdetilille sen valuutassa. Pakollinen valuuttojen välisiin vaihtoihin; jättää pois (tai täsmää summa) saman valuutan siirroissa. exclusiveMinimum = 0 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_cash_transfer",
  "arguments": {
    "from_cash_account_id": "00000000-0000-4000-8000-000000000002",
    "to_cash_account_id": "00000000-0000-4000-8000-000000000003",
    "amount": 100,
    "received_amount": 720
  }
}
````

## `record_corporate_action`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: split, käänteinen split tai bonusemissio kelpoisessa omistuksessa käyttäen ex-päivämäärää ja suhdetta.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Listattu tila, alkaen list_positions. |
| `denominator` | integer Pakollinen | Osakkeiden lukumäärä ennen yritystoimintaa: 1 a 3-for-1 jakaa, 5 a 1-for-5 käänteinen jako tai 10 varten 2 bonusosakkeita per 10 pidetään. Täytyy erota numerator. minimum = 1 |
| `ex_date` | string Pakollinen | Ex-päivämäärä (YYYY-MM-DD), jolloin split- tai bonusemissio astuu voimaan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Pakollinen | Toiminnan jälkeiset osuudet (esim. 3 a 3-for-1 jakaa, 1 a 1-for-5 käänteinen jako, 12 varten 10-for-2 bonus). minimum = 1 |
| `kind` | string Valinnainen | Valinnainen yritystoimintatyyppi. Oletusarvo on split, jos numerator > denominator, muuten reverse_split. split · reverse_split · bonus_issue |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_corporate_action",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "ex_date": "2026-06-02",
    "numerator": 3,
    "denominator": 1
  }
}
````

## `record_sell`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Näyttää esikatselun osakkeiden myynnistä tai rahasto-osuuksien lunastuksesta. Määrä ei voi ylittää hallussa olevia yksiköitä. Jos määrität toteutushinnan ja kustannus on tiedossa, työkalu laskee toteutuneen voiton tai tappion.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Tila, alkaen list_positions. |
| `quantity` | number Pakollinen | Osuuksia vaihdettiin. exclusiveMinimum = 0 |
| `cash_account_id` | string Valinnainen | Valinnainen käteistili samassa valuutassa, joka maksaa oston tai vastaanottaa myynnin. |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `fee` | number Valinnainen | Valinnainen transaktiopalkkio (palkkio/vero) sijoitusposition valuutassa. Lisää ostokustannusperusteeseen ja kassavirtaan; vähennetään realisoituneista myyntivoitoista ja käteisvaroista. Vaatii hintaa. minimum = 0 |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `price` | number Valinnainen | Valinnainen yksikköhinta sijoitusposition valuutassa. Ilman sitä sijoitusasema muuttuu, mutta sen keskihinta ei, eikä myynti kirjaa toteutunutta voittoa. Pakollinen cash_account_id kanssa. minimum = 0 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_sell",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 3,
    "price": 130,
    "fee": 1
  }
}
````

## `record_unit_yield`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: tulot, jotka on saatu lisäomistusosuuksina.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Tila, alkaen list_positions. |
| `quantity` | number Pakollinen | Yksiköt vastaanotettu. exclusiveMinimum = 0 |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_unit_yield",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 0.5
  }
}
````

## `update_cash_transaction`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: tuetun kassamerkinnän tai linkitetyn FX-siirron muokkaaminen. Kelvolliset kentät riippuvat sen lajista.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Pakollinen | Käteistulotunnus osoitteesta list_transactions. |
| `amount` | number Valinnainen | Uusi summa kirjauksen valuutassa. Käytä arvossa manualAdjustment allekirjoitettua summaa. Käytä arvossa openingBalance nollaa tai positiivista määrää. Siirrot ja valuutanvaihdot vaativat positiivisen summan. |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `fee` | number | null Valinnainen | Vain siirroissa tai FX vaihdoissa: uusi maksusumma maksutilin valuutassa; null tai 0 poistaa liitteenä olevan maksun. minimum = 0 |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `received_amount` | number Valinnainen | Vain valuuttojen välisissä FX-vaihdoissa: uusi summa vastaanotettu kohdevaluutassa. exclusiveMinimum = 0 |
| `sent_amount` | number Valinnainen | Vain valuuttojen välisissä FX-vaihdoissa: uusi summa lähetetään lähdevaluutassa. exclusiveMinimum = 0 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "update_cash_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "amount": 480
  }
}
````

## `update_transaction`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun ennen kuin se tallentaa seuraavan muutoksen: kaupan muokkaaminen, pitokorjaus tai yksikkötuotto. Muokattavat kentät riippuvat tietueen tyypistä.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Pakollinen | Osto-, myynti- tai pitokorjaus alkaen list_transactions. |
| `action` | string Valinnainen | Jos jätetään pois, nykyinen kaupan suunta säilyy. Jätä tämä kenttä pois sijainnin korjausta varten. buy · sell |
| `average_cost` | number | null Valinnainen | Holding-korjauksen keskimääräinen yksikköhinta; null jättää sen määritettäväksi markkinahintaan. Vain sijoitusaseman korjausta varten. minimum = 0 |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `fee` | number | null Valinnainen | Transaktiopalkkio omaisuuserän valuutassa; null tai 0 tyhjentää sen. Oletuksena nykyinen maksu. Ei sijoitusaseman korjaukseen. minimum = 0 |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `price` | number | null Valinnainen | Yksikköhinta omaisuuserän valuutassa; null tyhjentää sen. Oletusarvo on nykyinen hinta. Ei sijoitusaseman korjaukseen. minimum = 0 |
| `quantity` | number Valinnainen | Kaupan yksiköt (nollan yläpuolella) tai sijoitusasema korjaus asettaa. Oletusarvo on nykyinen. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "update_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "quantity": 4,
    "price": 120
  }
}
````

## Aiheeseen liittyvät oppaat

- [MCP-työkalujen viiteopas](https://worthtrail.app/fi/mcp/tools/)
- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Salkun ja MCP:n versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
