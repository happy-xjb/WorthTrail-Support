[HTML](https://worthtrail.app/sv/mcp/tools/assets/)

# Innehav, konton och taggar

Innehav, konton och taggar. Behörigheter, parametrar, resultat och exempel på anrop. Kontrollerat för v1.4.69. Läs om [behörigheter, svar, fel och nya försök](https://worthtrail.app/sv/mcp/tools/#protocol).

## Verktyg på den här sidan

- [`add_cash_account`](https://worthtrail.app/sv/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/sv/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/sv/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/sv/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/sv/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/sv/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/sv/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/sv/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/sv/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/sv/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/sv/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/sv/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/sv/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/sv/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/sv/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/sv/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/sv/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: ett kontantkonto med ett startsaldo och valuta. En commit returnerar asset_id.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- |
| `balance` | number Obligatoriskt | Saldo i den valutan. |
| `currency` | string Obligatoriskt | ISO-valutakod, som CNY eller USD. |
| `name` | string Obligatoriskt | Kontonamn. maxLength = 100 / minLength = 1 |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `notes` | string Valfritt | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `tags` | object Valfritt | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: skapa en manuellt värderad tillgång. Svaret innehåller asset_id på commit.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Obligatoriskt | ISO valutakod. |
| `name` | string Obligatoriskt | Tillgångens namn. maxLength = 100 / minLength = 1 |
| `price` | number Obligatoriskt | Aktuellt värde per enhet. exclusiveMinimum = 0 |
| `quantity` | number Obligatoriskt | Innehavda enheter; 1 för ett enda föremål. exclusiveMinimum = 0 |
| `average_cost` | number Valfritt | Valfri kostnad per enhet. minimum = 0 |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `notes` | string Valfritt | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `symbol` | string Valfritt | Valfri kortkod; standard till namnet. maxLength = 20 |
| `tags` | object Valfritt | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: öppna en citerad position från ett sökresultat, inklusive befintliga symbolmatchningar. Svaret innehåller asset_id på commit.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number Obligatoriskt | Enheter som hålls. exclusiveMinimum = 0 |
| `result_id` | string Obligatoriskt | Från search_assets, till exempel yahooFinance-ETN. |
| `allow_duplicate` | boolean Valfritt | Standardinställningen är false, vilket vägrar en notering som redan finns. true lägger till en separat position för samma lista, till exempel en i ett annat konto. |
| `average_cost` | number Valfritt | Valfri genomsnittlig kostnad per enhet i tillgångens valuta. Utan det spåras inga kostnader eller vinster. Krävs med cash_account_id, där det är inköpspriset. minimum = 0 |
| `cash_account_id` | string Valfritt | Valfritt kontantkonto i samma valuta som betalade för det. |
| `date` | string Valfritt | När du började hålla tillgången: ISO 8601, eller YYYY-MM-DD för middag lokal tid. Standard till nu. |
| `fee` | number Valfritt | Valfri öppningstransaktionsavgift i tillgångens valuta. Lägger till initial kostnadsbas och kassautflöde. Kräver average_cost. minimum = 0 |
| `name` | string Valfritt | Valfritt namn att visa istället för marknadsnamnet. maxLength = 100 |
| `notes` | string Valfritt | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `tags` | object Valfritt | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Kontrollerar före inspelning av upp till 50 noterade öppningspositioner. En framgångsrik commit returnerar asset_ids. En avvisad förhandsgranskning returnerar status avvisad med artikeldetaljer och ingen kod.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] Obligatoriskt |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Obligatoriskt | Enheter som hålls. exclusiveMinimum = 0 |
| `items[].result_id` | string Obligatoriskt | Från search_assets, till exempel yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Valfritt | Standardinställningen är false, vilket vägrar en notering som redan finns. true lägger till en separat position för samma lista, till exempel en i ett annat konto. |
| `items[].average_cost` | number Valfritt | Valfri genomsnittlig kostnad per enhet i tillgångens valuta. Utan det spåras inga kostnader eller vinster. Krävs med cash_account_id, där det är inköpspriset. minimum = 0 |
| `items[].cash_account_id` | string Valfritt | Valfritt kontantkonto i samma valuta som betalade för det. |
| `items[].date` | string Valfritt | När du började hålla tillgången: ISO 8601, eller YYYY-MM-DD för middag lokal tid. Standard till nu. |
| `items[].fee` | number Valfritt | Valfri öppningstransaktionsavgift i tillgångens valuta. Lägger till initial kostnadsbas och kassautflöde. Kräver average_cost. minimum = 0 |
| `items[].name` | string Valfritt | Valfritt namn att visa istället för marknadsnamnet. maxLength = 100 |
| `items[].notes` | string Valfritt | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `items[].tags` | object Valfritt | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: stängning av hela positionen, valfritt betalning av kontanter. Dess slutdatum måste anpassas till tidigare affärer.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | En öppen position (inte kontanter eller en tidsinsättning), från list_positions. |
| `cash_account_id` | string Valfritt | Valfritt kontantkonto i samma valuta som tar emot intäkterna. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `fee` | number Valfritt | Valfri transaktionsavgift för att stänga positionen, i positionens valuta. minimum = 0 |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `price` | number Valfritt | Pris per enhet; standard till det aktuella priset. minimum = 0 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: permanent radering av en investeringsposition, kassakonto eller insättning och dess historik.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Från list_positions. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: ta bort ett manuellt pris som identifieras av dess tillgång och post-ID.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Den manuellt värderade tillgången. |
| `record_id` | string Obligatoriskt | Från list_asset_prices. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: ta bort en grupp och ta bort dess taggar från innehav och skulder. Detta kan inte ångras.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string Obligatoriskt | Från list_tags. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller prishistorik och post-ID:n för en manuellt värderad tillgång.

Resultatfält (i tillämpliga fall) · `asset` · `currency` · `current_price` · `prices`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | En manuellt värderad tillgång, från list_positions. |

### Anropsexempel · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller stängda positioner och avvecklade inlåning med slutdatum och tillgängliga realiserade resultat.

Resultatfält (i tillämpliga fall) · `positions` · `next_offset`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- |
| `end_date` | string Valfritt | Stängt på eller före denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valfritt | Standard är 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valfritt | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `start_date` | string Valfritt | Stängt på eller efter denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Anropsexempel · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller en sidaad historik över raderade tillgångar och skulder och tillhörande poster.

Resultatfält (i tillämpliga fall) · `records` · `next_offset`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- |
| `limit` | integer Valfritt | Standard är 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valfritt | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |

### Anropsexempel · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller tagggrupper, taggnamn och ID:n för konto eller annan gruppering.

Resultatfält (i tillämpliga fall) · `groups`

Detta verktyg tar inga indataparametrar.

### Anropsexempel · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: ett manuellt enhetspris på ett datum. Den senaste värderingen kan ställa in det aktuella priset.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | En manuellt värderad tillgång, från list_positions. |
| `price` | number Obligatoriskt | Värde per enhet i tillgångens valuta. exclusiveMinimum = 0 |
| `date` | string Valfritt | Dagen, YYYY-MM-DD. Standard till idag; kan inte vara i framtiden eller innan tillgången lades till. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: skapa eller ändra en tagggrupp och dess ordnade taggar.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string Obligatoriskt | Gruppnamn, som konto eller risk. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Obligatoriskt | Gruppens taggar, i ordning. maxItems = 50 / minItems = 1 |
| `group_id` | string Valfritt | Valfri grupp att redigera, från list_tags. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller matchade marknadsinstrument och resultat-ID. Källa och valuta begränsar sökningen.

Resultatfält (i tillämpliga fall) · `results`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- |
| `query` | string Obligatoriskt | En symbol eller ett namn, som AAPL, D eller 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Valfritt | Valfritt valutafilter på sökresultat. |
| `source` | string Valfritt | Valfritt datakällfilter för att endast söka efter den källan. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: ändring av en investeringspositions namn, taggar, anteckning eller tillagda datum.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Från list_positions. |
| `added_date` | string Valfritt | När du började hålla tillgången (ett kontantkontos saldo startar), ISO 8601 eller YYYY-MM-DD (middag lokal tid). Den kan flyttas tidigare, eller senare endast fram till dess första handel eller kontantinträde. Att flytta den flyttar inte handeln som öppnade positionen; ändra det med update_transaction. |
| `name` | string Valfritt | Nytt namn. För en marknadstillgång går en tom sträng tillbaka till marknadsnamnet. maxLength = 100 |
| `notes` | string Valfritt | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `tags` | object Valfritt | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: redigera en stängd position och omräkning av realiserad vinst och länkade kontanter.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Ett stängt läge, från list_closed_positions. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `fee` | number | null Valfritt | Uppdaterad stängningstransaktionsavgift i positionens valuta; passera null för att rensa. Gäller endast när en avslutande handel finns. minimum = 0 |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `price` | number Valfritt | Uppdaterat slutkurs per enhet i positionens valuta. minimum = 0 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Relaterade guider

- [Referens för MCP-verktyg](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik för portföljen och MCP](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
