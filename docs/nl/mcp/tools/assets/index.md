[HTML](https://worthtrail.app/nl/mcp/tools/assets/)

# Posities, rekeningen en tags

Posities, rekeningen en tags. Machtigingen, invoerparameters, resultaten en voorbeeldaanroepen. Gecontroleerd voor v1.4.69. Lees de [regels voor machtigingen, antwoorden, fouten en herhaalde verzoeken](https://worthtrail.app/nl/mcp/tools/#protocol).

## Tools op deze pagina

- [`add_cash_account`](https://worthtrail.app/nl/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/nl/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/nl/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/nl/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/nl/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/nl/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/nl/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/nl/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/nl/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/nl/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/nl/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/nl/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/nl/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/nl/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/nl/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/nl/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/nl/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat hij de volgende wijziging registreert: een geldrekening met een startsaldo en valuta. Een commit retourneert asset_id.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `balance` | number Vereist | Saldo in die valuta. |
| `currency` | string Vereist | ISO-valutacode, zoals CNY of USD. |
| `name` | string Vereist | Accountnaam. maxLength = 100 / minLength = 1 |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het aanmaken van een handmatig gewaardeerd actief. Het antwoord bevat asset_id bij commit.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Vereist | ISO-valutacode. |
| `name` | string Vereist | Naam van item. maxLength = 100 / minLength = 1 |
| `price` | number Vereist | Actuele waarde per eenheid. exclusiveMinimum = 0 |
| `quantity` | number Vereist | Bewaarde eenheden; 1 voor één item. exclusiveMinimum = 0 |
| `average_cost` | number Optioneel | Optionele kosten per eenheid. minimum = 0 |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `symbol` | string Optioneel | Optionele korte code; standaard de naam. maxLength = 20 |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het openen van een geciteerde positie vanuit een zoekresultaat, inclusief bestaande symboolovereenkomsten. Het antwoord bevat asset_id bij commit.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number Vereist | Eenheden vastgehouden. exclusiveMinimum = 0 |
| `result_id` | string Vereist | Van search_assets, zoals yahooFinance-ETN. |
| `allow_duplicate` | boolean Optioneel | Standaard ingesteld op false, waardoor een reeds bestaande vermelding wordt geweigerd. true voegt een afzonderlijke positie van dezelfde vermelding toe, zoals een positie in een ander account. |
| `average_cost` | number Optioneel | Optionele gemiddelde kosten per eenheid in de valuta van het activum. Zonder dit worden geen kosten of baten bijgehouden. Vereist met cash_account_id, waarbij dit de aankoopprijs is. minimum = 0 |
| `cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta waarin ervoor is betaald. |
| `date` | string Optioneel | Wanneer u het actief begon aan te houden: ISO 8601, of YYYY-MM-DD voor middag lokale tijd. Standaard ingesteld op nu. |
| `fee` | number Optioneel | Optionele openingstransactiekosten in de valuta van het activum. Voegt toe aan de initiële kostenbasis en de uitgaande kasstroom. Vereist average_cost. minimum = 0 |
| `name` | string Optioneel | Optionele naam om weer te geven in plaats van de marktnaam. maxLength = 100 |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Controleert vóór het opnemen van maximaal 50 geciteerde openingsposities. Een succesvolle commit retourneert asset_ids. Een afgewezen voorbeeld retourneert de status afgewezen met itemdetails en zonder code.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] Vereist |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Vereist | Eenheden vastgehouden. exclusiveMinimum = 0 |
| `items[].result_id` | string Vereist | Van search_assets, zoals yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Optioneel | Standaard ingesteld op false, waardoor een reeds bestaande vermelding wordt geweigerd. true voegt een afzonderlijke positie van dezelfde vermelding toe, zoals een positie in een ander account. |
| `items[].average_cost` | number Optioneel | Optionele gemiddelde kosten per eenheid in de valuta van het activum. Zonder dit worden geen kosten of baten bijgehouden. Vereist met cash_account_id, waarbij dit de aankoopprijs is. minimum = 0 |
| `items[].cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta waarin ervoor is betaald. |
| `items[].date` | string Optioneel | Wanneer u het actief begon aan te houden: ISO 8601, of YYYY-MM-DD voor middag lokale tijd. Standaard ingesteld op nu. |
| `items[].fee` | number Optioneel | Optionele openingstransactiekosten in de valuta van het activum. Voegt toe aan de initiële kostenbasis en de uitgaande kasstroom. Vereist average_cost. minimum = 0 |
| `items[].name` | string Optioneel | Optionele naam om weer te geven in plaats van de marktnaam. maxLength = 100 |
| `items[].notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `items[].tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat het de volgende wijziging registreert: de gehele positie sluiten, eventueel contant afrekenen. De sluitingsdatum moet geschikt zijn voor eerdere transacties.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Een open positie (geen contant geld of een termijndeposito), vanaf list_positions. |
| `cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta die de opbrengst ontvangt. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `fee` | number Optioneel | Optionele transactiekosten voor het sluiten van de positie, in de valuta van die positie. minimum = 0 |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `price` | number Optioneel | Prijs per eenheid; standaard op de huidige prijs. minimum = 0 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat het de volgende wijziging registreert: permanente verwijdering van een investeringspositie, geldrekening of storting en de geschiedenis ervan.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Vanaf list_positions. |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het verwijderen van één handmatige prijs, geïdentificeerd door het activa- en record-ID.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Het handmatig gewaardeerde actief. |
| `record_id` | string Vereist | Vanaf list_asset_prices. |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het verwijderen van een groep en het verwijderen van de tags van holdings en passiva. Dit kan niet ongedaan worden gemaakt.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string Vereist | Vanaf list_tags. |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat de prijsgeschiedenis en record-ID's voor een handmatig gewaardeerd activum.

Resultaatvelden (indien van toepassing) · `asset` · `currency` · `current_price` · `prices`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Een handmatig gewaardeerd actief, vanaf list_positions. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat gesloten posities en verrekende deposito's met sluitingsdata en beschikbare gerealiseerde resultaten.

Resultaatvelden (indien van toepassing) · `positions` · `next_offset`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- |
| `end_date` | string Optioneel | Op of vóór deze dag gesloten. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optioneel | Standaard ingesteld op 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Optioneel | Rijen om over te slaan, voor de volgende pagina. Standaard ingesteld op 0. minimum = 0 |
| `start_date` | string Optioneel | Op of na deze dag gesloten. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat een gepagineerde geschiedenis van verwijderde activa en passiva en bijbehorende records.

Resultaatvelden (indien van toepassing) · `records` · `next_offset`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- |
| `limit` | integer Optioneel | Standaard ingesteld op 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Optioneel | Rijen om over te slaan, voor de volgende pagina. Standaard ingesteld op 0. minimum = 0 |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat taggroepen, tagnamen en ID's voor account- of andere groeperingen.

Resultaatvelden (indien van toepassing) · `groups`

Deze tool gebruikt geen invoerparameters.

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: een handmatige eenheidsprijs op een datum. De laatste taxatie kan de huidige prijs bepalen.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Een handmatig gewaardeerd actief, vanaf list_positions. |
| `price` | number Vereist | Waarde per eenheid in de valuta van het activum. exclusiveMinimum = 0 |
| `date` | string Optioneel | De dag, YYYY-MM-DD. Standaard ingesteld op vandaag; kan niet in de toekomst liggen of voordat het activum werd toegevoegd. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het maken of wijzigen van een taggroep en de bijbehorende geordende tags.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string Vereist | Groepsnaam, zoals Account of Risico. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Vereist | De tags van de groep, op volgorde. maxItems = 50 / minItems = 1 |
| `group_id` | string Optioneel | Optionele groep om te bewerken, vanaf list_tags. |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat overeenkomende marktinstrumenten en resultaat-ID's. Bron en valuta verfijnen de zoekopdracht.

Resultaatvelden (indien van toepassing) · `results`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- |
| `query` | string Vereist | Een symbool of naam, zoals AAPL, D of 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Optioneel | Optioneel valutafilter op zoekresultaten. |
| `source` | string Optioneel | Optioneel gegevensbronfilter om alleen die bron te doorzoeken. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het wijzigen van de naam van een investeringspositie, tags, notitie of toegevoegde datum.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Vanaf list_positions. |
| `added_date` | string Optioneel | Wanneer u het actief begon aan te houden (begin van het saldo van een geldrekening), ISO 8601 of YYYY-MM-DD (middag lokale tijd). Het kan eerder of later bewegen tot aan de eerste transactie of contante invoer. Als u deze verplaatst, wordt de transactie die de positie heeft geopend niet verplaatst; verander dat met update_transaction. |
| `name` | string Optioneel | Nieuwe naam. Voor een marktactivum gaat een lege string terug naar de marktnaam. maxLength = 100 |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het bewerken van een gesloten positie en het herberekenen van gerealiseerde winst en gekoppelde contanten.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Een gesloten positie, vanaf list_closed_positions. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `fee` | number | null Optioneel | Bijgewerkte sluitingstransactiekosten in de valuta van de positie; passeer null om te wissen. Alleen van toepassing als er een sluitingstransactie bestaat. minimum = 0 |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `price` | number Optioneel | Bijgewerkte slotkoers per eenheid in de valuta van de positie. minimum = 0 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Gerelateerde handleidingen

- [Overzicht van MCP-tools](https://worthtrail.app/nl/mcp/tools/)
- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Versiegeschiedenis van de portefeuille en MCP](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
