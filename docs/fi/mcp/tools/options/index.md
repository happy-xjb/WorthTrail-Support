[HTML](https://worthtrail.app/fi/mcp/tools/options/)

# Optiosopimukset ja selvitys

Optiosopimukset ja selvitys. Käyttöoikeudet, parametrit, tulokset ja esimerkkikutsut. Tarkistettu versiolle v1.4.69. Lue [käyttöoikeuksia, vastauksia, virheitä ja uudelleenyrityksiä koskevat ohjeet](https://worthtrail.app/fi/mcp/tools/#protocol).

## Tämän sivun työkalut

- [`add_option_position`](https://worthtrail.app/fi/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/fi/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/fi/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/fi/mcp/tools/options/#search_option_chain)

## `add_option_position`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun ennen kuin se tallentaa seuraavan muutoksen: pitkä tai lyhyt sijoitus hakutuloksesta tai toimitetut sopimusehdot. Vastaus sisältää asset_id.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- |
| `premium` | number Pakollinen | Toteutuspalkkio osaketta kohden sopimuksen valuutassa. minimum = 0 |
| `quantity` | integer Pakollinen | Nollasta poikkeava sopimusten kokonaisluku. Positiivinen = pitkä (osta avataksesi), negatiivinen = lyhyt (myydä avataksesi). |
| `cash_account_id` | string Valinnainen | Valinnainen saman valuutan kassatili. Pitkät palkat (määrä × palkkio × kerroin + maksu); lyhyt saa (|määrä| × palkkio × kerroin − maksu). |
| `currency` | string Valinnainen | Sopimusvaluutan ISO-koodi syöttäessäsi manuaalisesti. Oletusarvo on USD. |
| `current_price` | number Valinnainen | Valinnainen nykyinen osakekohtainen optio-oikeus käsin tai takautuvasti solmituille sopimuksille. Oletusarvoisesti työkalu käyttää arvoa premium. minimum = 0 |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `expiration` | string Valinnainen | Viimeinen voimassaolopäivä YYYY-MM-DD (pakollinen, kun result_id jätetään pois). Menneet päivämäärät ovat sallittuja historialliselle täyttölle. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Valinnainen | Valinnainen avauspalkkio/palkkio sopimuksen valuutassa. minimum = 0 |
| `multiplier` | number Valinnainen | Sopimuskerroin (osakkeet per sopimus), kun syötetään manuaalisesti. Oletusarvo on 100. exclusiveMinimum = 0 |
| `name` | string Valinnainen | Valinnainen näyttönimen ohitus. maxLength = 100 |
| `notes` | string Valinnainen | Valinnaiset huomautukset näkyvät kohdassa WorthTrail. maxLength = 500 |
| `result_id` | string Valinnainen | Alkaen search_option_chain reaaliaikaisille markkinaseuraamuksille. Jätä pois syöttäessäsi sopimuskenttiä manuaalisesti. |
| `side` | string Valinnainen | Käytä call osto-optiolle tai put myyntioptiolle. Pakollinen, jos jätät pois result_id. call · put |
| `strike` | number Valinnainen | Osakekohtainen toteutushinta (pakollinen, kun result_id on jätetty pois). exclusiveMinimum = 0 |
| `tags` | object Valinnainen | Valinnaiset tunnisteet muodossa {"tag group": "tag"}, nimen tai tunnuksen mukaan osoitteesta list_tags; null tyhjentää ryhmän ja pois jätetyt ryhmät säilyttävät tunnisteensa. Ryhmä tai tunniste, jota ei vielä ole, luodaan ensin painikkeella save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Valinnainen | Taustalla oleva symboli (pakollinen, kun result_id jätetään pois), esim. AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "add_option_position",
  "arguments": {
    "underlying": "AAPL",
    "expiration": "2027-01-15",
    "side": "put",
    "strike": 100,
    "currency": "USD",
    "quantity": -1,
    "premium": 2
  }
}
````

## `record_option_assignment`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun, ennen kuin se tallentaa seuraavan muutoksen: toimeksianto tai harjoitus, taustalla oleva toimitus ja valinnainen käteissuoritus. Yhdistä tausta- ja sopimussuunta.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Avoimen vaihtoehdon sijainti kohdasta list_positions. |
| `adjust_stock_cost_by_premium` | boolean Valinnainen | Kun ostat osakkeita, siirrä option nettopreemio osakkeen kustannusperusteeseen (IBKR-sopimus) ja aseta option toteutunut voitto arvoon 0. Oletusarvo on true. |
| `cash_account_id` | string Valinnainen | Valinnainen saman valuutan kassatili, jolla maksetaan hankitut osakkeet tai vastaanotetaan myyntituloja. |
| `create_manual_underlying` | boolean Valinnainen | Aseta arvoksi true luodaksesi manuaalisesti arvostetun osakeomistuksen (ei markkinatietolähdettä), kun ostat osakkeita ilman underlying_asset_id tai underlying_result_id. Oletusarvo on false. |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `kind` | string Valinnainen | Oletusarvo on assignment lyhyille optiopositioille ja exercise pitkille optiopositioille. assignment · exercise |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `stock_fee` | number Valinnainen | Valinnainen provisio varaston toimitusosuudella. minimum = 0 |
| `underlying_asset_id` | string Valinnainen | Kohteena olevan osakkeen olemassa oleva avoin omistus osakkeiden lisäämistä tai osakkeiden myyntiä varten. Vaaditaan osakkeita myytäessä; kun ostat osakkeita, välitä jokin seuraavista: underlying_asset_id, underlying_result_id tai create_manual_underlying: true. |
| `underlying_result_id` | string Valinnainen | Alkaen search_assets, käytetään osakkeiden ostoon, luo uuden markkinaseurattavan osakepositio (tarkka vaihto ja tietolähde). |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_option_assignment",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "kind": "assignment",
    "underlying_asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_option_expiration`

Kirjoitus · salli kirjaaminen ja vahvista esikatselu

Tämä työkalu näyttää esikatselun ennen kuin se tallentaa seuraavan muutoksen: vanhentuneen vaihtoehdon sulkeminen arvoton, valinnaisesti maksullinen.

Tuloskentät (soveltuvin osin) · `status` · `preview` · `change_id` · `can_undo`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Pakollinen | Avoimen vaihtoehdon sijainti kohdasta list_positions. |
| `date` | string Valinnainen | Milloin se tapahtui: ISO 8601 (paikallista aikaa, jos ei poikkeamaa) tai YYYY-MM-DD samana päivänä. Oletusarvo tähän hetkeen. Ei voi olla tulevaisuudessa. |
| `fee` | number Valinnainen | Valinnainen päättymis-/selvitysmaksu sopimuksen valuutassa. minimum = 0 |
| `note` | string Valinnainen | Valinnainen huomautus näkyy kohdassa WorthTrail. maxLength = 500 |
| `confirmation` | string Valinnainen | Koodi tämän työkalun esikatselusta. Jätä se pois saadaksesi esikatselun. |

### Esimerkkikutsu · tools/call

````
{
  "name": "record_option_expiration",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "fee": 1
  }
}
````

## `search_option_chain`

Luku · ota agenttien käyttöoikeus käyttöön ja avaa sovelluksen lukitus

Vastaus sisältää optioiden voimassaolon ja taustalla olevat vastaavat sopimukset hakutulostunnuksilla.

Tuloskentät (soveltuvin osin) · `underlying` · `expirations` · `contracts`

| Parametri | Tyyppi ja pakollisuus | Merkitys, oletukset ja rajoitukset |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `underlying` | string Pakollinen | Taustalla oleva ticker-symboli, kuten AMD, KO, META tai AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Valinnainen | Valinnainen viimeinen voimassaolopäivä (YYYY-MM-DD). Jätä luettelo käytettävissä olevista vanhentumisajoista ja lähimmästä ketjusta. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Valinnainen | Valinnainen enimmäisvaroitushinnan suodatin. minimum = 0 |
| `min_strike` | number Valinnainen | Valinnainen vähimmäisvaroitushintasuodatin. minimum = 0 |
| `side` | string Valinnainen | Suodattaaksesi optiosopimukset, käytä call tai put. call · put |
| `source` | string Valinnainen | Vaihtoehtojen tietolähde. Oletusarvo on yahooFinance. yahooFinance · webull |

### Esimerkkikutsu · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## Aiheeseen liittyvät oppaat

- [MCP-työkalujen viiteopas](https://worthtrail.app/fi/mcp/tools/)
- [Tarkista varallisuus ja kirjaa sijoitustapahtumat](https://worthtrail.app/fi/mcp/)
- [Salkun ja MCP:n versiohistoria](https://worthtrail.app/fi/changelog/)

[Lataa App Storesta](https://apps.apple.com/app/id6777620163)

Päivitetty 2026-12-11
