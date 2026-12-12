[HTML](https://worthtrail.app/no/mcp/tools/portfolio/)

# Portefølje, avkastning og snapshots

Portefølje, avkastning og snapshots: tillatelser, parametere, resultater og eksempelkall. Verifisert mot v1.4.69. Les de [felles reglene for tillatelser, svar, feil og nye forsøk](https://worthtrail.app/no/mcp/tools/#protocol).

## Verktøy på denne siden

- [`create_snapshot`](https://worthtrail.app/no/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/no/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/no/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/no/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/no/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/no/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/no/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/no/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/no/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/no/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/no/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/no/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/no/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/no/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/no/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/no/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/no/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/no/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/no/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av å lagre dagens manuelle snapshot, og erstatter et eventuelt tidligere manuelt snapshot fra i dag.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av sletting av snapshots etter ID. Kan ikke angres; automatisk historikk kan fylles inn på nytt.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `snapshot_ids` | array[string] Påkrevd | IDer fra list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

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

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer eiendeler, gjeld, nettoverdi og vekter for hver tagg i en gruppe, inkludert poster uten tagg.

Resultatfelt (der det er aktuelt) · `tag_group` · `total_assets` · `groups`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `tag_group_id` | string Påkrevd | Fra list_tags. |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |

### Eksempelkall · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer daterte antall, kurser, kostpris, verdi og ventende utbytter for en åpen, lukket eller slettet eiendel.

Resultatfelt (der det er aktuelt) · `asset_id` · `days` · `next_offset`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Påkrevd | Fra list_positions, list_closed_positions eller et øyeblikksbilde. |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |
| `end_date` | string Valgfritt | Siste dag, inkludert. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfritt | Standard er 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfritt | Første dag inkludert. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkall · tools/call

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

Lesing · Agenttilgang aktivert og appen låst opp

Lister posisjoner med registrert kostpris, kostpris, markedsverdi, realisert og urealisert resultat samt gevinster fra lukkede posisjoner.

Resultatfelt (der det er aktuelt) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |

### Eksempelkall · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer kalenderperioder med avkastning, prosentvis avkastning og sluttverdi, valgfritt med bidrag fra hver eiendel og gjeldspost.

Resultatfelt (der det er aktuelt) · `period` · `scope` · `periods` · `next_offset`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `asset_id` | string Valgfritt | Brukes når scope = asset. |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |
| `end_date` | string Valgfritt | Kun perioder som starter på eller før denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Valgfritt | List også opp hva hver eiendel og forpliktelse bidro med. Opptil 400 perioder per samtale. |
| `limit` | integer Valgfritt | Standard er 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |
| `period` | string Valgfritt | Standardverdi: day. day · week · month · year |
| `scope` | string Valgfritt | Standard er net_worth. For asset, angi asset_id for en åpen eller lukket posisjon. For tag, oppgi tag_group_id. For å velge en enkelt kode i den gruppen, oppgi også tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valgfritt | Kun perioder som starter på eller etter denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valgfritt | Brukes når scope = tag. Hent ID-en med list_tags. |
| `tag_id` | string Valgfritt | Når scope = tag, spesifiser IDen til én tag i gruppen eller utelat dette feltet for å velge hele gruppen. |

### Eksempelkall · tools/call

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

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer kursstatus, aktiverte kilder, historikkhull og fremdrift for etterfylling.

Resultatfelt (der det er aktuelt) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Ingen inndataparametere.

### Eksempelkall · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer gjeldende og maksimal drawdown samt enkelte fallperioder med dato for topp, bunn og innhenting.

Resultatfelt (der det er aktuelt) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `range` | string Påkrevd | 1W, 1M, 3M, 6M og 1Y slutter nå; MTD og YTD starter på måneden eller året; ALL dekker hele historien; CUSTOM trenger start_date og end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valgfritt | Brukes når scope = asset. |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |
| `end_date` | string Valgfritt | Siste dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valgfritt | Returner også daglig drawdown. Standard er false. |
| `scope` | string Valgfritt | Standard er net_worth. For asset, angi asset_id for en åpen eller lukket posisjon. For tag, oppgi tag_group_id. For å velge en enkelt kode i den gruppen, oppgi også tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valgfritt | Første dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valgfritt | Brukes når scope = tag. Hent ID-en med list_tags. |
| `tag_id` | string Valgfritt | Når scope = tag, spesifiser IDen til én tag i gruppen eller utelat dette feltet for å velge hele gruppen. |

### Eksempelkall · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer valutakurser per USD og i basisvalutaen med kildeinformasjon. Oppgi en dato for lagrede historiske kurser.

Resultatfelt (der det er aktuelt) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `date` | string Valgfritt | En tidligere dato; bruker valutakursene fra den daglige registreringen for denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkall · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer FIRE-forutsetninger, utvalg, målbeløp, passiv inntekt og fremdriftsestimater.

Resultatfelt (der det er aktuelt) · `settings` · `counted_scope` · `counted` · `passive_income`

Ingen inndataparametere.

### Eksempelkall · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer nettoformue, eiendeler, gjeld, antall poster og gevinst eller tap på posisjoner med registrert kostpris.

Resultatfelt (der det er aktuelt) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |

### Eksempelkall · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer start- og sluttverdi, verdiendring og investeringsavkastning. Ved manglende historikk kan felt være null. CUSTOM krever begge datoene.

Resultatfelt (der det er aktuelt) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `range` | string Påkrevd | 1W, 1M, 3M, 6M og 1Y slutter nå; MTD og YTD starter på måneden eller året; ALL dekker hele historien; CUSTOM trenger start_date og end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valgfritt | Brukes når scope = asset. |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |
| `curve` | string Valgfritt | value (standard) viser verdien av utvalget; earnings viser akkumulert gevinst og tap fra første dag, som i P&L-grafen. value · earnings |
| `end_date` | string Valgfritt | Siste dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valgfritt | Returner også hvert diagrampunkt. Standard er false. |
| `scope` | string Valgfritt | Standard er net_worth. For asset, angi asset_id for en åpen eller lukket posisjon. For tag, oppgi tag_group_id. For å velge en enkelt kode i den gruppen, oppgi også tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valgfritt | Første dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valgfritt | Brukes når scope = tag. Hent ID-en med list_tags. |
| `tag_id` | string Valgfritt | Når scope = tag, spesifiser IDen til én tag i gruppen eller utelat dette feltet for å velge hele gruppen. |

### Eksempelkall · tools/call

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

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer beholdninger, gjeld, valutakurser, kurskilder og fullstendighet for ett enkelt snapshot.

Resultatfelt (der det er aktuelt) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |
| `date` | string Valgfritt | En dato; den daglige registreringen for denne dagen brukes. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Valgfritt | En rekord fra list_snapshot_records. |

### Eksempelkall · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer daterte verdier for nettoformue, eiendeler og gjeld samt antall kildedager. max_points begrenser antall returnerte datapunkter.

Resultatfelt (der det er aktuelt) · `currency` · `day_count` · `points`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |
| `end_date` | string Valgfritt | Siste dag, inkludert. Standard til i dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Valgfritt | Standard er 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Valgfritt | Første dag inkludert. Standard til den tidligste posten. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkall · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer samlet gjeldssaldo i rapporteringsvalutaen samt hver enkelt gjeldspost.

Resultatfelt (der det er aktuelt) · `currency` · `total` · `liabilities`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |

### Eksempelkall · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Lesing · Agenttilgang aktivert og appen låst opp

Lister åpne posisjoner og kontantkontoer med ID-er, opprinnelig valuta, antall, verdier, kostpris, vekter og tagger. Parameteren currency styrer rapporteringsvalutaen.

Resultatfelt (der det er aktuelt) · `currency` · `as_of` · `positions`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `category` | string Valgfritt | Kun stillinger i denne kategorien. `custom` dekker kontanter, innskudd og manuelt verdsatte eiendeler. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |

### Eksempelkall · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Lesing · Agenttilgang aktivert og appen låst opp

Lister daterte snapshot-ID-er og kilder for detaljoppslag eller sletting.

Resultatfelt (der det er aktuelt) · `currency` · `records`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `end_date` | string Valgfritt | Siste dag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfritt | Standard er 100. maximum = 500 / minimum = 1 |
| `start_date` | string Valgfritt | Første dag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkall · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av å endre porteføljens rapporteringsvaluta.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `currency` | string Påkrevd | ISO 4217 valutakode, for eksempel USD eller CNY. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av endringer i FIRE-forutsetningene. Oppgi årlig forbruk i basisvalutaen og satser som desimaltall.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `annual_contribution` | number | null Valgfritt | Lagt til hvert år, i basisvalutaen; null er automatisk (det som har kommet inn utenfra i løpet av de siste tolv månedene). minimum = 0 |
| `annual_spending` | number Valgfritt | Årlige utgifter i basisvalutaen. exclusiveMinimum = 0 |
| `birth_year` | integer | null Valgfritt | Med plan_to_age, planlegg til den alderen; både null å planlegge etter uttaksraten alene. |
| `expected_return` | number Valgfritt | Årlig avkastning som en brøkdel, kun for anslaget. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Valgfritt | Regn de neste tolv månedenes utbytte som passiv inntekt. |
| `include_interest` | boolean Valgfritt | Regn de neste tolv månedenes terminrenter som passiv inntekt. |
| `plan_to_age` | integer | null Valgfritt | Målalder for den økonomiske anslaget. Den må overstige gjeldende alder. |
| `withdrawal_rate` | number Valgfritt | Uttaksrate som desimaltall. Fireprosentregelen tilsvarer 0.04. Velg 0.03, 0.035, 0.04 eller en annen rate. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Relaterte guider

- [WorthTrail MCP-verktøyreferanse](https://worthtrail.app/no/mcp/tools/)
- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Versjonshistorikk](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
