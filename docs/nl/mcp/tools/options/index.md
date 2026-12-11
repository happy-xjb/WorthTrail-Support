[HTML](https://worthtrail.app/nl/mcp/tools/options/)

# Optiecontracten en afwikkeling

Optiecontracten en afwikkeling. Machtigingen, invoerparameters, resultaten en voorbeeldaanroepen. Gecontroleerd voor v1.4.69. Lees de [regels voor machtigingen, antwoorden, fouten en herhaalde verzoeken](https://worthtrail.app/nl/mcp/tools/#protocol).

## Tools op deze pagina

- [`add_option_position`](https://worthtrail.app/nl/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/nl/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/nl/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/nl/mcp/tools/options/#search_option_chain)

## `add_option_position`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een preview voordat hij de volgende wijziging vastlegt: een long- of shortpositie uit een zoekresultaat of aangeleverde contractvoorwaarden. Het antwoord bevat asset_id.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `premium` | number Vereist | Uitvoeringspremie per aandeel in de contractvaluta. minimum = 0 |
| `quantity` | integer Vereist | Niet-nul geheel aantal contracten. Positief = long (kopen om te openen), negatief = short (verkopen om te openen). |
| `cash_account_id` | string Optioneel | Optionele contant geldrekening in dezelfde valuta. Langetermijnbetalingen (aantal x premie x vermenigvuldiger + vergoeding); korte ontvangsten (|aantal| × premie × vermenigvuldiger − vergoeding). |
| `currency` | string Optioneel | Contractvaluta ISO-code bij handmatige invoer. Standaard ingesteld op USD. |
| `current_price` | number Optioneel | Optionele huidige optiepremie per aandeel voor contracten die handmatig of met terugwerkende kracht worden ingevoerd. Standaard gebruikt de tool de waarde premium. minimum = 0 |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `expiration` | string Optioneel | Vervaldatum YYYY-MM-DD (vereist als result_id is weggelaten). Datums uit het verleden zijn toegestaan voor historische aanvulling. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Optioneel | Optionele openingscommissie/kosten in de contractvaluta. minimum = 0 |
| `multiplier` | number Optioneel | Contractvermenigvuldiger (aandelen per contract) bij handmatige invoer. Standaard ingesteld op 100. exclusiveMinimum = 0 |
| `name` | string Optioneel | Optionele weergavenaamoverschrijving. maxLength = 100 |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `result_id` | string Optioneel | Vanaf search_option_chain voor live marktgevolgde contracten. Laat dit weg bij het handmatig invoeren van contractvelden. |
| `side` | string Optioneel | Gebruik call voor een call-optie of put voor een put-optie. Vereist als u result_id weglaat. call · put |
| `strike` | number Optioneel | Uitoefenprijs per aandeel (vereist als result_id wordt weggelaten). exclusiveMinimum = 0 |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Optioneel | Onderliggend symbool (vereist als result_id wordt weggelaten), bijv. AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een preview voordat hij de volgende wijziging vastlegt: opdracht of uitoefening, onderliggende levering en optionele contante afrekening. Zorg ervoor dat de onderliggende richting en de contractrichting overeenkomen.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | De open optiepositie, vanaf list_positions. |
| `adjust_stock_cost_by_premium` | boolean Optioneel | Wanneer u aandelen koopt, rolt u de nettopremie van de optie door naar de kostenbasis van het aandeel (IBKR-conventie) en stelt u de gerealiseerde winst- en verliesrekening van de optie in op 0. Standaard ingesteld op true. |
| `cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta die voor verworven aandelen betaalt of verkoopopbrengsten ontvangt. |
| `create_manual_underlying` | boolean Optioneel | Stel in op true om een handmatig gewaardeerde aandelenpositie te creëren (geen marktgegevensbron) bij het kopen van aandelen zonder underlying_asset_id of underlying_result_id. Standaard ingesteld op false. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `kind` | string Optioneel | De standaardwaarde is assignment voor korte optieposities en exercise voor lange optieposities. assignment · exercise |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `stock_fee` | number Optioneel | Optionele commissie op het leveringstraject van de voorraad. minimum = 0 |
| `underlying_asset_id` | string Optioneel | Bestaande open holding van de onderliggende aandelen om aandelen aan toe te voegen of aandelen van te verkopen. Vereist bij verkoop van aandelen; geef bij het kopen van aandelen een van underlying_asset_id, underlying_result_id of create_manual_underlying door: true. |
| `underlying_result_id` | string Optioneel | Vanaf search_assets, gebruikt bij het kopen van aandelen, wordt een nieuwe, door de markt gevolgde aandelenpositie gecreëerd (exacte uitwisseling en gegevensbron). |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een preview voordat hij de volgende wijziging vastlegt: het waardeloos sluiten van een verlopen optie, eventueel met een vergoeding.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | De open optiepositie, vanaf list_positions. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `fee` | number Optioneel | Optionele verval-/afwikkelingskosten in de contractvaluta. minimum = 0 |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat het verlopen van opties en overeenkomende contracten voor een onderliggende waarde, met zoekresultaat-ID's.

Resultaatvelden (indien van toepassing) · `underlying` · `expirations` · `contracts`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `underlying` | string Vereist | Onderliggend tickersymbool, zoals AMD, KO, META of AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Optioneel | Optionele vervaldatum (YYYY-MM-DD). Laat de beschikbare vervaldatums en de dichtstbijzijnde keten achterwege. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Optioneel | Optioneel filter voor maximale uitoefenprijs. minimum = 0 |
| `min_strike` | number Optioneel | Optioneel minimum uitoefenprijsfilter. minimum = 0 |
| `side` | string Optioneel | Gebruik call of put om optiecontracten te filteren. call · put |
| `source` | string Optioneel | Optie gegevensbron. Standaard ingesteld op yahooFinance. yahooFinance · webull |

### Voorbeeldaanroep · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## Gerelateerde handleidingen

- [Overzicht van MCP-tools](https://worthtrail.app/nl/mcp/tools/)
- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Versiegeschiedenis van de portefeuille en MCP](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
