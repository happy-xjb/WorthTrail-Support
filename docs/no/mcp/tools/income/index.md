[HTML](https://worthtrail.app/no/mcp/tools/income/)

# Utbytte og avstemming av kontoutskrifter

Utbytte og avstemming av kontoutskrifter. Tillatelser, parametere, resultater og eksempler på kall. Kontrollert for v1.4.69. Les [reglene for tillatelser, svar, feil og nye forsøk](https://worthtrail.app/no/mcp/tools/#protocol).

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

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder annonsert og estimert utbytte over de neste tolv månedene for måned, betaling og beholdning.

Resultatfelt (som aktuelt) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Dette verktøyet tar ingen inndataparametere.

### Eksempel på kall · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder beholdningsnivå og tag-standard for utbyttebestillingsinnstillinger.

Resultatfelt (som aktuelt) · `basis_tag_group` · `defaults` · `holdings`

Dette verktøyet tar ingen inndataparametere.

### Eksempel på kall · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder mengder og kontanter ved erklæringsavskjæring og forskjeller mot oppgitte forventninger.

Resultatfelt (som aktuelt) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- |
| `date` | string Obligatorisk | Uttalelsens lukkedag, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Valgfritt | Begrens kontanter til denne kontoen; uten en kode, inkluderer verdipapirer som gjøres opp gjennom den. |
| `expected_cash` | object Valgfritt | Konto-ID til forventet sluttsaldo. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Valgfritt | Eiendel-ID til forventede sluttenheter. Utelatte posisjoner blir ikke sammenlignet. additionalProperties = {"type": "number"} |
| `limit` | integer Valgfritt | Standard er 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfritt | Første dag med støtte for hovedbokføringer, inkludert. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Valgfritt | Tag fra list_tags. |
| `time_zone` | string Valgfritt | IANA tidssone, for eksempel America/New_York. Standard til porteføljerapporteringstidssonen. |

### Eksempel på kall · tools/call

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

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder leverandørutbyttehendelser og beløp per enhet for beholdninger.

Resultatfelt (som aktuelt) · `holdings`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Valgfritt | Bare denne ressursens hendelser. |

### Eksempel på kall · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder sideførte utbytteposter etter ex-dato, inkludert beløp og bestillingsstatus.

Resultatfelt (som aktuelt) · `records` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- |
| `asset_id` | string Valgfritt | Bare denne eiendelens utbytte. |
| `end_date` | string Valgfritt | Eks-utbytte på eller før denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfritt | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfritt | Eks-utbytte på eller etter denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Valgfritt |  pending · paid · ignored |

### Eksempel på kall · tools/call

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: setningskorrigeringer sammen. En stabil batch_id tillater et matchende nytt forsøk. Gjenbruk av det med forskjellige argumenter mislykkes.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `batch_id` | string Obligatorisk | Unik, stabil uttalelse eller korrigerings-ID. |
| `cash_entries` | array[object] Valgfritt | — |
| `cash_entries[].amount` | number Obligatorisk | — |
| `cash_entries[].date` | string Obligatorisk | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `cash_entries[].cash_account_id` | string Valgfritt | Kontantkonto for ny justering. |
| `cash_entries[].cash_entry_id` | string Valgfritt | Eksisterende manuell kontantjustering for å redigere. |
| `cash_entries[].note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Valgfritt | Unik, stabil ID for en ny justering. |
| `date` | string Valgfritt | Utdragsskjæringsdagen for forhåndsvisningen av kontanter. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Valgfritt |  Argumenter for kontantutbytte fra update_dividend_record, uten bekreftelse eller accept_provider_revision. |
| `dividends` | array[object] Valgfritt | — |
| `dividends[].asset_id` | string Obligatorisk | Åpen eller lukket beholdning. |
| `dividends[].ex_dividend_date` | string Obligatorisk | Eks-utbyttedato som vist på oppgaven. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Obligatorisk |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Obligatorisk | Betalingsdato som vist på kontoutskriften. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Obligatorisk | Unik, stabil utbytte-ID. |
| `dividends[].withholding_amount` | number Obligatorisk |  minimum = 0 |
| `dividends[].cash_account_id` | string Valgfritt | Kontantkvitteringskonto. Utelat kun for inntekt. |
| `dividends[].currency` | string Valgfritt | Utbyttets valuta. Som standard brukes posisjonens valuta. |
| `dividends[].eligible_quantity` | number Valgfritt |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Valgfritt | Eksisterende manuelle justeringer for brutto, forskuddstrekk og gebyrer, i den rekkefølgen. Utelat null ben. |
| `dividends[].fees` | number Valgfritt |  minimum = 0 |
| `dividends[].kind` | string Valgfritt |  regular · special |
| `dividends[].record_id` | string Valgfritt | Eksisterende leverandøroppføring for å erstatte om nødvendig. |
| `expected_cash` | object Valgfritt | Kontantkonto-ID til forventet sluttsaldo. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Valgfritt | Ignorer uredigerte leverandøroppføringer hvis eks-dag er etter avslutningen. Gjelder alle beholdninger med mindre tag_id er gitt. |
| `tag_id` | string Valgfritt | Begrens berørte eiendeler og kontoer til denne taggen fra list_tags. |
| `time_zone` | string Valgfritt | Utsagn IANA tidssone, for eksempel America/New_York. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: et eksakt regnskapsutbytte med bruttobeløp, forskuddstrekk og gebyrer, som eventuelt erstatter en matchet leverandørpost.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | Åpen eller lukket beholdning. |
| `ex_dividend_date` | string Obligatorisk | Eks-utbyttedato som vist på oppgaven. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Obligatorisk |  exclusiveMinimum = 0 |
| `payment_date` | string Obligatorisk | Betalingsdato som vist på kontoutskriften. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Obligatorisk | Unik, stabil utbytte-ID. |
| `withholding_amount` | number Obligatorisk |  minimum = 0 |
| `cash_account_id` | string Valgfritt | Kontantkvitteringskonto. Utelat kun for inntekt. |
| `currency` | string Valgfritt | Utbyttets valuta. Som standard brukes posisjonens valuta. |
| `eligible_quantity` | number Valgfritt |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Valgfritt | Eksisterende manuelle justeringer for brutto, forskuddstrekk og gebyrer, i den rekkefølgen. Utelat null ben. |
| `fees` | number Valgfritt |  minimum = 0 |
| `kind` | string Valgfritt |  regular · special |
| `record_id` | string Valgfritt | Eksisterende leverandøroppføring for å erstatte om nødvendig. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: velge taggruppen som bestemmer utbyttestandarder.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tag_group_id` | string | null Obligatorisk | Fra list_tags; null for ingen. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: ignorere eller gjenopprette en utbyttepost.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `ignored` | boolean Obligatorisk | — |
| `record_id` | string Obligatorisk | Fra list_dividends. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: endring av standard utbytteinnstillinger for en tag eller umerkede beholdninger.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- |
| `default_id` | string Obligatorisk | Bruk en tag-ID fra gruppen som bestemmer utbytteinnstillingene, eller den bokstavelige untagged. Se get_dividend_settings. |
| `cash_accounts` | object Valgfritt | Valutakode → kontantkonto-ID i den valutaen, eller null for å slette den. Valutaer som er utelatt, beholder deres. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Valgfritt |  cash · reinvested |
| `update_existing_records` | boolean Valgfritt | Beregn også eksisterende poster på nytt etter forrige sats. Standard er false. |
| `withholding_rate` | number | null Valgfritt | Kildeskattesats som desimal. Bruk null for ingen kildeskatt. maximum = 1 / minimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: redigering av utbyttedatoer, bestilling eller beløp. Utdragsposter aksepterer også nøyaktig brutto, forskuddstrekk og gebyrer.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `record_id` | string Obligatorisk | Fra list_dividends. |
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

### Eksempel på kall · tools/call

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: endring av utbyttebehandling eller tilbakeholdelse for en investeringsposisjon.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | En beholdning med utbytte, fra get_dividend_settings. |
| `cash_account_id` | string | null Valgfritt | Med kontanter: kontoen i investeringsposisjonens valuta; null registrerer bare utbytte som inntekt. |
| `receipt_method` | string Valgfritt |  cash · reinvested |
| `update_existing_records` | boolean Valgfritt | Beregn også eksisterende poster på nytt med forrige sats. Standard er false (kun fremtidig utbytte). |
| `withholding_rate` | number | null Valgfritt | Kildeskattesats som desimal. Bruk null for ingen kildeskatt. maximum = 1 / minimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Relaterte veiledninger

- [Oversikt over MCP-verktøy](https://worthtrail.app/no/mcp/tools/)
- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Versjonshistorikk for porteføljen og MCP](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
