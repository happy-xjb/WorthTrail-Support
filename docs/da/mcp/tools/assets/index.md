[HTML](https://worthtrail.app/da/mcp/tools/assets/)

# Beholdning, konti og tags

Beholdning, konti og tags. Tilladelser, parametre, resultater og eksempler på kald. Kontrolleret for v1.4.69. Læs [reglerne for tilladelser, svar, fejl og nye forsøg](https://worthtrail.app/da/mcp/tools/#protocol).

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: en kontantkonto med en startsaldo og valuta. En commit returnerer asset_id.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- |
| `balance` | number Påkrævet | Balance i den valuta. |
| `currency` | string Påkrævet | ISO-valutakode, såsom CNY eller USD. |
| `name` | string Påkrævet | Kontonavn. maxLength = 100 / minLength = 1 |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `notes` | string Valgfrit | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfrit | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: oprettelse af et manuelt værdisat aktiv. Svaret indeholder asset_id på commit.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Påkrævet | ISO valutakode. |
| `name` | string Påkrævet | Aktivets navn. maxLength = 100 / minLength = 1 |
| `price` | number Påkrævet | Aktuel værdi pr. enhed. exclusiveMinimum = 0 |
| `quantity` | number Påkrævet | Enheder holdt; 1 for en enkelt vare. exclusiveMinimum = 0 |
| `average_cost` | number Valgfrit | Valgfri pris pr. enhed. minimum = 0 |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `notes` | string Valgfrit | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `symbol` | string Valgfrit | Valgfri kort kode; standard til navnet. maxLength = 20 |
| `tags` | object Valgfrit | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: åbning af en citeret position fra et søgeresultat, inklusive eksisterende symbolmatches. Svaret indeholder asset_id på commit.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number Påkrævet | Afholdte enheder. exclusiveMinimum = 0 |
| `result_id` | string Påkrævet | Fra search_assets, såsom yahooFinance-ETN. |
| `allow_duplicate` | boolean Valgfrit | Standard er false, hvilket afviser en notering, der allerede er afholdt. true tilføjer en separat position for den samme liste, såsom en på en anden konto. |
| `average_cost` | number Valgfrit | Valgfri gennemsnitspris pr. enhed i aktivets valuta. Uden det spores ingen omkostninger eller gevinst. Påkrævet med cash_account_id, hvor det er købsprisen. minimum = 0 |
| `cash_account_id` | string Valgfrit | Valgfri kontantkonto i samme valuta, som betalte for den. |
| `date` | string Valgfrit | Da du begyndte at holde aktivet: ISO 8601 eller YYYY-MM-DD for middag lokal tid. Standard til nu. |
| `fee` | number Valgfrit | Valgfrit åbningstransaktionsgebyr i aktivets valuta. Tilføjer til det oprindelige omkostningsgrundlag og likviditetsstrøm. Kræver average_cost. minimum = 0 |
| `name` | string Valgfrit | Valgfrit navn, der skal vises i stedet for markedsnavnet. maxLength = 100 |
| `notes` | string Valgfrit | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfrit | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Kontroller før registrering af op til 50 citerede åbningspositioner. En vellykket commit returnerer asset_ids. En afvist forhåndsvisning returnerer status afvist med varedetaljer og ingen kode.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] Påkrævet |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Påkrævet | Afholdte enheder. exclusiveMinimum = 0 |
| `items[].result_id` | string Påkrævet | Fra search_assets, såsom yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Valgfrit | Standard er false, hvilket afviser en notering, der allerede er afholdt. true tilføjer en separat position for den samme liste, såsom en på en anden konto. |
| `items[].average_cost` | number Valgfrit | Valgfri gennemsnitspris pr. enhed i aktivets valuta. Uden det spores ingen omkostninger eller gevinst. Påkrævet med cash_account_id, hvor det er købsprisen. minimum = 0 |
| `items[].cash_account_id` | string Valgfrit | Valgfri kontantkonto i samme valuta, som betalte for den. |
| `items[].date` | string Valgfrit | Da du begyndte at holde aktivet: ISO 8601 eller YYYY-MM-DD for middag lokal tid. Standard til nu. |
| `items[].fee` | number Valgfrit | Valgfrit åbningstransaktionsgebyr i aktivets valuta. Tilføjer til det oprindelige omkostningsgrundlag og likviditetsstrøm. Kræver average_cost. minimum = 0 |
| `items[].name` | string Valgfrit | Valgfrit navn, der skal vises i stedet for markedsnavnet. maxLength = 100 |
| `items[].notes` | string Valgfrit | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `items[].tags` | object Valgfrit | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: lukning af hele positionen, eventuelt afregning af kontanter. Dens lukkedato skal rumme tidligere handler.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | En åben position (ikke kontanter eller et tidsindskud) fra list_positions. |
| `cash_account_id` | string Valgfrit | Valgfri kontantkonto i samme valuta, der modtager provenuet. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `fee` | number Valgfrit | Valgfrit transaktionsgebyr for lukning af positionen i den pågældende positions valuta. minimum = 0 |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfrit | Pris pr. enhed; standard til den aktuelle pris. minimum = 0 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: permanent sletning af en investeringsposition, kontantkonto eller indskud og dens historie.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | Fra list_positions. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser en forhåndsvisning, før det registrerer følgende ændring: sletning af én manuel pris identificeret ved dets aktiv og registrerings-id.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | Det manuelt værdisatte aktiv. |
| `record_id` | string Påkrævet | Fra list_asset_prices. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: sletning af en gruppe og fjernelse af dens tags fra beholdninger og passiver. Dette kan ikke fortrydes.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string Påkrævet | Fra list_tags. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder prishistorik og registrerings-id'er for et manuelt værdisat aktiv.

Resultatfelter (hvis relevant) · `asset` · `currency` · `current_price` · `prices`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | Et manuelt værdisat aktiv fra list_positions. |

### Eksempel på kald · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Læsning · aktivér agentadgang, og lås appen op

Besvarelsen indeholder lukkede positioner og afviklede indlån med lukkedatoer og tilgængelige realiserede resultater.

Resultatfelter (hvis relevant) · `positions` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- |
| `end_date` | string Valgfrit | Lukket på eller før denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfrit | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfrit | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfrit | Lukket på eller efter denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kald · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder en sideoversigt over slettede aktiver og passiver og tilhørende poster.

Resultatfelter (hvis relevant) · `records` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- |
| `limit` | integer Valgfrit | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfrit | Rækker at springe over til næste side. Standard er 0. minimum = 0 |

### Eksempel på kald · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder taggrupper, tagnavne og ID'er for konto eller anden gruppering.

Resultatfelter (hvis relevant) · `groups`

Dette værktøj tager ingen inputparametre.

### Eksempel på kald · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: en manuel enhedspris på en dato. Den seneste værdiansættelse kan sætte den aktuelle pris.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | Et manuelt værdisat aktiv fra list_positions. |
| `price` | number Påkrævet | Værdi pr. enhed i aktivets valuta. exclusiveMinimum = 0 |
| `date` | string Valgfrit | Dagen, YYYY-MM-DD. Standard til i dag; kan ikke være i fremtiden eller før aktivet blev tilføjet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: oprettelse eller ændring af en taggruppe og dens ordnede tags.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string Påkrævet | Gruppenavn, såsom konto eller risiko. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Påkrævet | Gruppens tags, i rækkefølge. maxItems = 50 / minItems = 1 |
| `group_id` | string Valgfrit | Valgfri gruppe at redigere, fra list_tags. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder matchede markedsinstrumenter og resultat-id'er. Kilde og valuta indsnævrer søgningen.

Resultatfelter (hvis relevant) · `results`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- |
| `query` | string Påkrævet | Et symbol eller navn, såsom AAPL, D eller 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Valgfrit | Valgfrit valutafilter på søgeresultater. |
| `source` | string Valgfrit | Valgfrit datakildefilter for kun at søge efter den kilde. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: ændring af en investeringspositions navn, tags, note eller tilføjelsesdato.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | Fra list_positions. |
| `added_date` | string Valgfrit | Da du begyndte at holde aktivet (en kontantkontos saldo starter), ISO 8601 eller YYYY-MM-DD (middag lokal tid). Det kan flytte tidligere eller senere kun op til dets første handel eller kontantindgang. At flytte den flytter ikke den handel, der åbnede positionen; ændre det med update_transaction. |
| `name` | string Valgfrit | Nyt navn. For et markedsaktiv går en tom streng tilbage til markedsnavnet. maxLength = 100 |
| `notes` | string Valgfrit | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfrit | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: redigering af en lukket position og genberegning af realiseret gevinst og tilknyttede kontanter.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | En lukket position fra list_closed_positions. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `fee` | number | null Valgfrit | Opdateret afsluttende transaktionsgebyr i positionens valuta; videregive null for at rydde. Gælder kun, når der eksisterer en lukkehandel. minimum = 0 |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfrit | Opdateret lukkekurs pr. enhed i positionens valuta. minimum = 0 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Relaterede vejledninger

- [Oversigt over MCP-værktøjer](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik for porteføljen og MCP](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
