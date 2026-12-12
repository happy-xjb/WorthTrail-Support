[HTML](https://worthtrail.app/nl/mcp/tools/income/)

# Dividenden en afschriftafstemming

Dividenden en afschriftafstemming – rechten, parameters, resultaten en voorbeeldaanroepen. Gecontroleerd voor v1.4.69. Lees de [gedeelde regels voor rechten, antwoorden, fouten en opnieuw proberen](https://worthtrail.app/nl/mcp/tools/#protocol).

## Tools op deze pagina

- [`get_dividend_forecast`](https://worthtrail.app/nl/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/nl/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/nl/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/nl/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/nl/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/nl/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/nl/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/nl/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/nl/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/nl/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/nl/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/nl/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft aangekondigde en geschatte dividenden voor de komende twaalf maanden per maand, uitkering en positie terug.

Resultaatvelden (indien van toepassing) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Geen invoerparameters.

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft dividendinstellingen op positieniveau en tag-standaardniveau terug.

Resultaatvelden (indien van toepassing) · `basis_tag_group` · `defaults` · `holdings`

Geen invoerparameters.

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft aantallen en kassaldo op de afschriftdatum en verschillen ten opzichte van je verwachte eindwaarden terug.

Resultaatvelden (indien van toepassing) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `date` | string Verplicht | Afrekening sluitingsdag, inclusief. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Optioneel | Beperk contant geld op deze rekening; zonder tag, inclusief effecten die via deze tag zijn afgewikkeld. |
| `expected_cash` | object Optioneel | Account-ID van het verwachte eindsaldo. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Optioneel | Item-ID voor verwachte eindeenheden. Weggelaten posities blijven onvergelijkbaar. additionalProperties = {"type": "number"} |
| `limit` | integer Optioneel | Standaard ingesteld op 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Optioneel | Rijen om over te slaan, voor de volgende pagina. Standaard ingesteld op 0. minimum = 0 |
| `start_date` | string Optioneel | Eerste dag van ondersteunende grootboekposten, inclusief. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Optioneel | Taggen van list_tags. |
| `time_zone` | string Optioneel | IANA tijdzone, zoals America/New_York. Standaard ingesteld op de tijdzone voor portfoliorapportage. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_reconciliation",
  "arguments": {
    "date": "2026-06-30",
    "time_zone": "America/New_York",
    "expected_cash": {
      "00000000-0000-4000-8000-000000000002": 500
    }
  }
}
````

## `list_dividend_events`

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft dividendgebeurtenissen van dataproviders en bedragen per eenheid terug.

Resultaatvelden (indien van toepassing) · `holdings`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Optioneel | Alleen de gebeurtenissen van dit item. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft gepagineerde dividendrecords op ex-datum terug, inclusief bedragen en boekingsstatus.

Resultaatvelden (indien van toepassing) · `records` · `next_offset`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Optioneel | Alleen de dividenden van dit actief. |
| `end_date` | string Optioneel | Ex-dividend op of vóór deze dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optioneel | Standaard ingesteld op 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optioneel | Rijen om over te slaan, voor de volgende pagina. Standaard ingesteld op 0. minimum = 0 |
| `start_date` | string Optioneel | Ex-dividend op of na deze dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Optioneel |  pending · paid · ignored |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_dividends",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 20
  }
}
````

## `record_reconciliation`

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont één gezamenlijke voorvertoning voor afschriftcorrecties. Een vaste batch_id staat identieke herhalingen toe; hergebruik met afwijkende parameters mislukt.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `batch_id` | string Verplicht | Uniek, stabiel afschrift- of correctie-ID. |
| `cash_entries` | array[object] Optioneel | — |
| `cash_entries[].amount` | number Verplicht | — |
| `cash_entries[].date` | string Verplicht | Tijdstip: ISO 8601 (lokale tijd zonder tijdzoneverschil) of YYYY-MM-DD voor 12:00 uur die dag. Standaard nu. Mag niet in de toekomst liggen. |
| `cash_entries[].cash_account_id` | string Optioneel | Geldrekening voor een nieuwe aanpassing. |
| `cash_entries[].cash_entry_id` | string Optioneel | Bestaande handmatige contante aanpassing om te bewerken. |
| `cash_entries[].note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Optioneel | Unieke, stabiele ID voor een nieuwe aanpassing. |
| `date` | string Optioneel | Afsluitdatum voor het overzicht van de contanten. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Optioneel |  Cash-dividendargumenten vanaf update_dividend_record, zonder bevestiging of accept_provider_revision. |
| `dividends` | array[object] Optioneel | — |
| `dividends[].asset_id` | string Verplicht | Open of gesloten holding. |
| `dividends[].ex_dividend_date` | string Verplicht | Ex-dividenddatum zoals weergegeven op het overzicht. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Verplicht |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Verplicht | Betaaldatum zoals vermeld op het afschrift. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Verplicht | Unieke, stabiele dividend-ID. |
| `dividends[].withholding_amount` | number Verplicht |  minimum = 0 |
| `dividends[].cash_account_id` | string Optioneel | Geldontvangstrekening. Alleen weglaten voor inkomen. |
| `dividends[].currency` | string Optioneel | Valuta van het dividend. Standaard de valuta van de positie. |
| `dividends[].eligible_quantity` | number Optioneel |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Optioneel | Bestaande handmatige correcties voor brutobedrag, bronbelasting en kosten, in die volgorde. Laat posten met waarde nul weg. |
| `dividends[].fees` | number Optioneel |  minimum = 0 |
| `dividends[].kind` | string Optioneel |  regular · special |
| `dividends[].record_id` | string Optioneel | Bestaand providerrecord om indien nodig te vervangen. |
| `expected_cash` | object Optioneel | Geldrekening-ID van het verwachte eindsaldo. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Optioneel | Negeer onbewerkte providerrecords waarvan de ex-dag na de sluiting ligt. Geldt voor alle bedrijven, tenzij tag_id wordt opgegeven. |
| `tag_id` | string Optioneel | Beperk de getroffen activa en accounts tot deze tag vanaf list_tags. |
| `time_zone` | string Optioneel | Verklaring IANA tijdzone, zoals America/New_York. |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "record_reconciliation",
  "arguments": {
    "batch_id": "example-june-cash",
    "cash_entries": [
      {
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 5,
        "date": "2026-06-02",
        "reference": "example-cash-01"
      }
    ]
  }
}
````

## `record_statement_dividend`

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning van een exact afschriftdividend met brutobedrag, bronbelasting en kosten, optioneel ter vervanging van een providerrecord.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Verplicht | Open of gesloten holding. |
| `ex_dividend_date` | string Verplicht | Ex-dividenddatum zoals weergegeven op het overzicht. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Verplicht |  exclusiveMinimum = 0 |
| `payment_date` | string Verplicht | Betaaldatum zoals vermeld op het afschrift. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Verplicht | Unieke, stabiele dividend-ID. |
| `withholding_amount` | number Verplicht |  minimum = 0 |
| `cash_account_id` | string Optioneel | Geldontvangstrekening. Alleen weglaten voor inkomen. |
| `currency` | string Optioneel | Valuta van het dividend. Standaard de valuta van de positie. |
| `eligible_quantity` | number Optioneel |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Optioneel | Bestaande handmatige correcties voor brutobedrag, bronbelasting en kosten, in die volgorde. Laat posten met waarde nul weg. |
| `fees` | number Optioneel |  minimum = 0 |
| `kind` | string Optioneel |  regular · special |
| `record_id` | string Optioneel | Bestaand providerrecord om indien nodig te vervangen. |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "record_statement_dividend",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "reference": "example-dividend-01",
    "ex_dividend_date": "2026-05-15",
    "payment_date": "2026-06-02",
    "gross_amount": 20,
    "withholding_amount": 3,
    "cash_account_id": "00000000-0000-4000-8000-000000000002"
  }
}
````

## `set_dividend_basis_tag_group`

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het kiezen van de taggroep die standaard dividendinstellingen bepaalt.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `tag_group_id` | string | null Verplicht | Vanaf list_tags; null voor geen. |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het negeren of herstellen van een dividendrecord.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `ignored` | boolean Verplicht | — |
| `record_id` | string Verplicht | Vanaf list_dividends. |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "set_dividend_ignored",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "ignored": true
  }
}
````

## `update_dividend_default`

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het wijzigen van standaard dividendinstellingen voor een tag of ongetagde posities.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `default_id` | string Verplicht | Gebruik een tag-ID uit de groep die de dividendinstellingen bepaalt, of de letterlijke untagged. Zie get_dividend_settings. |
| `cash_accounts` | object Optioneel | Valutacode → geldrekening-ID in die valuta, of null om deze te wissen. Valuta's die zijn weggelaten, behouden die van hen. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Optioneel |  cash · reinvested |
| `update_existing_records` | boolean Optioneel | Herbereken ook bestaande records tegen het vorige tarief. Standaard ingesteld op false. |
| `withholding_rate` | number | null Optioneel | Bronbelastingtarief als decimaal. Gebruik null voor geen bronbelasting. maximum = 1 / minimum = 0 |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "update_dividend_default",
  "arguments": {
    "default_id": "untagged",
    "withholding_rate": 0.15
  }
}
````

## `update_dividend_record`

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het bewerken van datums, boeking of bedragen van een dividend. Afschriftrecords accepteren ook exacte bruto-, belasting- en kostenbedragen.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `record_id` | string Verplicht | Vanaf list_dividends. |
| `accept_provider_revision` | boolean Optioneel | Neem in plaats daarvan de nieuwere waarden van de gegevensbron; niets anders voorbij. |
| `amount_per_unit` | number Optioneel | Dividend per eenheid vóór belastingen, in de valuta van het record. minimum = 0 |
| `cash_account_id` | string | null Optioneel | Met contant geld: de geldrekening waarop het wordt gestort, in de valuta van het record; null registreert het alleen als inkomen. Een ontvangstbewijs dat afwijkt van de instelling van de investeringspositie geldt alleen voor dit record. |
| `eligible_quantity` | number Optioneel | Participaties die in aanmerking kwamen op de ex-dividenddag. minimum = 0 |
| `fees` | number Optioneel | Exacte kosten op een overzichtsdividend. minimum = 0 |
| `gross_amount` | number Optioneel | Totaal brutodividend vóór aftrek, precies zoals weergegeven op de makelaarsverklaring. exclusiveMinimum = 0 |
| `payment_date` | string Optioneel | De betaaldag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Optioneel |  cash · reinvested |
| `reinvested_quantity` | number | null Optioneel | Geef voor reinvested op hoeveel eenheden er met het dividend zijn gekocht. Gebruik null om het aantal te berekenen op basis van de slotkoers op de betaaldatum. exclusiveMinimum = 0 |
| `withholding_amount` | number Optioneel | Het exacte bedrag aan ingehouden belasting op het dividend, zoals weergegeven op de makelaarsverklaring. minimum = 0 |
| `withholding_rate` | number Optioneel | Bronbelastingtarief als decimaal, b.v. 0.1 voor 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "update_dividend_record",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "payment_date": "2026-06-03"
  }
}
````

## `update_dividend_setting`

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het wijzigen van de dividendverwerking of bronbelasting van een positie.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Verplicht | Een holding met dividenden, vanaf get_dividend_settings. |
| `cash_account_id` | string | null Optioneel | Met contant geld: de rekening in de valuta van de beleggingspositie; null registreert dividenden alleen als inkomen. |
| `receipt_method` | string Optioneel |  cash · reinvested |
| `update_existing_records` | boolean Optioneel | Herbereken ook bestaande records tegen het vorige tarief. Standaard ingesteld op false (alleen toekomstige dividenden). |
| `withholding_rate` | number | null Optioneel | Bronbelastingtarief als decimaal. Gebruik null voor geen bronbelasting. maximum = 1 / minimum = 0 |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Gerelateerde gidsen

- [WorthTrail MCP-toolreferentie](https://worthtrail.app/nl/mcp/tools/)
- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Versiegeschiedenis](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
