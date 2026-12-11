[HTML](https://worthtrail.app/no/mcp/tools/assets/)

# Beholdning, kontoer og tagger

Beholdning, kontoer og tagger. Tillatelser, parametere, resultater og eksempler på kall. Kontrollert for v1.4.69. Les [reglene for tillatelser, svar, feil og nye forsøk](https://worthtrail.app/no/mcp/tools/#protocol).

## Verktøy på denne siden

- [`add_cash_account`](https://worthtrail.app/no/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/no/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/no/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/no/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/no/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/no/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/no/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/no/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/no/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/no/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/no/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/no/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/no/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/no/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/no/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/no/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/no/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: en kontantkonto med startsaldo og valuta. En commit returnerer asset_id.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- |
| `balance` | number Obligatorisk | Saldo i den valutaen. |
| `currency` | string Obligatorisk | ISO-valutakode, for eksempel CNY eller USD. |
| `name` | string Obligatorisk | Kontonavn. maxLength = 100 / minLength = 1 |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: opprette en manuelt verdsatt eiendel. Svaret inneholder asset_id på commit.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Obligatorisk | ISO valutakode. |
| `name` | string Obligatorisk | Eiendelsnavn. maxLength = 100 / minLength = 1 |
| `price` | number Obligatorisk | Gjeldende verdi per enhet. exclusiveMinimum = 0 |
| `quantity` | number Obligatorisk | Enheter holdt; 1 for en enkelt vare. exclusiveMinimum = 0 |
| `average_cost` | number Valgfritt | Valgfri kostnad per enhet. minimum = 0 |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `symbol` | string Valgfritt | Valgfri kortkode; standard til navnet. maxLength = 20 |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: åpne en sitert posisjon fra et søkeresultat, inkludert eksisterende symboltreff. Svaret inneholder asset_id på commit.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number Obligatorisk | Enheter holdt. exclusiveMinimum = 0 |
| `result_id` | string Obligatorisk | Fra search_assets, for eksempel yahooFinance-ETN. |
| `allow_duplicate` | boolean Valgfritt | Standard er false, som avviser en oppføring som allerede er holdt. true legger til en separat posisjon for samme oppføring, for eksempel en i en annen konto. |
| `average_cost` | number Valgfritt | Valgfri gjennomsnittlig kostnad per enhet i eiendelens valuta. Uten det spores ingen kostnad eller gevinst. Obligatorisk med cash_account_id, der det er kjøpesummen. minimum = 0 |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som betalte for den. |
| `date` | string Valgfritt | Når du begynte å holde eiendelen: ISO 8601, eller YYYY-MM-DD for middag lokal tid. Standard til nå. |
| `fee` | number Valgfritt | Valgfritt åpningstransaksjonsgebyr i eiendelens valuta. Legger til opprinnelig kostnadsgrunnlag og kontantstrøm. Krever average_cost. minimum = 0 |
| `name` | string Valgfritt | Valgfritt navn å vise i stedet for markedsnavnet. maxLength = 100 |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Kontroller før registrering av opptil 50 siterte åpningsposisjoner. En vellykket forpliktelse returnerer asset_ids. En avvist forhåndsvisning returnerer status avvist med varedetaljer og ingen kode.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] Obligatorisk |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Obligatorisk | Enheter holdt. exclusiveMinimum = 0 |
| `items[].result_id` | string Obligatorisk | Fra search_assets, for eksempel yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Valgfritt | Standard er false, som avviser en oppføring som allerede er holdt. true legger til en separat posisjon for samme oppføring, for eksempel en i en annen konto. |
| `items[].average_cost` | number Valgfritt | Valgfri gjennomsnittlig kostnad per enhet i eiendelens valuta. Uten det spores ingen kostnad eller gevinst. Obligatorisk med cash_account_id, der det er kjøpesummen. minimum = 0 |
| `items[].cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som betalte for den. |
| `items[].date` | string Valgfritt | Når du begynte å holde eiendelen: ISO 8601, eller YYYY-MM-DD for middag lokal tid. Standard til nå. |
| `items[].fee` | number Valgfritt | Valgfritt åpningstransaksjonsgebyr i eiendelens valuta. Legger til opprinnelig kostnadsgrunnlag og kontantstrøm. Krever average_cost. minimum = 0 |
| `items[].name` | string Valgfritt | Valgfritt navn å vise i stedet for markedsnavnet. maxLength = 100 |
| `items[].notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `items[].tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: lukker hele posisjonen, eventuelt oppgjør kontanter. Sluttdatoen må tilpasses tidligere handler.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | En åpen posisjon (ikke kontanter eller et termininnskudd), fra list_positions. |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som mottar inntektene. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `fee` | number Valgfritt | Valgfritt transaksjonsgebyr for å stenge posisjonen, i valutaen til den posisjonen. minimum = 0 |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfritt | Pris per enhet; standard til gjeldende pris. minimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: permanent sletting av en investeringsposisjon, kontantkonto eller innskudd og dens historie.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | Fra list_positions. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: sletting av én manuell pris identifisert av aktiva og post-ID.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | Den manuelt verdsatte eiendelen. |
| `record_id` | string Obligatorisk | Fra list_asset_prices. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: sletting av en gruppe og fjerning av tagger fra beholdninger og forpliktelser. Dette kan ikke angres.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string Obligatorisk | Fra list_tags. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder prishistorikk og post-ID-er for en manuelt verdsatt eiendel.

Resultatfelt (som aktuelt) · `asset` · `currency` · `current_price` · `prices`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | En manuelt verdsatt eiendel, fra list_positions. |

### Eksempel på kall · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder lukkede posisjoner og oppgjorte innskudd med sluttdatoer og tilgjengelige realiserte resultater.

Resultatfelt (som aktuelt) · `positions` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- |
| `end_date` | string Valgfritt | Stengt på eller før denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfritt | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfritt | Stengt på eller etter denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kall · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder en sideført historikk over slettede eiendeler og forpliktelser og tilhørende poster.

Resultatfelt (som aktuelt) · `records` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- |
| `limit` | integer Valgfritt | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |

### Eksempel på kall · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder taggrupper, tagnavn og IDer for konto eller annen gruppering.

Resultatfelt (som aktuelt) · `groups`

Dette verktøyet tar ingen inndataparametere.

### Eksempel på kall · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: en manuell enhetspris på en dato. Den siste verdivurderingen kan sette gjeldende pris.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | En manuelt verdsatt eiendel, fra list_positions. |
| `price` | number Obligatorisk | Verdi per enhet i eiendelens valuta. exclusiveMinimum = 0 |
| `date` | string Valgfritt | Dagen, YYYY-MM-DD. Standard til i dag; kan ikke være i fremtiden eller før eiendelen ble lagt til. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: opprette eller endre en merkegruppe og dens ordnede tagger.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string Obligatorisk | Gruppenavn, for eksempel konto eller risiko. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Obligatorisk | Gruppens tagger, i rekkefølge. maxItems = 50 / minItems = 1 |
| `group_id` | string Valgfritt | Valgfri gruppe å redigere, fra list_tags. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder matchede markedsinstrumenter og resultat-IDer. Kilde og valuta begrenser søket.

Resultatfelt (som aktuelt) · `results`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- |
| `query` | string Obligatorisk | Et symbol eller navn, for eksempel AAPL, D eller 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Valgfritt | Valgfritt valutafilter på søkeresultater. |
| `source` | string Valgfritt | Valgfritt datakildefilter for å søke kun i den kilden. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: endring av en investeringsposisjons navn, tagger, notat eller lagt til.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | Fra list_positions. |
| `added_date` | string Valgfritt | Når du begynte å holde eiendelen (en kontantkontos saldo starter), ISO 8601 eller YYYY-MM-DD (middag lokal tid). Den kan flytte tidligere, eller senere bare frem til dens første handel eller kontantinngang. Å flytte den flytter ikke handelen som åpnet posisjonen; endre det med update_transaction. |
| `name` | string Valgfritt | Nytt navn. For en markedsaktiva går en tom streng tilbake til markedsnavnet. maxLength = 100 |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: redigering av en lukket posisjon og omberegning av realisert gevinst og tilknyttede kontanter.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | En lukket posisjon, fra list_closed_positions. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `fee` | number | null Valgfritt | Oppdatert slutttransaksjonsgebyr i posisjonens valuta; pass null for å fjerne. Gjelder kun når en avsluttende handel eksisterer. minimum = 0 |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfritt | Oppdatert sluttkurs per enhet i posisjonens valuta. minimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Relaterte veiledninger

- [Oversikt over MCP-verktøy](https://worthtrail.app/no/mcp/tools/)
- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Versjonshistorikk for porteføljen og MCP](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
