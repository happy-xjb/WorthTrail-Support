[HTML](https://worthtrail.app/da/mcp/tools/assets/)

# Beholdninger, konti og tags

Beholdninger, konti og tags: tilladelser, parametre, resultater og eksempelkald. Verificeret mod v1.4.69. Læs de [fælles regler for tilladelser, svar, fejl og genforsøg](https://worthtrail.app/da/mcp/tools/#protocol).

## Værktøjer på denne side

- [`add_cash_account`](https://worthtrail.app/da/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/da/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/da/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/da/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/da/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/da/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/da/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/da/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/da/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/da/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/da/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/da/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/da/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/da/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/da/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/da/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/da/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af oprettelse af en kontantkonto med startsaldo og valuta. Returnerer asset_id ved lagring.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `balance` | number Påkrævet | Balance i den valuta. |
| `currency` | string Påkrævet | ISO-valutakode, såsom CNY eller USD. |
| `name` | string Påkrævet | Kontonavn. maxLength = 100 / minLength = 1 |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `notes` | string Valgfri | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfri | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af oprettelse af et manuelt vurderet aktiv. Returnerer asset_id ved lagring.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `currency` | string Påkrævet | ISO valutakode. |
| `name` | string Påkrævet | Aktivets navn. maxLength = 100 / minLength = 1 |
| `price` | number Påkrævet | Aktuel værdi pr. enhed. exclusiveMinimum = 0 |
| `quantity` | number Påkrævet | Enheder holdt; 1 for en enkelt vare. exclusiveMinimum = 0 |
| `average_cost` | number Valgfri | Valgfri pris pr. enhed. minimum = 0 |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `notes` | string Valgfri | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `symbol` | string Valgfri | Valgfri kort kode; standard til navnet. maxLength = 20 |
| `tags` | object Valgfri | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af åbning af en børsnoteret position ud fra et søgeresultat, inkl. advarsel om eksisterende symboler. Returnerer asset_id ved lagring.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `quantity` | number Påkrævet | Afholdte enheder. exclusiveMinimum = 0 |
| `result_id` | string Påkrævet | Fra search_assets, såsom yahooFinance-ETN. |
| `allow_duplicate` | boolean Valgfri | Standard er false, hvilket afviser en notering, der allerede er afholdt. true tilføjer en separat position for den samme liste, såsom en på en anden konto. |
| `average_cost` | number Valgfri | Valgfri gennemsnitspris pr. enhed i aktivets valuta. Uden det spores ingen omkostninger eller gevinst. Påkrævet med cash_account_id, hvor det er købsprisen. minimum = 0 |
| `cash_account_id` | string Valgfri | Valgfri kontantkonto i samme valuta, som betalte for den. |
| `date` | string Valgfri | Da du begyndte at holde aktivet: ISO 8601 eller YYYY-MM-DD for middag lokal tid. Standard til nu. |
| `fee` | number Valgfri | Valgfrit åbningstransaktionsgebyr i aktivets valuta. Tilføjer til det oprindelige omkostningsgrundlag og likviditetsstrøm. Kræver average_cost. minimum = 0 |
| `name` | string Valgfri | Valgfrit navn, der skal vises i stedet for markedsnavnet. maxLength = 100 |
| `notes` | string Valgfri | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfri | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Validerer op til 50 børsnoterede åbningspositioner. Ved lagring returneres asset_ids; en afvist forhåndsvisning returnerer status rejected med detaljer uden kode.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `items` | array[object] Påkrævet |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Påkrævet | Afholdte enheder. exclusiveMinimum = 0 |
| `items[].result_id` | string Påkrævet | Fra search_assets, såsom yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Valgfri | Standard er false, hvilket afviser en notering, der allerede er afholdt. true tilføjer en separat position for den samme liste, såsom en på en anden konto. |
| `items[].average_cost` | number Valgfri | Valgfri gennemsnitspris pr. enhed i aktivets valuta. Uden det spores ingen omkostninger eller gevinst. Påkrævet med cash_account_id, hvor det er købsprisen. minimum = 0 |
| `items[].cash_account_id` | string Valgfri | Valgfri kontantkonto i samme valuta, som betalte for den. |
| `items[].date` | string Valgfri | Da du begyndte at holde aktivet: ISO 8601 eller YYYY-MM-DD for middag lokal tid. Standard til nu. |
| `items[].fee` | number Valgfri | Valgfrit åbningstransaktionsgebyr i aktivets valuta. Tilføjer til det oprindelige omkostningsgrundlag og likviditetsstrøm. Kræver average_cost. minimum = 0 |
| `items[].name` | string Valgfri | Valgfrit navn, der skal vises i stedet for markedsnavnet. maxLength = 100 |
| `items[].notes` | string Valgfri | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `items[].tags` | object Valgfri | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af fuld lukning af en position, valgfrit med kontantafregning. Lukkedatoen skal passe med tidligere handler.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | En åben position (ikke kontanter eller et tidsindskud) fra list_positions. |
| `cash_account_id` | string Valgfri | Valgfri kontantkonto i samme valuta, der modtager provenuet. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `fee` | number Valgfri | Valgfrit transaktionsgebyr for lukning af positionen i den pågældende positions valuta. minimum = 0 |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfri | Pris pr. enhed; standard til den aktuelle pris. minimum = 0 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af permanent sletning af en beholdning, kontantkonto eller et tidsindskud samt al tilhørende historik.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Fra list_positions. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af sletning af én manuel pris identificeret ved aktiv- og post-ID.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Det manuelt værdisatte aktiv. |
| `record_id` | string Påkrævet | Fra list_asset_prices. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af sletning af en taggruppe og fjernelse af dens tags fra beholdninger og gæld. Kan ikke fortrydes.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `group_id` | string Påkrævet | Fra list_tags. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer kurshistorik og post-ID’er for et manuelt vurderet aktiv.

Resultatfelter (hvis relevant) · `asset` · `currency` · `current_price` · `prices`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Et manuelt værdisat aktiv fra list_positions. |

### Eksempelkald · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Læsning · Agentadgang aktiveret, og appen låst op

Lister lukkede positioner og afviklede tidsindskud med lukkedato og tilgængeligt realiseret resultat.

Resultatfelter (hvis relevant) · `positions` · `next_offset`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `end_date` | string Valgfri | Lukket på eller før denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfri | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfri | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfri | Lukket på eller efter denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkald · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer en sideopdelt historik over slettede aktiver, gældsposter og tilknyttede posteringer.

Resultatfelter (hvis relevant) · `records` · `next_offset`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `limit` | integer Valgfri | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfri | Rækker at springe over til næste side. Standard er 0. minimum = 0 |

### Eksempelkald · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer taggrupper, tagnavne og ID’er til gruppering efter konto eller andet kriterium.

Resultatfelter (hvis relevant) · `groups`

Ingen inputparametre.

### Eksempelkald · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af en manuel enhedspris på en dato. Den seneste vurdering kan sætte den aktuelle pris.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Et manuelt værdisat aktiv fra list_positions. |
| `price` | number Påkrævet | Værdi pr. enhed i aktivets valuta. exclusiveMinimum = 0 |
| `date` | string Valgfri | Dagen, YYYY-MM-DD. Standard til i dag; kan ikke være i fremtiden eller før aktivet blev tilføjet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af oprettelse eller ændring af en taggruppe og rækkefølgen af dens tags.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `name` | string Påkrævet | Gruppenavn, såsom konto eller risiko. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Påkrævet | Gruppens tags, i rækkefølge. maxItems = 50 / minItems = 1 |
| `group_id` | string Valgfri | Valgfri gruppe at redigere, fra list_tags. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer matchende markedsinstrumenter og resultat-ID’er. Kilde og valuta indsnævrer søgningen.

Resultatfelter (hvis relevant) · `results`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `query` | string Påkrævet | Et symbol eller navn, såsom AAPL, D eller 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Valgfri | Valgfrit valutafilter for søgeresultater. |
| `source` | string Valgfri | Valgfrit datakildefilter for kun at søge efter den kilde. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af ændring af navn, tags, note eller tilføjelsesdato på en beholdning.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Fra list_positions. |
| `added_date` | string Valgfri | Da du begyndte at holde aktivet (en kontantkontos saldo starter), ISO 8601 eller YYYY-MM-DD (middag lokal tid). Det kan flytte tidligere eller senere kun op til dets første handel eller kontantindgang. At flytte den flytter ikke den handel, der åbnede positionen; ændre det med update_transaction. |
| `name` | string Valgfri | Nyt navn. For et markedsaktiv går en tom streng tilbage til markedsnavnet. maxLength = 100 |
| `notes` | string Valgfri | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfri | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af redigering af en lukket position med genberegning af realiseret gevinst og tilknyttet kontantpostering.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | En lukket position fra list_closed_positions. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `fee` | number | null Valgfri | Opdateret afsluttende transaktionsgebyr i positionens valuta; videregive null for at rydde. Gælder kun, når der eksisterer en lukkehandel. minimum = 0 |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfri | Opdateret lukkekurs pr. enhed i positionens valuta. minimum = 0 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Relaterede guides

- [WorthTrail MCP-værktøjsreference](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
