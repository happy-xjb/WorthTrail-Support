[HTML](https://worthtrail.app/nl/mcp/tools/assets/)

# Posities, rekeningen en tags

Posities, rekeningen en tags – rechten, parameters, resultaten en voorbeeldaanroepen. Gecontroleerd voor v1.4.69. Lees de [gedeelde regels voor rechten, antwoorden, fouten en opnieuw proberen](https://worthtrail.app/nl/mcp/tools/#protocol).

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

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het aanmaken van een geldrekening met beginsaldo en valuta. Geeft asset_id terug na opslaan.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `balance` | number Verplicht | Saldo in die valuta. |
| `currency` | string Verplicht | ISO-valutacode, zoals CNY of USD. |
| `name` | string Verplicht | Accountnaam. maxLength = 100 / minLength = 1 |
| `date` | string Optioneel | Tijdstip: ISO 8601 (lokale tijd zonder tijdzoneverschil) of YYYY-MM-DD voor 12:00 uur die dag. Standaard nu. Mag niet in de toekomst liggen. |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het aanmaken van een handmatig gewaardeerd bezit. Geeft asset_id terug na opslaan.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `currency` | string Verplicht | ISO-valutacode. |
| `name` | string Verplicht | Naam van item. maxLength = 100 / minLength = 1 |
| `price` | number Verplicht | Actuele waarde per eenheid. exclusiveMinimum = 0 |
| `quantity` | number Verplicht | Bewaarde eenheden; 1 voor één item. exclusiveMinimum = 0 |
| `average_cost` | number Optioneel | Optionele kosten per eenheid. minimum = 0 |
| `date` | string Optioneel | Tijdstip: ISO 8601 (lokale tijd zonder tijdzoneverschil) of YYYY-MM-DD voor 12:00 uur die dag. Standaard nu. Mag niet in de toekomst liggen. |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `symbol` | string Optioneel | Optionele korte code; standaard de naam. maxLength = 20 |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het openen van een beursgenoteerde positie vanuit een zoekresultaat, inclusief melding van bestaande matches. Geeft asset_id terug na opslaan.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `quantity` | number Verplicht | Eenheden vastgehouden. exclusiveMinimum = 0 |
| `result_id` | string Verplicht | Van search_assets, zoals yahooFinance-ETN. |
| `allow_duplicate` | boolean Optioneel | Standaard ingesteld op false, waardoor een reeds bestaande vermelding wordt geweigerd. true voegt een afzonderlijke positie van dezelfde vermelding toe, zoals een positie in een ander account. |
| `average_cost` | number Optioneel | Optionele gemiddelde kosten per eenheid in de valuta van het activum. Zonder dit worden geen kosten of baten bijgehouden. Vereist met cash_account_id, waarbij dit de aankoopprijs is. minimum = 0 |
| `cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta waarin ervoor is betaald. |
| `date` | string Optioneel | Wanneer je het bezit ging aanhouden: ISO 8601 of YYYY-MM-DD voor 12:00 uur lokale tijd. Standaard nu. |
| `fee` | number Optioneel | Optionele openingstransactiekosten in de valuta van het activum. Voegt toe aan de initiële kostenbasis en de uitgaande kasstroom. Vereist average_cost. minimum = 0 |
| `name` | string Optioneel | Optionele naam om weer te geven in plaats van de marktnaam. maxLength = 100 |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Controleert tot 50 beursgenoteerde beginposities. Bij opslaan worden asset_ids teruggegeven; een afgewezen voorvertoning geeft status rejected met itemdetails en zonder code.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `items` | array[object] Verplicht |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Verplicht | Eenheden vastgehouden. exclusiveMinimum = 0 |
| `items[].result_id` | string Verplicht | Van search_assets, zoals yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Optioneel | Standaard ingesteld op false, waardoor een reeds bestaande vermelding wordt geweigerd. true voegt een afzonderlijke positie van dezelfde vermelding toe, zoals een positie in een ander account. |
| `items[].average_cost` | number Optioneel | Optionele gemiddelde kosten per eenheid in de valuta van het activum. Zonder dit worden geen kosten of baten bijgehouden. Vereist met cash_account_id, waarbij dit de aankoopprijs is. minimum = 0 |
| `items[].cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta waarin ervoor is betaald. |
| `items[].date` | string Optioneel | Wanneer je het bezit ging aanhouden: ISO 8601 of YYYY-MM-DD voor 12:00 uur lokale tijd. Standaard nu. |
| `items[].fee` | number Optioneel | Optionele openingstransactiekosten in de valuta van het activum. Voegt toe aan de initiële kostenbasis en de uitgaande kasstroom. Vereist average_cost. minimum = 0 |
| `items[].name` | string Optioneel | Optionele naam om weer te geven in plaats van de marktnaam. maxLength = 100 |
| `items[].notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `items[].tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het volledig sluiten van een positie, optioneel met bijschrijving op een geldrekening. De sluitdatum moet na eerdere transacties liggen.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Verplicht | Een open positie (geen contant geld of een termijndeposito), vanaf list_positions. |
| `cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta die de opbrengst ontvangt. |
| `date` | string Optioneel | Tijdstip: ISO 8601 (lokale tijd zonder tijdzoneverschil) of YYYY-MM-DD voor 12:00 uur die dag. Standaard nu. Mag niet in de toekomst liggen. |
| `fee` | number Optioneel | Optionele transactiekosten voor het sluiten van de positie, in de valuta van die positie. minimum = 0 |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `price` | number Optioneel | Prijs per eenheid; standaard op de huidige prijs. minimum = 0 |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het definitief verwijderen van een positie, geldrekening of spaardeposito inclusief de volledige historie.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Verplicht | Vanaf list_positions. |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het verwijderen van één handmatige prijs op basis van positie- en record-ID.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Verplicht | Het handmatig gewaardeerde actief. |
| `record_id` | string Verplicht | Vanaf list_asset_prices. |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het verwijderen van een taggroep en het loskoppelen van de tags bij posities en schulden. Dit kan niet ongedaan worden gemaakt.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `group_id` | string Verplicht | Vanaf list_tags. |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft de prijshistorie en record-ID's van een handmatig gewaardeerd bezit terug.

Resultaatvelden (indien van toepassing) · `asset` · `currency` · `current_price` · `prices`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Verplicht | Een handmatig gewaardeerd actief, vanaf list_positions. |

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

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft gesloten posities en afgewikkelde spaardeposito's terug met sluitdatum en beschikbaar gerealiseerd resultaat.

Resultaatvelden (indien van toepassing) · `positions` · `next_offset`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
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

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft een gepagineerd overzicht van verwijderde bezittingen, schulden en bijbehorende records terug.

Resultaatvelden (indien van toepassing) · `records` · `next_offset`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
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

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft taggroepen, tagnamen en ID's terug voor groepering per rekening of andere indeling.

Resultaatvelden (indien van toepassing) · `groups`

Geen invoerparameters.

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning van een handmatige stuksprijs op een bepaalde datum. De nieuwste waardering kan als huidige koers gelden.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Verplicht | Een handmatig gewaardeerd actief, vanaf list_positions. |
| `price` | number Verplicht | Waarde per eenheid in de valuta van het activum. exclusiveMinimum = 0 |
| `date` | string Optioneel | De dag, YYYY-MM-DD. Standaard ingesteld op vandaag; kan niet in de toekomst liggen of voordat het activum werd toegevoegd. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het aanmaken of bijwerken van een taggroep en de volgorde van de tags.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `name` | string Verplicht | Groepsnaam, zoals Account of Risico. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Verplicht | De tags van de groep, op volgorde. maxItems = 50 / minItems = 1 |
| `group_id` | string Optioneel | Optionele groep om te bewerken, vanaf list_tags. |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft overeenkomende marktinstrumenten en resultaat-ID's terug. Bron en valuta verfijnen de zoekopdracht.

Resultaatvelden (indien van toepassing) · `results`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `query` | string Verplicht | Een symbool of naam, zoals AAPL, D of 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Optioneel | Optioneel valutafilter voor zoekresultaten. |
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

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het wijzigen van naam, tags, notitie of toevoegdatum van een positie.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Verplicht | Vanaf list_positions. |
| `added_date` | string Optioneel | Wanneer je het bezit ging aanhouden (of de startdatum van een geldrekening): ISO 8601 of YYYY-MM-DD (12:00 uur lokale tijd). Kan worden vervroegd, of verlaat tot hoogstens de eerste transactie of kasboeking. Verplaatsen verschuift niet de openingstransactie; pas die aan met update_transaction. |
| `name` | string Optioneel | Nieuwe naam. Voor een marktactivum gaat een lege string terug naar de marktnaam. maxLength = 100 |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het bewerken van een gesloten positie en het herberekenen van gerealiseerde winst en gekoppelde kasboeking.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Verplicht | Een gesloten positie, vanaf list_closed_positions. |
| `date` | string Optioneel | Tijdstip: ISO 8601 (lokale tijd zonder tijdzoneverschil) of YYYY-MM-DD voor 12:00 uur die dag. Standaard nu. Mag niet in de toekomst liggen. |
| `fee` | number | null Optioneel | Bijgewerkte sluitingstransactiekosten in de valuta van de positie; passeer null om te wissen. Alleen van toepassing als er een sluitingstransactie bestaat. minimum = 0 |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `price` | number Optioneel | Bijgewerkte slotkoers per eenheid in de valuta van de positie. minimum = 0 |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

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

## Gerelateerde gidsen

- [WorthTrail MCP-toolreferentie](https://worthtrail.app/nl/mcp/tools/)
- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Versiegeschiedenis](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
