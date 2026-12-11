[HTML](https://worthtrail.app/fi/mcp/tools/assets/)

# Omistukset, tilit ja tagit

Omistukset, tilit ja tagit. Käyttöoikeudet, parametrit, tulokset ja esimerkkikutsut. Tarkistettu versiolle v1.4.69. Lue [käyttöoikeuksia, vastauksia, virheitä ja uudelleenyrityksiä koskevat ohjeet](https://worthtrail.app/fi/mcp/tools/#protocol).

## Tämän sivun työkalut

- [`add_cash_account`](https://worthtrail.app/fi/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/fi/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/fi/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/fi/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/fi/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/fi/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/fi/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/fi/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/fi/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/fi/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/fi/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/fi/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/fi/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/fi/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/fi/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/fi/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/fi/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: kassatili, jossa on alkusaldo ja valuutta. Sitoumus palauttaa asset_id.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- |
| `balance` | number Pakollinen | Saldo kyseisessä valuutassa. |
| `currency` | string Pakollinen | ISO-valuuttakoodi, kuten CNY tai USD. |
| `name` | string Pakollinen | Tilin nimi. maxLength = 100 / minLength = 1 |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `notes` | string Valinnainen | Valinnaiset huomautukset näkyvät kohdassa WorthTrail. maxLength = 500 |
| `tags` | object Valinnainen | Valinnaiset tunnisteet muodossa {"tag group": "tag"}, nimen tai tunnuksen mukaan osoitteesta list_tags; null tyhjentää ryhmän ja pois jätetyt ryhmät säilyttävät tunnisteensa. Ryhmä tai tunniste, jota ei vielä ole, luodaan ensin painikkeella save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "add_cash_account",
  "arguments": {
    "name": "Broker A cash",
    "currency": "USD",
    "balance": 2500
  }
}
````

## `add_manual_asset`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: manuaalisesti arvostetun omaisuuden luominen. Vastaus sisältää asset_id on commit.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Pakollinen | ISO-valuuttakoodi. |
| `name` | string Pakollinen | Omaisuuden nimi. maxLength = 100 / minLength = 1 |
| `price` | number Pakollinen | Nykyinen arvo yksikköä kohti. exclusiveMinimum = 0 |
| `quantity` | number Pakollinen | Otetut yksiköt; 1 yhdelle tuotteelle. exclusiveMinimum = 0 |
| `average_cost` | number Valinnainen | Valinnainen yksikköhinta. minimum = 0 |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `notes` | string Valinnainen | Valinnaiset huomautukset näkyvät kohdassa WorthTrail. maxLength = 500 |
| `symbol` | string Valinnainen | Valinnainen lyhyt koodi; oletuksena on nimi. maxLength = 20 |
| `tags` | object Valinnainen | Valinnaiset tunnisteet muodossa {"tag group": "tag"}, nimen tai tunnuksen mukaan osoitteesta list_tags; null tyhjentää ryhmän ja pois jätetyt ryhmät säilyttävät tunnisteensa. Ryhmä tai tunniste, jota ei vielä ole, luodaan ensin painikkeella save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "add_manual_asset",
  "arguments": {
    "name": "Property",
    "currency": "USD",
    "quantity": 1,
    "price": 200000
  }
}
````

## `add_market_asset`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: lainatun sijainnin avaaminen hakutuloksesta, mukaan lukien olemassa olevat symboliosumat. Vastaus sisältää asset_id on commit.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number Pakollinen | Yksiköt pidetty. exclusiveMinimum = 0 |
| `result_id` | string Pakollinen | Alkaen search_assets, kuten yahooFinance-ETN. |
| `allow_duplicate` | boolean Valinnainen | Oletusarvo on false, mikä hylkää jo pidetyn listauksen. true lisää erillisen sijainnin samalle listalle, esimerkiksi toisen tilin. |
| `average_cost` | number Valinnainen | Valinnainen keskimääräinen yksikköhinta omaisuuden valuutassa. Ilman sitä kustannuksia tai voittoa ei seurata. Vaaditaan cash_account_id kanssa, jossa se on ostohinta. minimum = 0 |
| `cash_account_id` | string Valinnainen | Valinnainen käteistili samassa valuutassa, jolla se maksoi. |
| `date` | string Valinnainen | Kun aloitit pitämään omaisuutta: ISO 8601 tai YYYY-MM-DD keskipäivällä paikallista aikaa. Oletusarvo tähän hetkeen. |
| `fee` | number Valinnainen | Valinnainen avausmaksu omaisuuden valuutassa. Lisää alkuperäisen kustannusperusteen ja kassavirran. Vaatii average_cost. minimum = 0 |
| `name` | string Valinnainen | Valinnainen nimi näytettäväksi markkinanimen sijaan. maxLength = 100 |
| `notes` | string Valinnainen | Valinnaiset huomautukset näkyvät kohdassa WorthTrail. maxLength = 500 |
| `tags` | object Valinnainen | Valinnaiset tunnisteet muodossa {"tag group": "tag"}, nimen tai tunnuksen mukaan osoitteesta list_tags; null tyhjentää ryhmän ja pois jätetyt ryhmät säilyttävät tunnisteensa. Ryhmä tai tunniste, jota ei vielä ole, luodaan ensin painikkeella save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "add_market_asset",
  "arguments": {
    "result_id": "yahooFinance-ETN",
    "quantity": 5,
    "average_cost": 80
  }
}
````

## `add_market_assets`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tarkistukset ennen 50 noteeratun avausaseman tallentamista. Onnistunut toimitus palauttaa asset_ids. Hylätty esikatselu palauttaa tilan hylätty ja tuotetiedot ilman koodia.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] Pakollinen |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Pakollinen | Yksiköt pidetty. exclusiveMinimum = 0 |
| `items[].result_id` | string Pakollinen | Alkaen search_assets, kuten yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Valinnainen | Oletusarvo on false, mikä hylkää jo pidetyn listauksen. true lisää erillisen sijainnin samalle listalle, esimerkiksi toisen tilin. |
| `items[].average_cost` | number Valinnainen | Valinnainen keskimääräinen yksikköhinta omaisuuden valuutassa. Ilman sitä kustannuksia tai voittoa ei seurata. Vaaditaan cash_account_id kanssa, jossa se on ostohinta. minimum = 0 |
| `items[].cash_account_id` | string Valinnainen | Valinnainen käteistili samassa valuutassa, jolla se maksoi. |
| `items[].date` | string Valinnainen | Kun aloitit pitämään omaisuutta: ISO 8601 tai YYYY-MM-DD keskipäivällä paikallista aikaa. Oletusarvo tähän hetkeen. |
| `items[].fee` | number Valinnainen | Valinnainen avausmaksu omaisuuden valuutassa. Lisää alkuperäisen kustannusperusteen ja kassavirran. Vaatii average_cost. minimum = 0 |
| `items[].name` | string Valinnainen | Valinnainen nimi näytettäväksi markkinanimen sijaan. maxLength = 100 |
| `items[].notes` | string Valinnainen | Valinnaiset huomautukset näkyvät kohdassa WorthTrail. maxLength = 500 |
| `items[].tags` | object Valinnainen | Valinnaiset tunnisteet muodossa {"tag group": "tag"}, nimen tai tunnuksen mukaan osoitteesta list_tags; null tyhjentää ryhmän ja pois jätetyt ryhmät säilyttävät tunnisteensa. Ryhmä tai tunniste, jota ei vielä ole, luodaan ensin painikkeella save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "add_market_assets",
  "arguments": {
    "items": [
      {
        "result_id": "yahooFinance-ETN",
        "quantity": 5,
        "average_cost": 80
      }
    ]
  }
}
````

## `close_position`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: koko aseman sulkeminen, valinnaisesti käteisen maksu. Sen sulkemispäivän tulee sisältää aikaisemmat kaupat.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Avoin positio (ei käteistä tai määräaikaistalletusta), alkaen list_positions. |
| `cash_account_id` | string Valinnainen | Valinnainen käteistili samassa valuutassa, johon tuotot maksetaan. |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `fee` | number Valinnainen | Valinnainen transaktiomaksu positioiden sulkemisesta, positioiden valuutassa. minimum = 0 |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `price` | number Valinnainen | Yksikköhinta; oletushinta on nykyinen. minimum = 0 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "close_position",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 130
  }
}
````

## `delete_asset`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun ennen kuin se tallentaa seuraavan muutoksen: sijoitusaseman, kassatilin tai talletuksen ja sen historian pysyvä poistaminen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Alkaen list_positions. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: yhden manuaalisen hinnan poistaminen, joka tunnistetaan sen omaisuuden ja tietueen tunnuksella.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Manuaalisesti arvostettu omaisuus. |
| `record_id` | string Pakollinen | Alkaen list_asset_prices. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "delete_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "record_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `delete_tag_group`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: ryhmän poistaminen ja sen tunnisteiden poistaminen omistuksista ja veloista. Tätä ei voi kumota.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string Pakollinen | Alkaen list_tags. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää hintahistorian ja tietuetunnukset manuaalisesti arvostetulle omaisuudelle.

Tuloskentät (soveltuvin osin) · `asset` · `currency` · `current_price` · `prices`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Manuaalisesti arvostettu omaisuus, alkaen list_positions. |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää suljetut positiot ja selvitetyt talletukset sulkemispäivillä ja käytettävissä olevilla toteutuneilla tuloksilla.

Tuloskentät (soveltuvin osin) · `positions` · `next_offset`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- |
| `end_date` | string Valinnainen | Suljettu tai ennen tätä päivää. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valinnainen | Oletusarvo on 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valinnainen | Ohitettavat rivit seuraavalle sivulle. Oletusarvo on 0. minimum = 0 |
| `start_date` | string Valinnainen | Suljettu tänä päivänä tai sen jälkeen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää sivutut historiatiedot poistetuista varoista ja veloista sekä niihin liittyvistä tietueista.

Tuloskentät (soveltuvin osin) · `records` · `next_offset`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- |
| `limit` | integer Valinnainen | Oletusarvo on 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valinnainen | Ohitettavat rivit seuraavalle sivulle. Oletusarvo on 0. minimum = 0 |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää tunnisteryhmiä, tunnisteiden nimiä ja tunnuksia tiliä tai muuta ryhmittelyä varten.

Tuloskentät (soveltuvin osin) · `groups`

Tämä työkalu ei ota syöttöparametreja.

### Esimerkkikutsu · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: manuaalinen yksikköhinta päivämääränä. Viimeisin arvostus voi määrittää nykyisen hinnan.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Manuaalisesti arvostettu omaisuus, alkaen list_positions. |
| `price` | number Pakollinen | Yksikkökohtainen arvo omaisuuden valuutassa. exclusiveMinimum = 0 |
| `date` | string Valinnainen | Päivä, YYYY-MM-DD. Oletusarvo tähän päivään; ei voi olla tulevaisuudessa tai ennen kuin kohde lisättiin. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 205000
  }
}
````

## `save_tag_group`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: tunnisteryhmän ja sen järjestettyjen tunnisteiden luominen tai muuttaminen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string Pakollinen | Ryhmän nimi, kuten tili tai riski. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Pakollinen | Ryhmän tagit järjestyksessä. maxItems = 50 / minItems = 1 |
| `group_id` | string Valinnainen | Valinnainen muokattava ryhmä, alkaen list_tags. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "save_tag_group",
  "arguments": {
    "name": "Broker",
    "tags": [
      "Broker A",
      "Broker B"
    ]
  }
}
````

## `search_assets`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää osuvia markkinainstrumentteja ja tulostunnuksia. Lähde ja valuutta rajoittavat hakua.

Tuloskentät (soveltuvin osin) · `results`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- |
| `query` | string Pakollinen | Symboli tai nimi, kuten AAPL, D tai 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Valinnainen | Valinnainen valuuttasuodatin hakutuloksissa. |
| `source` | string Valinnainen | Valinnainen tietolähdesuodatin hakeaksesi vain kyseisestä lähteestä. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Esimerkkikutsu · tools/call

````
{
  "name": "search_assets",
  "arguments": {
    "query": "AAPL",
    "currency": "USD"
  }
}
````

## `update_asset`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun ennen kuin se tallentaa seuraavan muutoksen: sijoitusposition nimen, tunnisteiden, huomautuksen tai lisäyspäivämäärän muuttaminen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Alkaen list_positions. |
| `added_date` | string Valinnainen | Kun aloitit omaisuuden hallussapidon (käteistilin saldon alkaminen), ISO 8601 tai YYYY-MM-DD (keskipäivä paikallista aikaa). Se voi siirtyä aikaisemmin tai myöhemmin vasta ensimmäiseen kauppaan tai käteistuloon asti. Sen siirtäminen ei siirrä positiota avannutta kauppaa; muuta sitä painamalla update_transaction. |
| `name` | string Valinnainen | Uusi nimi. Markkinaomaisuuden osalta tyhjä merkkijono palaa markkinanimeen. maxLength = 100 |
| `notes` | string Valinnainen | Valinnaiset huomautukset näkyvät kohdassa WorthTrail. maxLength = 500 |
| `tags` | object Valinnainen | Valinnaiset tunnisteet muodossa {"tag group": "tag"}, nimen tai tunnuksen mukaan osoitteesta list_tags; null tyhjentää ryhmän ja pois jätetyt ryhmät säilyttävät tunnisteensa. Ryhmä tai tunniste, jota ei vielä ole, luodaan ensin painikkeella save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "update_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "name": "Broker A holding"
  }
}
````

## `update_closing_record`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: suljetun sijainnin muokkaaminen ja toteutuneen voiton ja linkitetyn käteisvarojen uudelleenlaskenta.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Suljettu asema, alkaen list_closed_positions. |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `fee` | number | null Valinnainen | Päivitetty sulkemismaksu positioiden valuutassa; ohita null tyhjentääksesi. Pätee vain, kun kauppa on päättynyt. minimum = 0 |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `price` | number Valinnainen | Päivitetty yksikön päätöskurssi positioiden valuutassa. minimum = 0 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Aiheeseen liittyvät oppaat

- [MCP-työkalujen viiteopas](https://worthtrail.app/fi/mcp/tools/)
- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Salkun ja MCP:n versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
