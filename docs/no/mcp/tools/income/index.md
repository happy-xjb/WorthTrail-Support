[HTML](https://worthtrail.app/no/mcp/tools/income/)

# Utbytter og avstemming av utskrifter

Utbytter og avstemming av utskrifter: tillatelser, parametere, resultater og eksempelkall. Verifisert mot v1.4.69. Les de [felles reglene for tillatelser, svar, feil og nye forsøk](https://worthtrail.app/no/mcp/tools/#protocol).

## Verktøy på denne siden

- [`get_dividend_forecast`](https://worthtrail.app/no/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/no/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/no/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/no/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/no/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/no/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/no/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/no/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/no/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/no/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/no/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/no/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer annonserte og estimerte utbytter de neste tolv månedene per måned, utbetaling og beholdning.

Resultatfelt (der det er aktuelt) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Ingen inndataparametere.

### Eksempelkall · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer utbytteinnstillinger på beholdningsnivå og som standard for tagger.

Resultatfelt (der det er aktuelt) · `basis_tag_group` · `defaults` · `holdings`

Ingen inndataparametere.

### Eksempelkall · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer antall og kontantsaldo ved utskriftens skjæringsdato samt avvik mot oppgitte forventninger.

Resultatfelt (der det er aktuelt) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `date` | string Påkrevd | Uttalelsens lukkedag, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Valgfritt | Begrens kontanter til denne kontoen; uten en kode, inkluderer verdipapirer som gjøres opp gjennom den. |
| `expected_cash` | object Valgfritt | Konto-ID til forventet sluttsaldo. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Valgfritt | Eiendel-ID til forventede sluttenheter. Utelatte posisjoner blir ikke sammenlignet. additionalProperties = {"type": "number"} |
| `limit` | integer Valgfritt | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfritt | Første dag med støtte for hovedbokføringer, inkludert. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Valgfritt | Tag fra list_tags. |
| `time_zone` | string Valgfritt | IANA tidssone, for eksempel America/New_York. Standard til porteføljerapporteringstidssonen. |

### Eksempelkall · tools/call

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

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer utbyttehendelser fra dataleverandører og beløp per andel.

Resultatfelt (der det er aktuelt) · `holdings`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Valgfritt | Bare denne ressursens hendelser. |

### Eksempelkall · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer sideinndelte utbytteposter etter ex-dato, inkludert beløp og bokføringsstatus.

Resultatfelt (der det er aktuelt) · `records` · `next_offset`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Valgfritt | Bare denne eiendelens utbytte. |
| `end_date` | string Valgfritt | Eks-utbytte på eller før denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfritt | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfritt | Eks-utbytte på eller etter denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Valgfritt |  pending · paid · ignored |

### Eksempelkall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en samlet forhåndsvisning av korrigeringer fra en utskrift. En fast batch_id tillater identisk nytt forsøk; gjenbruk med andre parametere feiler.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `batch_id` | string Påkrevd | Unik, stabil uttalelse eller korrigerings-ID. |
| `cash_entries` | array[object] Valgfritt | — |
| `cash_entries[].amount` | number Påkrevd | — |
| `cash_entries[].date` | string Påkrevd | Tidspunkt: ISO 8601 (lokal tid uten tidssoneforskyvning) eller YYYY-MM-DD for kl. 12:00 den dagen. Standard er nå. Kan ikke være i fremtiden. |
| `cash_entries[].cash_account_id` | string Valgfritt | Kontantkonto for ny justering. |
| `cash_entries[].cash_entry_id` | string Valgfritt | Eksisterende manuell kontantjustering for å redigere. |
| `cash_entries[].note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Valgfritt | Unik, stabil ID for en ny justering. |
| `date` | string Valgfritt | Utdragsskjæringsdagen for forhåndsvisningen av kontanter. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Valgfritt |  Argumenter for kontantutbytte fra update_dividend_record, uten bekreftelse eller accept_provider_revision. |
| `dividends` | array[object] Valgfritt | — |
| `dividends[].asset_id` | string Påkrevd | Åpen eller lukket beholdning. |
| `dividends[].ex_dividend_date` | string Påkrevd | Eks-utbyttedato som vist på oppgaven. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Påkrevd |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Påkrevd | Betalingsdato som vist på kontoutskriften. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Påkrevd | Unik, stabil utbytte-ID. |
| `dividends[].withholding_amount` | number Påkrevd |  minimum = 0 |
| `dividends[].cash_account_id` | string Valgfritt | Kontantkvitteringskonto. Utelat kun for inntekt. |
| `dividends[].currency` | string Valgfritt | Utbyttevaluta. Standard er beholdningens valuta. |
| `dividends[].eligible_quantity` | number Valgfritt |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Valgfritt | Eksisterende manuelle justeringer for bruttobeløp, kildeskatt og gebyrer i denne rekkefølgen. Utelat poster som er null. |
| `dividends[].fees` | number Valgfritt |  minimum = 0 |
| `dividends[].kind` | string Valgfritt |  regular · special |
| `dividends[].record_id` | string Valgfritt | Eksisterende leverandøroppføring for å erstatte om nødvendig. |
| `expected_cash` | object Valgfritt | Kontantkonto-ID til forventet sluttsaldo. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Valgfritt | Ignorer uredigerte leverandøroppføringer hvis eks-dag er etter avslutningen. Gjelder alle beholdninger med mindre tag_id er gitt. |
| `tag_id` | string Valgfritt | Begrens berørte eiendeler og kontoer til denne taggen fra list_tags. |
| `time_zone` | string Valgfritt | Utsagn IANA tidssone, for eksempel America/New_York. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av et nøyaktig utskriftsutbytte med bruttobeløp, kildeskatt og gebyrer, som valgfritt erstatter en leverandørpost.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Påkrevd | Åpen eller lukket beholdning. |
| `ex_dividend_date` | string Påkrevd | Eks-utbyttedato som vist på oppgaven. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Påkrevd |  exclusiveMinimum = 0 |
| `payment_date` | string Påkrevd | Betalingsdato som vist på kontoutskriften. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Påkrevd | Unik, stabil utbytte-ID. |
| `withholding_amount` | number Påkrevd |  minimum = 0 |
| `cash_account_id` | string Valgfritt | Kontantkvitteringskonto. Utelat kun for inntekt. |
| `currency` | string Valgfritt | Utbyttevaluta. Standard er beholdningens valuta. |
| `eligible_quantity` | number Valgfritt |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Valgfritt | Eksisterende manuelle justeringer for bruttobeløp, kildeskatt og gebyrer i denne rekkefølgen. Utelat poster som er null. |
| `fees` | number Valgfritt |  minimum = 0 |
| `kind` | string Valgfritt |  regular · special |
| `record_id` | string Valgfritt | Eksisterende leverandøroppføring for å erstatte om nødvendig. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av valg av tagg-gruppen som styrer standardinnstillinger for utbytte.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `tag_group_id` | string | null Påkrevd | Fra list_tags; null for ingen. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av å ignorere eller gjenopprette en utbyttepost.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `ignored` | boolean Påkrevd | — |
| `record_id` | string Påkrevd | Fra list_dividends. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av endring av standardinnstillinger for utbytte for en tagg eller utaggede beholdninger.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `default_id` | string Påkrevd | Bruk en tag-ID fra gruppen som bestemmer utbytteinnstillingene, eller den bokstavelige untagged. Se get_dividend_settings. |
| `cash_accounts` | object Valgfritt | Valutakode → kontantkonto-ID i den valutaen, eller null for å slette den. Valutaer som er utelatt, beholder deres. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Valgfritt |  cash · reinvested |
| `update_existing_records` | boolean Valgfritt | Beregn også eksisterende poster på nytt etter forrige sats. Standard er false. |
| `withholding_rate` | number | null Valgfritt | Kildeskattesats som desimal. Bruk null for ingen kildeskatt. maximum = 1 / minimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av redigering av datoer, bokføring eller beløp for et utbytte. Utskriftsposter godtar også eksakt brutto, skatt og gebyr.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `record_id` | string Påkrevd | Fra list_dividends. |
| `accept_provider_revision` | boolean Valgfritt | Ta datakildens nyere verdier i stedet; ikke passere noe annet. |
| `amount_per_unit` | number Valgfritt | Utbytte per enhet før skatt, i postens valuta. minimum = 0 |
| `cash_account_id` | string | null Valgfritt | Med kontanter: kontantkontoen det er betalt til, i postens valuta; null registrerer det bare som inntekt. En kvittering som avviker fra investeringsposisjonens innstilling gjelder for denne posten alene. |
| `eligible_quantity` | number Valgfritt | Enheter som kvalifiserte på eks-utbyttedagen. minimum = 0 |
| `fees` | number Valgfritt | Nøyaktige gebyrer på en oppgaveutbytte. minimum = 0 |
| `gross_amount` | number Valgfritt | Totalt bruttoutbytte før fradrag, nøyaktig som vist på megleroppgaven. exclusiveMinimum = 0 |
| `payment_date` | string Valgfritt | Betalingsdagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Valgfritt |  cash · reinvested |
| `reinvested_quantity` | number | null Valgfritt | For reinvested, spesifiser hvor mange enheter som ble kjøpt med utbyttet. Bruk null for å beregne mengden fra sluttkursen på betalingsdatoen. exclusiveMinimum = 0 |
| `withholding_amount` | number Valgfritt | Nøyaktig beløp for tilbakeholdt skatt på utbyttet, som vist på megleroppgaven. minimum = 0 |
| `withholding_rate` | number Valgfritt | Forskuddstrekksats som desimal, f.eks. 0.1 for 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av endring av utbyttebehandling eller kildeskatt for en beholdning.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Påkrevd | En beholdning med utbytte, fra get_dividend_settings. |
| `cash_account_id` | string | null Valgfritt | Med kontanter: kontoen i investeringsposisjonens valuta; null registrerer bare utbytte som inntekt. |
| `receipt_method` | string Valgfritt |  cash · reinvested |
| `update_existing_records` | boolean Valgfritt | Beregn også eksisterende poster på nytt med forrige sats. Standard er false (kun fremtidig utbytte). |
| `withholding_rate` | number | null Valgfritt | Kildeskattesats som desimal. Bruk null for ingen kildeskatt. maximum = 1 / minimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Relaterte guider

- [WorthTrail MCP-verktøyreferanse](https://worthtrail.app/no/mcp/tools/)
- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Versjonshistorikk](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
