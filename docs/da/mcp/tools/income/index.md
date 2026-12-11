[HTML](https://worthtrail.app/da/mcp/tools/income/)

# Udbytte og afstemning af kontoudtog

Udbytte og afstemning af kontoudtog. Tilladelser, parametre, resultater og eksempler på kald. Kontrolleret for v1.4.69. Læs [reglerne for tilladelser, svar, fejl og nye forsøg](https://worthtrail.app/da/mcp/tools/#protocol).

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

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder annonceret og estimeret udbytte over de næste 12 måneder for måned, betaling og beholdning.

Resultatfelter (hvis relevant) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Dette værktøj tager ingen inputparametre.

### Eksempel på kald · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder hold-niveau og tag-standard udbytte booking indstillinger.

Resultatfelter (hvis relevant) · `basis_tag_group` · `defaults` · `holdings`

Dette værktøj tager ingen inputparametre.

### Eksempel på kald · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Læsning · aktivér agentadgang, og lås appen op

Besvarelsen indeholder mængder og kontanter ved opgørelsens cutoff og forskelle i forhold til oplyste forventninger.

Resultatfelter (hvis relevant) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- |
| `date` | string Påkrævet | Opgørelsens lukkedag, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Valgfrit | Begræns kontanter til denne konto; uden et mærke, inkludere værdipapirer afviklet gennem det. |
| `expected_cash` | object Valgfrit | Konto-id til forventet slutsaldo. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Valgfrit | Aktiv-id til forventede afsluttende enheder. Udeladte positioner efterlades usammenlignet. additionalProperties = {"type": "number"} |
| `limit` | integer Valgfrit | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfrit | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfrit | Første dag med understøttende regnskabsposteringer, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Valgfrit | Tag fra list_tags. |
| `time_zone` | string Valgfrit | IANA tidszone, såsom America/New_York. Standarder til porteføljerapporteringstidszonen. |

### Eksempel på kald · tools/call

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

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder udbyderudbyttebegivenheder og beløb pr. enhed for beholdninger.

Resultatfelter (hvis relevant) · `holdings`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Valgfrit | Kun dette aktivs begivenheder. |

### Eksempel på kald · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder sideordnede udbytteposter efter ex-dato, inklusive beløb og reservationsstatus.

Resultatfelter (hvis relevant) · `records` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- |
| `asset_id` | string Valgfrit | Kun dette aktivs udbytte. |
| `end_date` | string Valgfrit | Ex-udbytte på eller før denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfrit | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfrit | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfrit | Ex-udbytte på eller efter denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Valgfrit |  pending · paid · ignored |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: sætningskorrektioner sammen. En stabil batch_id tillader et matchende forsøg igen. At genbruge det med forskellige argumenter mislykkes.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `batch_id` | string Påkrævet | Unikt, stabilt udsagn eller rettelses-ID. |
| `cash_entries` | array[object] Valgfrit | — |
| `cash_entries[].amount` | number Påkrævet | — |
| `cash_entries[].date` | string Påkrævet | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `cash_entries[].cash_account_id` | string Valgfrit | Kassekonto til ny regulering. |
| `cash_entries[].cash_entry_id` | string Valgfrit | Eksisterende manuel kontantjustering til redigering. |
| `cash_entries[].note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Valgfrit | Unikt, stabilt ID til en ny justering. |
| `date` | string Valgfrit | Opgørelsens skæringsdato for forhåndsvisningen af kontanter. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Valgfrit |  Argumenter for kontantudbytte fra update_dividend_record, uden bekræftelse eller accept_provider_revision. |
| `dividends` | array[object] Valgfrit | — |
| `dividends[].asset_id` | string Påkrævet | Åben eller lukket beholdning. |
| `dividends[].ex_dividend_date` | string Påkrævet | Ex-dividende dato som vist på opgørelsen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Påkrævet |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Påkrævet | Betalingsdato som vist på opgørelsen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Påkrævet | Unikt, stabilt udbytte-id. |
| `dividends[].withholding_amount` | number Påkrævet |  minimum = 0 |
| `dividends[].cash_account_id` | string Valgfrit | Kontantkvitteringskonto. Udelad kun for indkomst. |
| `dividends[].currency` | string Valgfrit | Udbyttets valuta. Som standard bruges positionens valuta. |
| `dividends[].eligible_quantity` | number Valgfrit |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Valgfrit | Eksisterende manuelle justeringer for brutto, tilbageholdelse og gebyrer i nævnte rækkefølge. Udelad nul ben. |
| `dividends[].fees` | number Valgfrit |  minimum = 0 |
| `dividends[].kind` | string Valgfrit |  regular · special |
| `dividends[].record_id` | string Valgfrit | Eksisterende udbyderregistrering, der skal udskiftes, hvis det er nødvendigt. |
| `expected_cash` | object Valgfrit | Kontantkonto-id til forventet slutsaldo. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Valgfrit | Ignorer uredigerede udbyderregistreringer, hvis eks-dag er efter afslutningen. Gælder for alle bedrifter, medmindre tag_id er angivet. |
| `tag_id` | string Valgfrit | Begræns berørte aktiver og konti til dette tag fra list_tags. |
| `time_zone` | string Valgfrit | Udsagn IANA tidszone, såsom America/New_York. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: et nøjagtigt udbytte med bruttobeløb, tilbageholdelse og gebyrer, der eventuelt erstatter en matchet udbyderrekord.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | Åben eller lukket beholdning. |
| `ex_dividend_date` | string Påkrævet | Ex-dividende dato som vist på opgørelsen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Påkrævet |  exclusiveMinimum = 0 |
| `payment_date` | string Påkrævet | Betalingsdato som vist på opgørelsen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Påkrævet | Unikt, stabilt udbytte-id. |
| `withholding_amount` | number Påkrævet |  minimum = 0 |
| `cash_account_id` | string Valgfrit | Kontantkvitteringskonto. Udelad kun for indkomst. |
| `currency` | string Valgfrit | Udbyttets valuta. Som standard bruges positionens valuta. |
| `eligible_quantity` | number Valgfrit |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Valgfrit | Eksisterende manuelle justeringer for brutto, tilbageholdelse og gebyrer i nævnte rækkefølge. Udelad nul ben. |
| `fees` | number Valgfrit |  minimum = 0 |
| `kind` | string Valgfrit |  regular · special |
| `record_id` | string Valgfrit | Eksisterende udbyderregistrering, der skal udskiftes, hvis det er nødvendigt. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: valg af taggruppen, der bestemmer udbyttestandarder.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tag_group_id` | string | null Påkrævet | Fra list_tags; null for ingen. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: ignorering eller gendannelse af en udbyttepost.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `ignored` | boolean Påkrævet | — |
| `record_id` | string Påkrævet | Fra list_dividends. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: ændring af standardudbytteindstillinger for et tag eller umærkede beholdninger.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- |
| `default_id` | string Påkrævet | Brug et tag-id fra gruppen, der bestemmer udbytteindstillinger, eller det bogstavelige untagged. Se get_dividend_settings. |
| `cash_accounts` | object Valgfrit | Valutakode → kontantkonto-id i den pågældende valuta, eller null for at slette det. Udeladte valutaer beholder deres. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Valgfrit |  cash · reinvested |
| `update_existing_records` | boolean Valgfrit | Genberegn også eksisterende poster til den tidligere sats. Standard er false. |
| `withholding_rate` | number | null Valgfrit | Kildeskattesats som en decimal. Brug null til ingen kildeskat. maximum = 1 / minimum = 0 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: redigering af et udbyttes datoer, reservation eller beløb. Opgørelser accepterer også nøjagtige brutto, tilbageholdelse og gebyrer.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `record_id` | string Påkrævet | Fra list_dividends. |
| `accept_provider_revision` | boolean Valgfrit | Tag i stedet datakildens nyere værdier; ikke passere andet. |
| `amount_per_unit` | number Valgfrit | Udbytte pr. enhed før skat, i postens valuta. minimum = 0 |
| `cash_account_id` | string | null Valgfrit | Med kontanter: den kontantkonto, den er indbetalt til, i postens valuta; null registrerer det kun som indkomst. En kvittering, der afviger fra investeringspositionens indstilling, gælder alene for denne post. |
| `eligible_quantity` | number Valgfrit | Enheder, der kvalificerede sig på ex-udbyttedagen. minimum = 0 |
| `fees` | number Valgfrit | Præcise gebyrer på en opgørelse udbytte. minimum = 0 |
| `gross_amount` | number Valgfrit | Samlet bruttoudbytte før fradrag, nøjagtigt som vist på kurtageopgørelsen. exclusiveMinimum = 0 |
| `payment_date` | string Valgfrit | Betalingsdagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Valgfrit |  cash · reinvested |
| `reinvested_quantity` | number | null Valgfrit | For reinvested skal du angive, hvor mange enheder der blev købt med udbyttet. Brug null til at beregne mængden fra slutkursen på betalingsdatoen. exclusiveMinimum = 0 |
| `withholding_amount` | number Valgfrit | Det nøjagtige beløb for tilbageholdt skat af udbyttet, som vist på kurtageopgørelsen. minimum = 0 |
| `withholding_rate` | number Valgfrit | Kildeskattesats som decimal, f.eks. 0.1 for 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: ændring af udbyttebehandling eller tilbageholdelse for en investeringsposition.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | En beholdning med udbytte, fra get_dividend_settings. |
| `cash_account_id` | string | null Valgfrit | Med kontanter: kontoen i investeringspositionens valuta; null registrerer kun udbytte som indkomst. |
| `receipt_method` | string Valgfrit |  cash · reinvested |
| `update_existing_records` | boolean Valgfrit | Genberegn også eksisterende poster til den tidligere sats. Standard er false (kun fremtidige udbytter). |
| `withholding_rate` | number | null Valgfrit | Kildeskattesats som en decimal. Brug null til ingen kildeskat. maximum = 1 / minimum = 0 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Relaterede vejledninger

- [Oversigt over MCP-værktøjer](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik for porteføljen og MCP](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
