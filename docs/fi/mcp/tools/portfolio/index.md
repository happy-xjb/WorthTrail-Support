[HTML](https://worthtrail.app/fi/mcp/tools/portfolio/)

# Salkku, tuotto ja tilannekuvat

Salkku, tuotto ja tilannekuvat: käyttöoikeudet, parametrit, tulokset ja esimerkkikutsut. Tarkistettu versiolle v1.4.69. Lue [yhteiset säännöt käyttöoikeuksille, vastauksille, virheille ja uudelleenyrityksille](https://worthtrail.app/fi/mcp/tools/#protocol).

## Työkalut tällä sivulla

- [`create_snapshot`](https://worthtrail.app/fi/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/fi/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/fi/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/fi/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/fi/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/fi/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/fi/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/fi/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee tämän päivän manuaalisen tilannekuvan tallentamisen ja korvaa mahdollisen aiemman saman päivän manuaalisen tilannekuvan.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee tilannekuvien poistamisen tunnisteiden perusteella. Toimintoa ei voi kumota; automaattinen historia voi täyttyä uudelleen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `snapshot_ids` | array[string] Pakollinen | Tunnukset alkaen list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "delete_snapshots",
  "arguments": {
    "snapshot_ids": [
      "00000000-0000-4000-8000-000000000004"
    ]
  }
}
````

## `get_allocation`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa varat, velat, nettoarvon ja painot jokaiselle ryhmän tunnisteelle, mukaan lukien tunnisteettomat kohteet.

Tuloskentät (soveltuvin osin) · `tag_group` · `total_assets` · `groups`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `tag_group_id` | string Pakollinen | Alkaen list_tags. |
| `currency` | string Valinnainen | ISO-valuuttakoodi summien raportointiin. Oletusarvo on käyttäjän perusvaluutta. |

### Esimerkkikutsu · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa päivätyt määrät, hinnat, hankintamenot, arvot ja odottavat osingot avoimelle, suljetulle tai poistetulle omaisuuserälle.

Tuloskentät (soveltuvin osin) · `asset_id` · `days` · `next_offset`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `asset_id` | string Pakollinen | list_positions, list_closed_positions tai tilannekuva. |
| `currency` | string Valinnainen | ISO-valuuttakoodi summien raportointiin. Oletusarvo on käyttäjän perusvaluutta. |
| `end_date` | string Valinnainen | Viimeinen päivä, mukaan lukien. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valinnainen | Oletusarvo on 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Valinnainen | Ohitettavat rivit seuraavalle sivulle. Oletusarvo on 0. minimum = 0 |
| `start_date` | string Valinnainen | Ensimmäinen päivä, mukaan lukien. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esimerkkikutsu · tools/call

````
{
  "name": "get_asset_history",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 30
  }
}
````

## `get_cost_basis`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Listaa hankintamenolliset omistukset, niiden hankintamenon, markkina-arvon, toteutuneet ja realisoitumattomat tulokset sekä suljettujen omistusten tulokset.

Tuloskentät (soveltuvin osin) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `currency` | string Valinnainen | ISO-valuuttakoodi summien raportointiin. Oletusarvo on käyttäjän perusvaluutta. |

### Esimerkkikutsu · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa kalenterijaksot tuottoineen ja loppuarvoineen, valinnaisesti eriteltynä kunkin omaisuuserän ja velan vaikutuksen mukaan.

Tuloskentät (soveltuvin osin) · `period` · `scope` · `periods` · `next_offset`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `asset_id` | string Valinnainen | Käytetään, kun scope = asset. |
| `currency` | string Valinnainen | ISO-valuuttakoodi summien raportointiin. Oletusarvo on käyttäjän perusvaluutta. |
| `end_date` | string Valinnainen | Vain jaksot alkavat tästä päivästä tai sitä ennen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Valinnainen | Luettele myös, mitä kukin omaisuus ja velka vaikutti. Jopa 400 jaksoa puhelua kohden. |
| `limit` | integer Valinnainen | Oletusarvo on 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Valinnainen | Ohitettavat rivit seuraavalle sivulle. Oletusarvo on 0. minimum = 0 |
| `period` | string Valinnainen | Oletusarvo: day. day · week · month · year |
| `scope` | string Valinnainen | Oletusarvo on net_worth. Jos asset, anna asset_id avoimelle tai kiinni-asennosta. Kohdalle tag anna tag_group_id. Jos haluat valita yksittäisen tunnisteen kyseisestä ryhmästä, anna myös tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valinnainen | Vain kuukautiset alkavat tästä päivästä tai sen jälkeen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valinnainen | Käytetään, kun scope = tag. Hae tunnus painamalla list_tags. |
| `tag_id` | string Valinnainen | Kun scope = tag, määritä ryhmän yhden tunnisteen tunnus tai jätä tämä kenttä pois valitaksesi koko ryhmä. |

### Esimerkkikutsu · tools/call

````
{
  "name": "get_daily_earnings",
  "arguments": {
    "period": "month",
    "include_contributions": true,
    "limit": 12
  }
}
````

## `get_data_status`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa kurssitilan, käytössä olevat lähteet, historiapuutteet ja täydennyksen etenemisen.

Tuloskentät (soveltuvin osin) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Ei syöteparametreja.

### Esimerkkikutsu · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa nykyisen ja suurimman laskun (drawdown) sekä laskujaksot huippu-, pohja- ja palautumispäivineen.

Tuloskentät (soveltuvin osin) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `range` | string Pakollinen | 1W, 1M, 3M, 6M ja 1Y päättyvät nyt; MTD ja YTD alkavat kuukaudesta tai vuodesta; ALL kattaa koko historian; CUSTOM tarvitsee start_date ja end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valinnainen | Käytetään, kun scope = asset. |
| `currency` | string Valinnainen | ISO-valuuttakoodi summien raportointiin. Oletusarvo on käyttäjän perusvaluutta. |
| `end_date` | string Valinnainen | Viimeinen päivä CUSTOM-alueella. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valinnainen | Palauta myös päivittäinen lasku (drawdown). Oletuksena false. |
| `scope` | string Valinnainen | Oletusarvo on net_worth. Jos asset, anna asset_id avoimelle tai kiinni-asennosta. Kohdalle tag anna tag_group_id. Jos haluat valita yksittäisen tunnisteen kyseisestä ryhmästä, anna myös tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valinnainen | Ensimmäinen päivä CUSTOM-alueella. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valinnainen | Käytetään, kun scope = tag. Hae tunnus painamalla list_tags. |
| `tag_id` | string Valinnainen | Kun scope = tag, määritä ryhmän yhden tunnisteen tunnus tai jätä tämä kenttä pois valitaksesi koko ryhmä. |

### Esimerkkikutsu · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa valuuttakurssit USD:ta kohden ja perusvaluutassa lähdetietoineen. Päivämäärällä haet tallennetut historialliset kurssit.

Tuloskentät (soveltuvin osin) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `date` | string Valinnainen | Mennyt päivä; käyttää kyseisen päivän päiväkohtaisen kirjauksen valuuttakursseja. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esimerkkikutsu · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa FIRE-oletukset, rajauksen, tavoitteen, passiivisen tulon ja edistymisarviot.

Tuloskentät (soveltuvin osin) · `settings` · `counted_scope` · `counted` · `passive_income`

Ei syöteparametreja.

### Esimerkkikutsu · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa nettovarallisuuden, varat, velat, omistusten määrän sekä voitot ja tappiot omistuksista, joilla on kirjattu hankintameno.

Tuloskentät (soveltuvin osin) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `currency` | string Valinnainen | ISO-valuuttakoodi summien raportointiin. Oletusarvo on käyttäjän perusvaluutta. |

### Esimerkkikutsu · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa alku- ja loppuarvot, arvonmuutoksen ja sijoitustuoton. Jos historiaa ei ole riittävästi, osa kentistä voi olla null. CUSTOM edellyttää molempia päivämääriä.

Tuloskentät (soveltuvin osin) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `range` | string Pakollinen | 1W, 1M, 3M, 6M ja 1Y päättyvät nyt; MTD ja YTD alkavat kuukaudesta tai vuodesta; ALL kattaa koko historian; CUSTOM tarvitsee start_date ja end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valinnainen | Käytetään, kun scope = asset. |
| `currency` | string Valinnainen | ISO-valuuttakoodi summien raportointiin. Oletusarvo on käyttäjän perusvaluutta. |
| `curve` | string Valinnainen | value (oletus) piirtää rajauksen arvon; earnings piirtää kumulatiivisen voiton ja tappion ensimmäisestä päivästä alkaen kuten P&L-kaavio. value · earnings |
| `end_date` | string Valinnainen | Viimeinen päivä CUSTOM-alueella. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valinnainen | Palauta myös jokainen karttapiste. Oletusarvo on false. |
| `scope` | string Valinnainen | Oletusarvo on net_worth. Jos asset, anna asset_id avoimelle tai kiinni-asennosta. Kohdalle tag anna tag_group_id. Jos haluat valita yksittäisen tunnisteen kyseisestä ryhmästä, anna myös tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valinnainen | Ensimmäinen päivä CUSTOM-alueella. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valinnainen | Käytetään, kun scope = tag. Hae tunnus painamalla list_tags. |
| `tag_id` | string Valinnainen | Kun scope = tag, määritä ryhmän yhden tunnisteen tunnus tai jätä tämä kenttä pois valitaksesi koko ryhmä. |

### Esimerkkikutsu · tools/call

````
{
  "name": "get_performance",
  "arguments": {
    "range": "1M",
    "include_points": true
  }
}
````

## `get_snapshot_detail`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa yksittäisen tilannekuvan omistukset, velat, valuuttakurssit, hintalähteet ja tietojen kattavuuden.

Tuloskentät (soveltuvin osin) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `currency` | string Valinnainen | ISO-valuuttakoodi summien raportointiin. Oletusarvo on käyttäjän perusvaluutta. |
| `date` | string Valinnainen | Päivämäärä; käytetään kyseisen päivän päiväkohtaista kirjausta. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Valinnainen | Tietue kohteesta list_snapshot_records. |

### Esimerkkikutsu · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa päivätyt nettovarallisuus-, vara- ja velka-arvot sekä lähdepäivien määrän. max_points rajoittaa palautettujen datapisteiden määrää.

Tuloskentät (soveltuvin osin) · `currency` · `day_count` · `points`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `currency` | string Valinnainen | ISO-valuuttakoodi summien raportointiin. Oletusarvo on käyttäjän perusvaluutta. |
| `end_date` | string Valinnainen | Viimeinen päivä, mukaan lukien. Oletusarvo tähän päivään. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Valinnainen | Oletusarvo on 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Valinnainen | Ensimmäinen päivä, mukaan lukien. Oletusarvo aikaisimpaan tietueeseen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esimerkkikutsu · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Palauttaa velkojen kokonaissaldon raportointivaluutassa sekä yksittäiset velkatiedot.

Tuloskentät (soveltuvin osin) · `currency` · `total` · `liabilities`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `currency` | string Valinnainen | ISO-valuuttakoodi summien raportointiin. Oletusarvo on käyttäjän perusvaluutta. |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Listaa avoimet omistukset ja kassatilit tunnisteineen, alkuperäisvaluuttoineen, määrineen, arvoineen, hankintamenoineen, painoineen ja tunnisteineen. Parametri currency määrittää raportointivaluutan.

Tuloskentät (soveltuvin osin) · `currency` · `as_of` · `positions`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `category` | string Valinnainen | Vain tämän kategorian paikat. `custom` kattaa käteisen, talletukset ja käsin arvostetut varat. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Valinnainen | ISO-valuuttakoodi summien raportointiin. Oletusarvo on käyttäjän perusvaluutta. |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Luku · Agenttien käyttöoikeus päällä ja sovellus avattu

Listaa päivättyjen tilannekuvien tunnisteet ja lähteet tarkastelua tai poistoa varten.

Tuloskentät (soveltuvin osin) · `currency` · `records`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `end_date` | string Valinnainen | Viimeinen päivä, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valinnainen | Oletusarvo on 100. maximum = 500 / minimum = 1 |
| `start_date` | string Valinnainen | Ensimmäinen päivä, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee salkun raportointivaluutan vaihtamisen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `currency` | string Pakollinen | ISO 4217 valuuttakoodi, kuten USD tai CNY. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Esikatselee FIRE-oletusten muutoksen. Anna vuosimenot perusvaluutassa ja prosenttiosuudet desimaalilukuina.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletusarvot ja rajoitukset |
| --- | --- | --- |
| `annual_contribution` | number | null Valinnainen | Lisätään vuosittain perusvaluutassa; null on automaattinen (mitä on tullut ulkopuolelta viimeisen 12 kuukauden aikana). minimum = 0 |
| `annual_spending` | number Valinnainen | Vuosikulutus perusvaluutassa. exclusiveMinimum = 0 |
| `birth_year` | integer | null Valinnainen | Yhdessä parametrin plan_to_age kanssa suunnittelee kyseiseen ikään asti; jos molemmat ovat null, suunnittelu perustuu pelkästään nostoasteeseen. |
| `expected_return` | number Valinnainen | Vuosituotto murto-osana, vain ennusteelle. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Valinnainen | Laske seuraavan kahdentoista kuukauden osingot passiivisiksi tuloiksi. |
| `include_interest` | boolean Valinnainen | Laske seuraavat 12 kuukauden määräaikaistalletuskorot passiivisiksi tuloiksi. |
| `plan_to_age` | integer | null Valinnainen | Taloudellisen ennusteen tavoiteikä. Sen on ylitettävä nykyinen ikä. |
| `withdrawal_rate` | number Valinnainen | Nosto-osuus desimaalilukuna. Neljän prosentin sääntöä vastaa arvo 0.04. Valitse 0.03, 0.035, 0.04 tai muu osuus. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Liittyvät oppaat

- [WorthTrail MCP -työkalureferenssi](https://worthtrail.app/fi/mcp/tools/)
- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
