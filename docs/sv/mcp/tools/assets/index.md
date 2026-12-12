[HTML](https://worthtrail.app/sv/mcp/tools/assets/)

# Innehav, konton och taggar

Innehav, konton och taggar: behörigheter, parametrar, resultat och exempelanrop. Verifierad mot v1.4.69. Läs de [gemensamma reglerna för behörigheter, svar, fel och omförsök](https://worthtrail.app/sv/mcp/tools/#protocol).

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar skapande av ett likvidkonto med ingående saldo och valuta. Returnerar asset_id vid sparande.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `balance` | number Obligatorisk | Saldo i den valutan. |
| `currency` | string Obligatorisk | ISO-valutakod, som CNY eller USD. |
| `name` | string Obligatorisk | Kontonamn. maxLength = 100 / minLength = 1 |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `notes` | string Valfri | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `tags` | object Valfri | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar skapande av en manuellt värderad tillgång. Returnerar asset_id vid sparande.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `currency` | string Obligatorisk | ISO valutakod. |
| `name` | string Obligatorisk | Tillgångens namn. maxLength = 100 / minLength = 1 |
| `price` | number Obligatorisk | Aktuellt värde per enhet. exclusiveMinimum = 0 |
| `quantity` | number Obligatorisk | Innehavda enheter; 1 för ett enda föremål. exclusiveMinimum = 0 |
| `average_cost` | number Valfri | Valfri kostnad per enhet. minimum = 0 |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `notes` | string Valfri | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `symbol` | string Valfri | Valfri kortkod; standard till namnet. maxLength = 20 |
| `tags` | object Valfri | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar öppning av ett börsnoterat innehav från ett sökresultat, inklusive befintliga tickerträffar. Returnerar asset_id vid sparande.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `quantity` | number Obligatorisk | Enheter som hålls. exclusiveMinimum = 0 |
| `result_id` | string Obligatorisk | Från search_assets, till exempel yahooFinance-ETN. |
| `allow_duplicate` | boolean Valfri | Standardinställningen är false, vilket vägrar en notering som redan finns. true lägger till en separat position för samma lista, till exempel en i ett annat konto. |
| `average_cost` | number Valfri | Valfri genomsnittlig kostnad per enhet i tillgångens valuta. Utan det spåras inga kostnader eller vinster. Krävs med cash_account_id, där det är inköpspriset. minimum = 0 |
| `cash_account_id` | string Valfri | Valfritt likvidkonto i samma valuta som betalade för det. |
| `date` | string Valfri | När du började hålla tillgången: ISO 8601, eller YYYY-MM-DD för middag lokal tid. Standard till nu. |
| `fee` | number Valfri | Valfri öppningstransaktionsavgift i tillgångens valuta. Lägger till initial kostnadsbas och kassautflöde. Kräver average_cost. minimum = 0 |
| `name` | string Valfri | Valfritt namn att visa istället för marknadsnamnet. maxLength = 100 |
| `notes` | string Valfri | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `tags` | object Valfri | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Validerar upp till 50 börsnoterade ingångspositioner. Vid sparande returneras asset_ids; en avvisad förhandsgranskning returnerar status rejected med detaljer utan kod.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `items` | array[object] Obligatorisk |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Obligatorisk | Enheter som hålls. exclusiveMinimum = 0 |
| `items[].result_id` | string Obligatorisk | Från search_assets, till exempel yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Valfri | Standardinställningen är false, vilket vägrar en notering som redan finns. true lägger till en separat position för samma lista, till exempel en i ett annat konto. |
| `items[].average_cost` | number Valfri | Valfri genomsnittlig kostnad per enhet i tillgångens valuta. Utan det spåras inga kostnader eller vinster. Krävs med cash_account_id, där det är inköpspriset. minimum = 0 |
| `items[].cash_account_id` | string Valfri | Valfritt likvidkonto i samma valuta som betalade för det. |
| `items[].date` | string Valfri | När du började hålla tillgången: ISO 8601, eller YYYY-MM-DD för middag lokal tid. Standard till nu. |
| `items[].fee` | number Valfri | Valfri öppningstransaktionsavgift i tillgångens valuta. Lägger till initial kostnadsbas och kassautflöde. Kräver average_cost. minimum = 0 |
| `items[].name` | string Valfri | Valfritt namn att visa istället för marknadsnamnet. maxLength = 100 |
| `items[].notes` | string Valfri | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `items[].tags` | object Valfri | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar full stängning av en position, valfritt med likvidavräkning. Stängningsdatumet måste fungera med tidigare affärer.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | En öppen position (inte kontanter eller en tidsinsättning), från list_positions. |
| `cash_account_id` | string Valfri | Valfritt likvidkonto i samma valuta som tar emot intäkterna. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `fee` | number Valfri | Valfri transaktionsavgift för att stänga positionen, i positionens valuta. minimum = 0 |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `price` | number Valfri | Pris per enhet; standard till det aktuella priset. minimum = 0 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar permanent radering av ett innehav, likvidkonto eller fasträntekonto samt all dess historik.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Från list_positions. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar radering av ett manuellt pris identifierat av tillgångs- och post-ID.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Den manuellt värderade tillgången. |
| `record_id` | string Obligatorisk | Från list_asset_prices. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar borttagning av en taggrupp och dess taggar från innehav och skulder. Kan inte ångras.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `group_id` | string Obligatorisk | Från list_tags. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar prishistorik och post-ID:n för en manuellt värderad tillgång.

Resultatfält (i förekommande fall) · `asset` · `currency` · `current_price` · `prices`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | En manuellt värderad tillgång, från list_positions. |

### Exempelanrop · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Läsning · Agentåtkomst aktiverad och appen upplåst

Listar stängda positioner och avslutade fasträntekonton med stängningsdatum och tillgängligt realiserat resultat.

Resultatfält (i förekommande fall) · `positions` · `next_offset`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `end_date` | string Valfri | Stängt på eller före denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valfri | Standard är 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valfri | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `start_date` | string Valfri | Stängt på eller efter denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exempelanrop · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar en sidindelad historik över raderade tillgångar, skulder och tillhörande poster.

Resultatfält (i förekommande fall) · `records` · `next_offset`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `limit` | integer Valfri | Standard är 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valfri | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |

### Exempelanrop · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar taggrupper, taggnamn och ID:n för gruppering per konto eller annat kriterium.

Resultatfält (i förekommande fall) · `groups`

Inga indataparametrar.

### Exempelanrop · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar ett manuellt enhetspris på ett datum. Den senaste värderingen kan sätta aktuellt pris.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | En manuellt värderad tillgång, från list_positions. |
| `price` | number Obligatorisk | Värde per enhet i tillgångens valuta. exclusiveMinimum = 0 |
| `date` | string Valfri | Dagen, YYYY-MM-DD. Standard till idag; kan inte vara i framtiden eller innan tillgången lades till. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar skapande eller ändring av en taggrupp och ordningen på dess taggar.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `name` | string Obligatorisk | Gruppnamn, som konto eller risk. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Obligatorisk | Gruppens taggar, i ordning. maxItems = 50 / minItems = 1 |
| `group_id` | string Valfri | Valfri grupp att redigera, från list_tags. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar matchande marknadsinstrument och resultat-ID:n. Källa och valuta snävar in sökningen.

Resultatfält (i förekommande fall) · `results`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `query` | string Obligatorisk | En symbol eller ett namn, som AAPL, D eller 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Valfri | Valfritt valutafilter för sökresultat. |
| `source` | string Valfri | Valfritt datakällfilter för att endast söka efter den källan. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar ändring av namn, taggar, anteckning eller tilläggsdatum för ett innehav.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Från list_positions. |
| `added_date` | string Valfri | När du började hålla tillgången (ett kontantkontos saldo startar), ISO 8601 eller YYYY-MM-DD (middag lokal tid). Den kan flyttas tidigare, eller senare endast fram till dess första handel eller kontantinträde. Att flytta den flyttar inte handeln som öppnade positionen; ändra det med update_transaction. |
| `name` | string Valfri | Nytt namn. För en marknadstillgång går en tom sträng tillbaka till marknadsnamnet. maxLength = 100 |
| `notes` | string Valfri | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `tags` | object Valfri | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar redigering av en stängd position med omräkning av realiserad vinst och kopplad likvidpost.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Ett stängt läge, från list_closed_positions. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `fee` | number | null Valfri | Uppdaterad stängningstransaktionsavgift i positionens valuta; passera null för att rensa. Gäller endast när en avslutande handel finns. minimum = 0 |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `price` | number Valfri | Uppdaterat slutkurs per enhet i positionens valuta. minimum = 0 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

- [WorthTrail MCP-verktygsreferens](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
