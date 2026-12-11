[HTML](https://worthtrail.app/nl/mcp/tools/portfolio/)

# Portefeuille, rendement en snapshots

Portefeuille, rendement en snapshots. Machtigingen, invoerparameters, resultaten en voorbeeldaanroepen. Gecontroleerd voor v1.4.69. Lees de [regels voor machtigingen, antwoorden, fouten en herhaalde verzoeken](https://worthtrail.app/nl/mcp/tools/#protocol).

## Tools op deze pagina

- [`create_snapshot`](https://worthtrail.app/nl/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/nl/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/nl/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/nl/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/nl/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/nl/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/nl/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/nl/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

Schrijven · registratie toestaan en voorbeeld bevestigen

Dit hulpmiddel toont een voorbeeld voordat het de volgende wijziging vastlegt: het opslaan van de handmatige momentopname van vandaag, het vervangen van een eerder handmatig record voor vandaag.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: verwijdering op basis van momentopname-ID's. Het kan niet ongedaan worden gemaakt. Automatische geschiedenis kan worden bijgevuld.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- |
| `snapshot_ids` | array[string] Vereist | ID's van list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "delete_snapshots",
  "arguments": {
    "snapshot_ids": [
      "00000000-0000-4000-8000-000000000004"
    ]
  }
}
````

## `get_allocation`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat de activa en passiva van de leden, de nettowaarde en de gewichten voor elke tag in een groep, inclusief niet-getagde items.

Resultaatvelden (indien van toepassing) · `tag_group` · `total_assets` · `groups`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `tag_group_id` | string Vereist | Vanaf list_tags. |
| `currency` | string Optioneel | ISO-valutacode om bedragen in te rapporteren. Standaard ingesteld op de basisvaluta van de gebruiker. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat gedateerde hoeveelheden, prijzen, kosten, waarde en openstaande dividenden voor een open, gesloten of verwijderd item.

Resultaatvelden (indien van toepassing) · `asset_id` · `days` · `next_offset`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Van list_positions, list_closed_positions of een momentopname. |
| `currency` | string Optioneel | ISO-valutacode om bedragen in te rapporteren. Standaard ingesteld op de basisvaluta van de gebruiker. |
| `end_date` | string Optioneel | Laatste dag, inclusief. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optioneel | Standaard ingesteld op 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Optioneel | Rijen om over te slaan, voor de volgende pagina. Standaard ingesteld op 0. minimum = 0 |
| `start_date` | string Optioneel | Eerste dag, inclusief. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_asset_history",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 30
  }
}
````

## `get_cost_basis`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Geeft de kosten en marktwaarde weer van posities met geregistreerde aankoopkosten, hun gerealiseerde en ongerealiseerde winsten of verliezen, en winsten of verliezen uit gesloten posities.

Resultaatvelden (indien van toepassing) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Optioneel | ISO-valutacode om bedragen in te rapporteren. Standaard ingesteld op de basisvaluta van de gebruiker. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat kalenderperioden met verdiensten, rendement en eindwaarde, eventueel inclusief bijdragen.

Resultaatvelden (indien van toepassing) · `period` · `scope` · `periods` · `next_offset`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- |
| `asset_id` | string Optioneel | Gebruikt wanneer scope = asset. |
| `currency` | string Optioneel | ISO-valutacode om bedragen in te rapporteren. Standaard ingesteld op de basisvaluta van de gebruiker. |
| `end_date` | string Optioneel | Alleen periodes die op of vóór deze dag beginnen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Optioneel | Vermeld ook wat elk actief en elke verplichting heeft bijgedragen. Maximaal 400 periodes per gesprek. |
| `limit` | integer Optioneel | Standaard ingesteld op 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Optioneel | Rijen om over te slaan, voor de volgende pagina. Standaard ingesteld op 0. minimum = 0 |
| `period` | string Optioneel | Standaardwaarde: day. day · week · month · year |
| `scope` | string Optioneel | De standaardwaarde is net_worth. Geef voor asset asset_id op voor een open of gesloten positie. Voor tag geeft u tag_group_id op. Om een enkele tag in die groep te selecteren, geeft u ook tag_id op. net_worth · total_assets · asset · tag |
| `start_date` | string Optioneel | Alleen menstruaties die op of na deze dag beginnen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optioneel | Gebruikt wanneer scope = tag. Haal de ID op met list_tags. |
| `tag_id` | string Optioneel | Bij scope = tag specificeert u de ID van één tag in de groep of laat u dit veld weg om de hele groep te selecteren. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_daily_earnings",
  "arguments": {
    "period": "month",
    "include_contributions": true,
    "limit": 12
  }
}
````

## `get_data_status`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Toont de status van marktprijzen, de ingeschakelde marktgegevensbronnen, hiaten in historische gegevens en de voortgang bij het opvullen van deze hiaten.

Resultaatvelden (indien van toepassing) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Deze tool gebruikt geen invoerparameters.

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Toont de huidige en maximale daling en de data van de piek, het dal en het herstel voor elke daling.

Resultaatvelden (indien van toepassing) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string Vereist | 1W, 1M, 3M, 6M en 1Y eindigen nu; MTD en YTD beginnen bij de maand of het jaar; ALL bestrijkt de hele geschiedenis; CUSTOM heeft start_date en end_date nodig. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Optioneel | Gebruikt wanneer scope = asset. |
| `currency` | string Optioneel | ISO-valutacode om bedragen in te rapporteren. Standaard ingesteld op de basisvaluta van de gebruiker. |
| `end_date` | string Optioneel | Laatste dag van een bereik van CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Optioneel | Geef ook de opname van elke dag terug. Standaard ingesteld op false. |
| `scope` | string Optioneel | De standaardwaarde is net_worth. Geef voor asset asset_id op voor een open of gesloten positie. Voor tag geeft u tag_group_id op. Om een enkele tag in die groep te selecteren, geeft u ook tag_id op. net_worth · total_assets · asset · tag |
| `start_date` | string Optioneel | Eerste dag van een bereik van CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optioneel | Gebruikt wanneer scope = tag. Haal de ID op met list_tags. |
| `tag_id` | string Optioneel | Bij scope = tag specificeert u de ID van één tag in de groep of laat u dit veld weg om de hele groep te selecteren. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Toont wisselkoersen ten opzichte van de Amerikaanse dollar en de basisvaluta en identificeert hun bron. Geef een datum op om opgeslagen historische wisselkoersen op te halen.

Resultaatvelden (indien van toepassing) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string Optioneel | Een afgelopen dag; de koersen van zijn dagelijkse record. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat FIRE aannames, reikwijdte, doelstelling, passief inkomen en voortgangsschattingen.

Resultaatvelden (indien van toepassing) · `settings` · `counted_scope` · `counted` · `passive_income`

Deze tool gebruikt geen invoerparameters.

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Toont het nettovermogen, de bezittingen, de schulden, het aantal posities en het resultaat op posities met een vastgelegde aankoopwaarde.

Resultaatvelden (indien van toepassing) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- |
| `currency` | string Optioneel | ISO-valutacode om bedragen in te rapporteren. Standaard ingesteld op de basisvaluta van de gebruiker. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Toont de begin- en eindwaarderingen, de waardeverandering en het beleggingsrendement. Als historische gegevens onvoldoende zijn, kunnen sommige velden null zijn. Geef voor CUSTOM beide datums op.

Resultaatvelden (indien van toepassing) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- |
| `range` | string Vereist | 1W, 1M, 3M, 6M en 1Y eindigen nu; MTD en YTD beginnen bij de maand of het jaar; ALL bestrijkt de hele geschiedenis; CUSTOM heeft start_date en end_date nodig. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Optioneel | Gebruikt wanneer scope = asset. |
| `currency` | string Optioneel | ISO-valutacode om bedragen in te rapporteren. Standaard ingesteld op de basisvaluta van de gebruiker. |
| `curve` | string Optioneel | Gebruik value (standaard) om de totale waarde van de geselecteerde posities te plotten. Gebruik earnings om de cumulatieve winst of verlies sinds de eerste dag weer te geven. value · earnings |
| `end_date` | string Optioneel | Laatste dag van een bereik van CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Optioneel | Geef ook elk kaartpunt terug. Standaard ingesteld op false. |
| `scope` | string Optioneel | De standaardwaarde is net_worth. Geef voor asset asset_id op voor een open of gesloten positie. Voor tag geeft u tag_group_id op. Om een enkele tag in die groep te selecteren, geeft u ook tag_id op. net_worth · total_assets · asset · tag |
| `start_date` | string Optioneel | Eerste dag van een bereik van CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optioneel | Gebruikt wanneer scope = tag. Haal de ID op met list_tags. |
| `tag_id` | string Optioneel | Bij scope = tag specificeert u de ID van één tag in de groep of laat u dit veld weg om de hele groep te selecteren. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_performance",
  "arguments": {
    "range": "1M",
    "include_points": true
  }
}
````

## `get_snapshot_detail`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Toont de posities, uitstaande schulden en wisselkoersen in de geselecteerde momentopname, de bronnen van de prijzen en of de gegevens compleet zijn.

Resultaatvelden (indien van toepassing) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Optioneel | ISO-valutacode om bedragen in te rapporteren. Standaard ingesteld op de basisvaluta van de gebruiker. |
| `date` | string Optioneel | Een dag; het dagelijkse record wordt gebruikt. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Optioneel | Een record van list_snapshot_records. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat gedateerde vermogenswaarden, activa- en passivawaarden en het aantal brondagen. max_points controleert de bemonstering.

Resultaatvelden (indien van toepassing) · `currency` · `day_count` · `points`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Optioneel | ISO-valutacode om bedragen in te rapporteren. Standaard ingesteld op de basisvaluta van de gebruiker. |
| `end_date` | string Optioneel | Laatste dag, inclusief. Standaard ingesteld op vandaag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Optioneel | Standaard ingesteld op 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Optioneel | Eerste dag, inclusief. Standaard ingesteld op de vroegste record. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat het totale aansprakelijkheidssaldo in de rapportagevaluta en individuele aansprakelijkheidsrecords.

Resultaatvelden (indien van toepassing) · `currency` · `total` · `liabilities`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Optioneel | ISO-valutacode om bedragen in te rapporteren. Standaard ingesteld op de basisvaluta van de gebruiker. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Geeft een overzicht van open beleggingsposities en geldrekeningen met hun ID's, oorspronkelijke valuta, hoeveelheden, waarderingen, kosten, portefeuillegewichten en tags. Gebruik currency om de valuta voor rapportagebedragen te selecteren.

Resultaatvelden (indien van toepassing) · `currency` · `as_of` · `positions`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- |
| `category` | string Optioneel | Alleen posities van deze categorie. `custom` omvat contant geld, deposito's en handmatig gewaardeerde activa. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Optioneel | ISO-valutacode om bedragen in te rapporteren. Standaard ingesteld op de basisvaluta van de gebruiker. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat gedateerde record-ID's en bronnen voor momentopnamedetails of verwijdering.

Resultaatvelden (indien van toepassing) · `currency` · `records`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `end_date` | string Optioneel | Laatste dag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optioneel | Standaard ingesteld op 100. maximum = 500 / minimum = 1 |
| `start_date` | string Optioneel | Eerste dag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het wijzigen van de rapportagevaluta van de portefeuille.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Vereist | ISO 4217 valutacode, zoals USD of CNY. |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: een wijziging in FIRE aannames. Gebruik de jaarlijkse uitgaven in de basisvaluta en tarieven als breuken.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `annual_contribution` | number | null Optioneel | Elk jaar toegevoegd, in de basisvaluta; null is automatisch (wat de afgelopen twaalf maanden van buitenaf is binnengekomen). minimum = 0 |
| `annual_spending` | number Optioneel | Jaarlijkse uitgaven in de basisvaluta. exclusiveMinimum = 0 |
| `birth_year` | integer | null Optioneel | Met plan_to_age plan je op die leeftijd; beide null alleen te plannen op basis van het opnamepercentage. |
| `expected_return` | number Optioneel | Jaarlijks rendement als breuk, alleen voor de projectie. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Optioneel | Tel de dividenden van de komende twaalf maanden als passief inkomen. |
| `include_interest` | boolean Optioneel | Tel de rente op het termijndeposito van de volgende twaalf maanden als passief inkomen. |
| `plan_to_age` | integer | null Optioneel | Streefleeftijd voor de financiële projectie. Het moet de huidige leeftijd overschrijden. |
| `withdrawal_rate` | number Optioneel | Opnamepercentage als decimaal getal. De 4%-regel komt overeen met 0.04. Kies 0.03, 0.035, 0.04 of een eigen waarde. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Gerelateerde handleidingen

- [Overzicht van MCP-tools](https://worthtrail.app/nl/mcp/tools/)
- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Versiegeschiedenis van de portefeuille en MCP](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
