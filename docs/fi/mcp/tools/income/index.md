[HTML](https://worthtrail.app/fi/mcp/tools/income/)

# Osingot ja tiliotteiden täsmäytys

Osingot ja tiliotteiden täsmäytys. Käyttöoikeudet, parametrit, tulokset ja esimerkkikutsut. Tarkistettu versiolle v1.4.69. Lue [käyttöoikeuksia, vastauksia, virheitä ja uudelleenyrityksiä koskevat ohjeet](https://worthtrail.app/fi/mcp/tools/#protocol).

## Tämän sivun työkalut

- [`get_dividend_forecast`](https://worthtrail.app/fi/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/fi/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/fi/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/fi/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/fi/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/fi/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/fi/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/fi/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/fi/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/fi/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/fi/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/fi/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää ilmoitetut ja arvioidut osingot seuraavan 12 kuukauden ajalta kuukausittain, maksun ja omistuksen mukaan.

Tuloskentät (soveltuvin osin) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Tämä työkalu ei ota syöttöparametreja.

### Esimerkkikutsu · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää pitotason ja tunnisteen oletusosingon varausasetukset.

Tuloskentät (soveltuvin osin) · `basis_tag_group` · `defaults` · `holdings`

Tämä työkalu ei ota syöttöparametreja.

### Esimerkkikutsu · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää määrät ja käteisvarat tiliotteen katkaisuhetkellä sekä erot toimitettuihin odotuksiin nähden.

Tuloskentät (soveltuvin osin) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- |
| `date` | string Pakollinen | Selvityksen päätöspäivä, mukaan lukien. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Valinnainen | Rajoita käteistä tälle tilille; ilman tunnistetta, sisältää sen kautta selvitetyt arvopaperit. |
| `expected_cash` | object Valinnainen | Tilitunnus odotettuun loppusaldoon. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Valinnainen | Odotettujen päättyvien yksiköiden sisältötunnus. Pois jätetyt paikat jätetään vertaamatta. additionalProperties = {"type": "number"} |
| `limit` | integer Valinnainen | Oletusarvo on 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valinnainen | Ohitettavat rivit seuraavalle sivulle. Oletusarvo on 0. minimum = 0 |
| `start_date` | string Valinnainen | Ensimmäinen tukikirjanpitopäivä, mukaan lukien. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Valinnainen | Tagi kohteesta list_tags. |
| `time_zone` | string Valinnainen | IANA aikavyöhyke, kuten America/New_York. Oletuksena portfolion raportoinnin aikavyöhyke. |

### Esimerkkikutsu · tools/call

````
{
  "name": "get_reconciliation",
  "arguments": {
    "date": "2026-06-30",
    "time_zone": "America/New_York",
    "expected_cash": {
      "00000000-0000-4000-8000-000000000002": 500
    }
  }
}
````

## `list_dividend_events`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää palveluntarjoajan osinkotapahtumat ja omistusten yksikkökohtaiset määrät.

Tuloskentät (soveltuvin osin) · `holdings`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Valinnainen | Vain tämän omaisuuden tapahtumat. |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää sivutut osinkotietueet ex-päivämäärän mukaan, mukaan lukien summat ja varaustilan.

Tuloskentät (soveltuvin osin) · `records` · `next_offset`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- |
| `asset_id` | string Valinnainen | Vain tämän omaisuuden osingot. |
| `end_date` | string Valinnainen | Entinen osinko tänä päivänä tai sitä ennen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valinnainen | Oletusarvo on 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valinnainen | Ohitettavat rivit seuraavalle sivulle. Oletusarvo on 0. minimum = 0 |
| `start_date` | string Valinnainen | Entinen osinko tänä päivänä tai sen jälkeen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Valinnainen |  pending · paid · ignored |

### Esimerkkikutsu · tools/call

````
{
  "name": "list_dividends",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 20
  }
}
````

## `record_reconciliation`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: lausekkeen korjaukset yhdessä. Vakaa batch_id mahdollistaa täsmäytyksen uudelleenyrityksen. Sen uudelleenkäyttö eri argumenteilla epäonnistuu.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `batch_id` | string Pakollinen | Ainutlaatuinen, vakaa lausunto tai korjaustunnus. |
| `cash_entries` | array[object] Valinnainen | — |
| `cash_entries[].amount` | number Pakollinen | — |
| `cash_entries[].date` | string Pakollinen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `cash_entries[].cash_account_id` | string Valinnainen | Kassatili uutta oikaisua varten. |
| `cash_entries[].cash_entry_id` | string Valinnainen | Olemassa oleva manuaalinen kassasäätö muokattavaksi. |
| `cash_entries[].note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Valinnainen | Ainutlaatuinen, vakaa tunnus uudelle säädölle. |
| `date` | string Valinnainen | Tiliotteen katkaisupäivä käteisesikatselulle. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Valinnainen |  Käteisosinon argumentit lähteestä update_dividend_record, ilman vahvistusta tai accept_provider_revision. |
| `dividends` | array[object] Valinnainen | — |
| `dividends[].asset_id` | string Pakollinen | Avoin tai suljettu tila. |
| `dividends[].ex_dividend_date` | string Pakollinen | Osinkopäivämäärä tiliotteen mukaisesti. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Pakollinen |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Pakollinen | Maksupäivä tiliotteen mukainen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Pakollinen | Ainutlaatuinen, vakaa osinkotunnus. |
| `dividends[].withholding_amount` | number Pakollinen |  minimum = 0 |
| `dividends[].cash_account_id` | string Valinnainen | Kassakuittitili. Jätä pois vain tuloista. |
| `dividends[].currency` | string Valinnainen | Osingon valuutta. Oletuksena käytetään omistuksen valuuttaa. |
| `dividends[].eligible_quantity` | number Valinnainen |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Valinnainen | Nykyiset manuaaliset brutto-, ennakonpidätys- ja maksujen säädöt tässä järjestyksessä. Jätä nolla jalkaa pois. |
| `dividends[].fees` | number Valinnainen |  minimum = 0 |
| `dividends[].kind` | string Valinnainen |  regular · special |
| `dividends[].record_id` | string Valinnainen | Olemassa oleva toimittajatietue, joka vaihdetaan tarvittaessa. |
| `expected_cash` | object Valinnainen | Kassatilin tunnus odotettuun loppusaldoon. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Valinnainen | Ohita muokkaamattomat toimittajatietueet, joiden ex-päivä on sulkemisen jälkeen. Koskee kaikkia tiloja, ellei tag_id ole annettu. |
| `tag_id` | string Valinnainen | Rajoita resurssit ja tilit tähän tunnisteeseen alkaen list_tags. |
| `time_zone` | string Valinnainen | Lauseke IANA aikavyöhyke, kuten America/New_York. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_reconciliation",
  "arguments": {
    "batch_id": "example-june-cash",
    "cash_entries": [
      {
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 5,
        "date": "2026-06-02",
        "reference": "example-cash-01"
      }
    ]
  }
}
````

## `record_statement_dividend`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: tarkka tiliotteen osinko bruttosummalla, ennakonpidätyksellä ja maksuilla, vaihtoehtoisesti korvaamalla vastaavan toimittajatietueen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Avoin tai suljettu tila. |
| `ex_dividend_date` | string Pakollinen | Osinkopäivämäärä tiliotteen mukaisesti. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Pakollinen |  exclusiveMinimum = 0 |
| `payment_date` | string Pakollinen | Maksupäivä tiliotteen mukainen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Pakollinen | Ainutlaatuinen, vakaa osinkotunnus. |
| `withholding_amount` | number Pakollinen |  minimum = 0 |
| `cash_account_id` | string Valinnainen | Kassakuittitili. Jätä pois vain tuloista. |
| `currency` | string Valinnainen | Osingon valuutta. Oletuksena käytetään omistuksen valuuttaa. |
| `eligible_quantity` | number Valinnainen |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Valinnainen | Nykyiset manuaaliset brutto-, ennakonpidätys- ja maksujen säädöt tässä järjestyksessä. Jätä nolla jalkaa pois. |
| `fees` | number Valinnainen |  minimum = 0 |
| `kind` | string Valinnainen |  regular · special |
| `record_id` | string Valinnainen | Olemassa oleva toimittajatietue, joka vaihdetaan tarvittaessa. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_statement_dividend",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "reference": "example-dividend-01",
    "ex_dividend_date": "2026-05-15",
    "payment_date": "2026-06-02",
    "gross_amount": 20,
    "withholding_amount": 3,
    "cash_account_id": "00000000-0000-4000-8000-000000000002"
  }
}
````

## `set_dividend_basis_tag_group`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: valitaan tunnisteryhmä, joka määrittää osingon oletusarvot.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tag_group_id` | string | null Pakollinen | Alkaen list_tags; null ei yhtään. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: osinkotietueen ohittaminen tai palauttaminen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- |
| `ignored` | boolean Pakollinen | — |
| `record_id` | string Pakollinen | Alkaen list_dividends. |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "set_dividend_ignored",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "ignored": true
  }
}
````

## `update_dividend_default`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: oletusosinkoasetusten muuttaminen tunnisteelle tai merkitsemättömille osakkeille.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- |
| `default_id` | string Pakollinen | Käytä tunnistetunnusta ryhmästä, joka määrittää osinkoasetukset, tai kirjaimellista untagged. Katso get_dividend_settings. |
| `cash_accounts` | object Valinnainen | Valuuttakoodi → käteistilin tunnus kyseisessä valuutassa tai null tyhjentääksesi sen. Pois jätetyt valuutat säilyttävät omansa. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Valinnainen |  cash · reinvested |
| `update_existing_records` | boolean Valinnainen | Laske myös olemassa olevat tietueet uudelleen aiemmalla kurssilla. Oletusarvo on false. |
| `withholding_rate` | number | null Valinnainen | Lähdeveroprosentti desimaalina. Käytä numeroa null ilman lähdeveroa. maximum = 1 / minimum = 0 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "update_dividend_default",
  "arguments": {
    "default_id": "untagged",
    "withholding_rate": 0.15
  }
}
````

## `update_dividend_record`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: osingon päivämäärien, varauksen tai summien muokkaaminen. Tiliotteet hyväksyvät myös tarkan bruttosumman, ennakonpidätyksen ja maksut.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `record_id` | string Pakollinen | Alkaen list_dividends. |
| `accept_provider_revision` | boolean Valinnainen | Ota sen sijaan tietolähteen uudemmat arvot; jätä mitään muuta. |
| `amount_per_unit` | number Valinnainen | Osinko yksikköä kohden ennen veroja tietueen valuutassa. minimum = 0 |
| `cash_account_id` | string | null Valinnainen | Käteisellä: käteistili, jolle se maksetaan tietueen valuutassa; null kirjaa ne vain tuloiksi. Kuitti, joka poikkeaa sijoitusaseman asetuksesta, koskee pelkästään tätä tietuetta. |
| `eligible_quantity` | number Valinnainen | Osingonmaksupäivänä kelpuutetut osuudet. minimum = 0 |
| `fees` | number Valinnainen | Tarkat maksut osinkolausunnosta. minimum = 0 |
| `gross_amount` | number Valinnainen | Bruttoosinko yhteensä ennen vähennyksiä, täsmälleen kuten välityslausunnossa näkyy. exclusiveMinimum = 0 |
| `payment_date` | string Valinnainen | Maksupäivä. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Valinnainen |  cash · reinvested |
| `reinvested_quantity` | number | null Valinnainen | Määritä kohdassa reinvested, kuinka monta osuutta ostettiin osingolla. Käytä null laskeaksesi määrän maksupäivän päätöshinnasta. exclusiveMinimum = 0 |
| `withholding_amount` | number Valinnainen | Osingosta pidätettävän ennakonpidätyksen täsmällinen määrä välitysselvityksessä. minimum = 0 |
| `withholding_rate` | number Valinnainen | Lähdeverokanta desimaaleina, esim. 0.1 arvolle 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "update_dividend_record",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "payment_date": "2026-06-03"
  }
}
````

## `update_dividend_setting`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: osinkokäsittelyn muuttaminen tai sijoitusaseman ennakonpidätys.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Osingot, alkaen get_dividend_settings. |
| `cash_account_id` | string | null Valinnainen | Käteisellä: tili sijoitusaseman valuutassa; null kirjaa osingot vain tuloiksi. |
| `receipt_method` | string Valinnainen |  cash · reinvested |
| `update_existing_records` | boolean Valinnainen | Laske myös olemassa olevat tietueet uudelleen aiemmalla kurssilla. Oletusarvo on false (vain tulevat osingot). |
| `withholding_rate` | number | null Valinnainen | Lähdeveroprosentti desimaalina. Käytä numeroa null ilman lähdeveroa. maximum = 1 / minimum = 0 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Aiheeseen liittyvät oppaat

- [MCP-työkalujen viiteopas](https://worthtrail.app/fi/mcp/tools/)
- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Salkun ja MCP:n versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
