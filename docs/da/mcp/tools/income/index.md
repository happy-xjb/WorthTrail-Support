[HTML](https://worthtrail.app/da/mcp/tools/income/)

# Udbytter og afstemning af opgørelser

Udbytter og afstemning af opgørelser: tilladelser, parametre, resultater og eksempelkald. Verificeret mod v1.4.69. Læs de [fælles regler for tilladelser, svar, fejl og genforsøg](https://worthtrail.app/da/mcp/tools/#protocol).

## Værktøjer på denne side

- [`get_dividend_forecast`](https://worthtrail.app/da/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/da/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/da/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/da/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/da/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/da/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/da/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/da/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/da/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/da/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/da/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/da/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer annoncerede og estimerede udbytter for de næste tolv måneder pr. måned, udbetaling og beholdning.

Resultatfelter (hvis relevant) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Ingen inputparametre.

### Eksempelkald · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer udbytteindstillinger på beholdningsniveau og som standard for tags.

Resultatfelter (hvis relevant) · `basis_tag_group` · `defaults` · `holdings`

Ingen inputparametre.

### Eksempelkald · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer antal og kontantsaldo på opgørelsens skæringsdato samt afvigelser i forhold til dine forventede værdier.

Resultatfelter (hvis relevant) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `date` | string Påkrævet | Opgørelsens lukkedag, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Valgfri | Begræns kontanter til denne konto; uden et mærke, inkludere værdipapirer afviklet gennem det. |
| `expected_cash` | object Valgfri | Konto-id til forventet slutsaldo. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Valgfri | Aktiv-id til forventede afsluttende enheder. Udeladte positioner efterlades usammenlignet. additionalProperties = {"type": "number"} |
| `limit` | integer Valgfri | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfri | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfri | Første dag med understøttende regnskabsposteringer, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Valgfri | Tag fra list_tags. |
| `time_zone` | string Valgfri | IANA tidszone, såsom America/New_York. Standarder til porteføljerapporteringstidszonen. |

### Eksempelkald · tools/call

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

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer udbyttebegivenheder fra datakilder samt beløb pr. andel.

Resultatfelter (hvis relevant) · `holdings`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Valgfri | Kun dette aktivs begivenheder. |

### Eksempelkald · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer sideopdelte udbytteposter efter ex-dato med beløb og bogføringsstatus.

Resultatfelter (hvis relevant) · `records` · `next_offset`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Valgfri | Kun dette aktivs udbytte. |
| `end_date` | string Valgfri | Ex-udbytte på eller før denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfri | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfri | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfri | Ex-udbytte på eller efter denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Valgfri |  pending · paid · ignored |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en samlet forhåndsvisning af opgørelseskorrektioner. Et fast batch_id tillader identisk genforsøg; genbrug med andre parametre afvises.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `batch_id` | string Påkrævet | Unikt, stabilt udsagn eller rettelses-ID. |
| `cash_entries` | array[object] Valgfri | — |
| `cash_entries[].amount` | number Påkrævet | — |
| `cash_entries[].date` | string Påkrævet | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `cash_entries[].cash_account_id` | string Valgfri | Kassekonto til ny regulering. |
| `cash_entries[].cash_entry_id` | string Valgfri | Eksisterende manuel kontantjustering til redigering. |
| `cash_entries[].note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Valgfri | Unikt, stabilt ID til en ny justering. |
| `date` | string Valgfri | Opgørelsens skæringsdato for forhåndsvisningen af kontanter. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Valgfri |  Argumenter for kontantudbytte fra update_dividend_record, uden bekræftelse eller accept_provider_revision. |
| `dividends` | array[object] Valgfri | — |
| `dividends[].asset_id` | string Påkrævet | Åben eller lukket beholdning. |
| `dividends[].ex_dividend_date` | string Påkrævet | Ex-dividende dato som vist på opgørelsen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Påkrævet |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Påkrævet | Betalingsdato som vist på opgørelsen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Påkrævet | Unikt, stabilt udbytte-id. |
| `dividends[].withholding_amount` | number Påkrævet |  minimum = 0 |
| `dividends[].cash_account_id` | string Valgfri | Kontantkvitteringskonto. Udelad kun for indkomst. |
| `dividends[].currency` | string Valgfri | Udbyttevaluta. Standard er beholdningens valuta. |
| `dividends[].eligible_quantity` | number Valgfri |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Valgfri | Eksisterende manuelle justeringer for bruttobeløb, kildeskat og gebyrer i nævnte rækkefølge. Udelad poster på nul. |
| `dividends[].fees` | number Valgfri |  minimum = 0 |
| `dividends[].kind` | string Valgfri |  regular · special |
| `dividends[].record_id` | string Valgfri | Eksisterende udbyderregistrering, der skal udskiftes, hvis det er nødvendigt. |
| `expected_cash` | object Valgfri | Kontantkonto-id til forventet slutsaldo. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Valgfri | Ignorer uredigerede udbyderregistreringer, hvis eks-dag er efter afslutningen. Gælder for alle bedrifter, medmindre tag_id er angivet. |
| `tag_id` | string Valgfri | Begræns berørte aktiver og konti til dette tag fra list_tags. |
| `time_zone` | string Valgfri | Udsagn IANA tidszone, såsom America/New_York. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af et præcist opgørelsesudbytte med bruttobeløb, kildeskat og gebyrer, der valgfrit erstatter en datakildepost.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Åben eller lukket beholdning. |
| `ex_dividend_date` | string Påkrævet | Ex-dividende dato som vist på opgørelsen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Påkrævet |  exclusiveMinimum = 0 |
| `payment_date` | string Påkrævet | Betalingsdato som vist på opgørelsen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Påkrævet | Unikt, stabilt udbytte-id. |
| `withholding_amount` | number Påkrævet |  minimum = 0 |
| `cash_account_id` | string Valgfri | Kontantkvitteringskonto. Udelad kun for indkomst. |
| `currency` | string Valgfri | Udbyttevaluta. Standard er beholdningens valuta. |
| `eligible_quantity` | number Valgfri |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Valgfri | Eksisterende manuelle justeringer for bruttobeløb, kildeskat og gebyrer i nævnte rækkefølge. Udelad poster på nul. |
| `fees` | number Valgfri |  minimum = 0 |
| `kind` | string Valgfri |  regular · special |
| `record_id` | string Valgfri | Eksisterende udbyderregistrering, der skal udskiftes, hvis det er nødvendigt. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af valg af den taggruppe, der styrer standardindstillinger for udbytte.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `tag_group_id` | string | null Påkrævet | Fra list_tags; null for ingen. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af at ignorere eller gendanne en udbyttepost.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `ignored` | boolean Påkrævet | — |
| `record_id` | string Påkrævet | Fra list_dividends. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af ændring af standardindstillinger for udbytte for et tag eller utaggede beholdninger.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `default_id` | string Påkrævet | Brug et tag-id fra gruppen, der bestemmer udbytteindstillinger, eller det bogstavelige untagged. Se get_dividend_settings. |
| `cash_accounts` | object Valgfri | Valutakode → kontantkonto-id i den pågældende valuta, eller null for at slette det. Udeladte valutaer beholder deres. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Valgfri |  cash · reinvested |
| `update_existing_records` | boolean Valgfri | Genberegn også eksisterende poster til den tidligere sats. Standard er false. |
| `withholding_rate` | number | null Valgfri | Kildeskattesats som en decimal. Brug null til ingen kildeskat. maximum = 1 / minimum = 0 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af redigering af datoer, bogføring eller beløb på et udbytte. Opgørelsesposter accepterer også præcis brutto, skat og gebyr.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `record_id` | string Påkrævet | Fra list_dividends. |
| `accept_provider_revision` | boolean Valgfri | Tag i stedet datakildens nyere værdier; ikke passere andet. |
| `amount_per_unit` | number Valgfri | Udbytte pr. enhed før skat, i postens valuta. minimum = 0 |
| `cash_account_id` | string | null Valgfri | Med kontanter: den kontantkonto, den er indbetalt til, i postens valuta; null registrerer det kun som indkomst. En kvittering, der afviger fra investeringspositionens indstilling, gælder alene for denne post. |
| `eligible_quantity` | number Valgfri | Enheder, der kvalificerede sig på ex-udbyttedagen. minimum = 0 |
| `fees` | number Valgfri | Præcise gebyrer på en opgørelse udbytte. minimum = 0 |
| `gross_amount` | number Valgfri | Samlet bruttoudbytte før fradrag, nøjagtigt som vist på kurtageopgørelsen. exclusiveMinimum = 0 |
| `payment_date` | string Valgfri | Betalingsdagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Valgfri |  cash · reinvested |
| `reinvested_quantity` | number | null Valgfri | For reinvested skal du angive, hvor mange enheder der blev købt med udbyttet. Brug null til at beregne mængden fra slutkursen på betalingsdatoen. exclusiveMinimum = 0 |
| `withholding_amount` | number Valgfri | Det nøjagtige beløb for tilbageholdt skat af udbyttet, som vist på kurtageopgørelsen. minimum = 0 |
| `withholding_rate` | number Valgfri | Kildeskattesats som decimal, f.eks. 0.1 for 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af ændring af udbyttebehandling eller kildeskat for en beholdning.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | En beholdning med udbytte, fra get_dividend_settings. |
| `cash_account_id` | string | null Valgfri | Med kontanter: kontoen i investeringspositionens valuta; null registrerer kun udbytte som indkomst. |
| `receipt_method` | string Valgfri |  cash · reinvested |
| `update_existing_records` | boolean Valgfri | Genberegn også eksisterende poster til den tidligere sats. Standard er false (kun fremtidige udbytter). |
| `withholding_rate` | number | null Valgfri | Kildeskattesats som en decimal. Brug null til ingen kildeskat. maximum = 1 / minimum = 0 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Relaterede guides

- [WorthTrail MCP-værktøjsreference](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
