[HTML](https://worthtrail.app/no/mcp/tools/assets/)

# Beholdninger, kontoer og tagger

Beholdninger, kontoer og tagger: tillatelser, parametere, resultater og eksempelkall. Verifisert mot v1.4.69. Les de [felles reglene for tillatelser, svar, feil og nye forsøk](https://worthtrail.app/no/mcp/tools/#protocol).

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

Viser en forhåndsvisning av opprettelse av en kontantkonto med startsaldo og valuta. Returnerer asset_id ved lagring.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `balance` | number Påkrevd | Saldo i den valutaen. |
| `currency` | string Påkrevd | ISO-valutakode, for eksempel CNY eller USD. |
| `name` | string Påkrevd | Kontonavn. maxLength = 100 / minLength = 1 |
| `date` | string Valgfritt | Tidspunkt: ISO 8601 (lokal tid uten tidssoneforskyvning) eller YYYY-MM-DD for kl. 12:00 den dagen. Standard er nå. Kan ikke være i fremtiden. |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Viser en forhåndsvisning av opprettelse av en manuelt verdsatt eiendel. Returnerer asset_id ved lagring.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `currency` | string Påkrevd | ISO valutakode. |
| `name` | string Påkrevd | Eiendelsnavn. maxLength = 100 / minLength = 1 |
| `price` | number Påkrevd | Gjeldende verdi per enhet. exclusiveMinimum = 0 |
| `quantity` | number Påkrevd | Enheter holdt; 1 for en enkelt vare. exclusiveMinimum = 0 |
| `average_cost` | number Valgfritt | Valgfri kostnad per enhet. minimum = 0 |
| `date` | string Valgfritt | Tidspunkt: ISO 8601 (lokal tid uten tidssoneforskyvning) eller YYYY-MM-DD for kl. 12:00 den dagen. Standard er nå. Kan ikke være i fremtiden. |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `symbol` | string Valgfritt | Valgfri kortkode; standard til navnet. maxLength = 20 |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Viser en forhåndsvisning av åpning av en børsnotert posisjon fra et søkeresultat, inkl. eksisterende symboltreff. Returnerer asset_id ved lagring.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `quantity` | number Påkrevd | Enheter holdt. exclusiveMinimum = 0 |
| `result_id` | string Påkrevd | Fra search_assets, for eksempel yahooFinance-ETN. |
| `allow_duplicate` | boolean Valgfritt | Standard er false, som avviser en oppføring som allerede er holdt. true legger til en separat posisjon for samme oppføring, for eksempel en i en annen konto. |
| `average_cost` | number Valgfritt | Valgfri gjennomsnittlig kostnad per enhet i eiendelens valuta. Uten det spores ingen kostnad eller gevinst. Obligatorisk med cash_account_id, der det er kjøpesummen. minimum = 0 |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som betalte for den. |
| `date` | string Valgfritt | Når du begynte å holde eiendelen: ISO 8601, eller YYYY-MM-DD for middag lokal tid. Standard til nå. |
| `fee` | number Valgfritt | Valgfritt åpningstransaksjonsgebyr i eiendelens valuta. Legger til opprinnelig kostnadsgrunnlag og kontantstrøm. Krever average_cost. minimum = 0 |
| `name` | string Valgfritt | Valgfritt navn å vise i stedet for markedsnavnet. maxLength = 100 |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Validerer opptil 50 børsnoterte åpningsposisjoner. Ved lagring returneres asset_ids; en avvist forhåndsvisning returnerer status rejected med detaljer uten kode.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `items` | array[object] Påkrevd |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Påkrevd | Enheter holdt. exclusiveMinimum = 0 |
| `items[].result_id` | string Påkrevd | Fra search_assets, for eksempel yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Valgfritt | Standard er false, som avviser en oppføring som allerede er holdt. true legger til en separat posisjon for samme oppføring, for eksempel en i en annen konto. |
| `items[].average_cost` | number Valgfritt | Valgfri gjennomsnittlig kostnad per enhet i eiendelens valuta. Uten det spores ingen kostnad eller gevinst. Obligatorisk med cash_account_id, der det er kjøpesummen. minimum = 0 |
| `items[].cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som betalte for den. |
| `items[].date` | string Valgfritt | Når du begynte å holde eiendelen: ISO 8601, eller YYYY-MM-DD for middag lokal tid. Standard til nå. |
| `items[].fee` | number Valgfritt | Valgfritt åpningstransaksjonsgebyr i eiendelens valuta. Legger til opprinnelig kostnadsgrunnlag og kontantstrøm. Krever average_cost. minimum = 0 |
| `items[].name` | string Valgfritt | Valgfritt navn å vise i stedet for markedsnavnet. maxLength = 100 |
| `items[].notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `items[].tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Viser en forhåndsvisning av full lukking av en posisjon, valgfritt med kontantoppgjør. Lukkedatoen må stemme med tidligere handler.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Påkrevd | En åpen posisjon (ikke kontanter eller et termininnskudd), fra list_positions. |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som mottar inntektene. |
| `date` | string Valgfritt | Tidspunkt: ISO 8601 (lokal tid uten tidssoneforskyvning) eller YYYY-MM-DD for kl. 12:00 den dagen. Standard er nå. Kan ikke være i fremtiden. |
| `fee` | number Valgfritt | Valgfritt transaksjonsgebyr for å stenge posisjonen, i valutaen til den posisjonen. minimum = 0 |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfritt | Pris per enhet; standard til gjeldende pris. minimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Viser en forhåndsvisning av permanent sletting av en beholdning, kontantkonto eller et tidsinnskudd med tilhørende historikk.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Påkrevd | Fra list_positions. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Viser en forhåndsvisning av sletting av én manuell pris identifisert med eiendels- og post-ID.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Påkrevd | Den manuelt verdsatte eiendelen. |
| `record_id` | string Påkrevd | Fra list_asset_prices. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Viser en forhåndsvisning av sletting av en tagg-gruppe og fjerning av taggene fra beholdninger og gjeld. Kan ikke angres.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `group_id` | string Påkrevd | Fra list_tags. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer prishistorikk og post-ID-er for en manuelt verdsatt eiendel.

Resultatfelt (der det er aktuelt) · `asset` · `currency` · `current_price` · `prices`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Påkrevd | En manuelt verdsatt eiendel, fra list_positions. |

### Eksempelkall · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Lesing · Agenttilgang aktivert og appen låst opp

Lister lukkede posisjoner og oppgjorte tidsinnskudd med lukkedato og tilgjengelig realisert resultat.

Resultatfelt (der det er aktuelt) · `positions` · `next_offset`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `end_date` | string Valgfritt | Stengt på eller før denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfritt | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfritt | Stengt på eller etter denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkall · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer en sideinndelt historikk over slettede eiendeler, gjeldsposter og tilhørende oppføringer.

Resultatfelt (der det er aktuelt) · `records` · `next_offset`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `limit` | integer Valgfritt | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |

### Eksempelkall · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer tagg-grupper, taggnavn og ID-er for gruppering etter konto eller annet kriterium.

Resultatfelt (der det er aktuelt) · `groups`

Ingen inndataparametere.

### Eksempelkall · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av en manuell enhetspris på en dato. Siste verdsettelse kan sette gjeldende pris.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Påkrevd | En manuelt verdsatt eiendel, fra list_positions. |
| `price` | number Påkrevd | Verdi per enhet i eiendelens valuta. exclusiveMinimum = 0 |
| `date` | string Valgfritt | Dagen, YYYY-MM-DD. Standard til i dag; kan ikke være i fremtiden eller før eiendelen ble lagt til. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Viser en forhåndsvisning av opprettelse eller endring av en tagg-gruppe og rekkefølgen på taggene.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `name` | string Påkrevd | Gruppenavn, for eksempel konto eller risiko. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Påkrevd | Gruppens tagger, i rekkefølge. maxItems = 50 / minItems = 1 |
| `group_id` | string Valgfritt | Valgfri gruppe å redigere, fra list_tags. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer matchende markedsinstrumenter og resultat-ID-er. Kilde og valuta avgrenser søket.

Resultatfelt (der det er aktuelt) · `results`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `query` | string Påkrevd | Et symbol eller navn, for eksempel AAPL, D eller 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Valgfritt | Valgfritt valutafilter for søkeresultater. |
| `source` | string Valgfritt | Valgfritt datakildefilter for å søke kun i den kilden. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Eksempelkall · tools/call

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

Viser en forhåndsvisning av endring av navn, tagger, notat eller tilleggsdato for en beholdning.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Påkrevd | Fra list_positions. |
| `added_date` | string Valgfritt | Når du begynte å holde eiendelen (en kontantkontos saldo starter), ISO 8601 eller YYYY-MM-DD (middag lokal tid). Den kan flytte tidligere, eller senere bare frem til dens første handel eller kontantinngang. Å flytte den flytter ikke handelen som åpnet posisjonen; endre det med update_transaction. |
| `name` | string Valgfritt | Nytt navn. For en markedsaktiva går en tom streng tilbake til markedsnavnet. maxLength = 100 |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Viser en forhåndsvisning av redigering av en lukket posisjon med ny beregning av realisert gevinst og tilknyttet kontantpostering.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Påkrevd | En lukket posisjon, fra list_closed_positions. |
| `date` | string Valgfritt | Tidspunkt: ISO 8601 (lokal tid uten tidssoneforskyvning) eller YYYY-MM-DD for kl. 12:00 den dagen. Standard er nå. Kan ikke være i fremtiden. |
| `fee` | number | null Valgfritt | Oppdatert slutttransaksjonsgebyr i posisjonens valuta; pass null for å fjerne. Gjelder kun når en avsluttende handel eksisterer. minimum = 0 |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfritt | Oppdatert sluttkurs per enhet i posisjonens valuta. minimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Relaterte guider

- [WorthTrail MCP-verktøyreferanse](https://worthtrail.app/no/mcp/tools/)
- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Versjonshistorikk](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
