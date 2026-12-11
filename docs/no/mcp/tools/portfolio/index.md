[HTML](https://worthtrail.app/no/mcp/tools/portfolio/)

# Portefølje, avkastning og øyeblikksbilder

Portefølje, avkastning og øyeblikksbilder. Tillatelser, parametere, resultater og eksempler på kall. Kontrollert for v1.4.69. Les [reglene for tillatelser, svar, feil og nye forsøk](https://worthtrail.app/no/mcp/tools/#protocol).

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: lagrer dagens manuelle øyeblikksbilde, erstatter en tidligere manuell registrering for i dag.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: sletting av øyeblikksbilde-IDer. Det kan ikke angres. Automatisk historikk kan fylles på.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- |
| `snapshot_ids` | array[string] Obligatorisk | IDer fra list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder medlemmers eiendeler og gjeld, nettoverdi og vekter for hver tagg i en gruppe, inkludert umerkede varer.

Resultatfelt (som aktuelt) · `tag_group` · `total_assets` · `groups`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `tag_group_id` | string Obligatorisk | Fra list_tags. |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |

### Eksempel på kall · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder daterte mengder, priser, kostnad, verdi og ventende utbytte for en åpen, lukket eller slettet eiendel.

Resultatfelt (som aktuelt) · `asset_id` · `days` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | Fra list_positions, list_closed_positions eller et øyeblikksbilde. |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |
| `end_date` | string Valgfritt | Siste dag, inkludert. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfritt | Standard er 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfritt | Første dag inkludert. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kall · tools/call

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

Lesing · aktiver agenttilgang og lås opp appen

Viser kostnaden og markedsverdien for posisjoner med en registrert kjøpskostnad, deres realiserte og urealiserte gevinster eller tap, og gevinster eller tap fra lukkede posisjoner.

Resultatfelt (som aktuelt) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |

### Eksempel på kall · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder kalenderperioder med inntjening, avkastning og sluttverdi, eventuelt inkludert bidrag.

Resultatfelt (som aktuelt) · `period` · `scope` · `periods` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- |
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

### Eksempel på kall · tools/call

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

Lesing · aktiver agenttilgang og lås opp appen

Viser statusen til markedspriser, de aktiverte markedsdatakildene, hull i historiske data og fremgang i å fylle disse hullene.

Resultatfelt (som aktuelt) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Dette verktøyet tar ingen inndataparametere.

### Eksempel på kall · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Lesing · aktiver agenttilgang og lås opp appen

Viser gjeldende og maksimal nedgang og datoene for topp, bunn og utvinning for hver nedgang.

Resultatfelt (som aktuelt) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string Obligatorisk | 1W, 1M, 3M, 6M og 1Y slutter nå; MTD og YTD starter på måneden eller året; ALL dekker hele historien; CUSTOM trenger start_date og end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valgfritt | Brukes når scope = asset. |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |
| `end_date` | string Valgfritt | Siste dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valgfritt | Returner også nedtrekket for hver dag. Standard er false. |
| `scope` | string Valgfritt | Standard er net_worth. For asset, angi asset_id for en åpen eller lukket posisjon. For tag, oppgi tag_group_id. For å velge en enkelt kode i den gruppen, oppgi også tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valgfritt | Første dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valgfritt | Brukes når scope = tag. Hent ID-en med list_tags. |
| `tag_id` | string Valgfritt | Når scope = tag, spesifiser IDen til én tag i gruppen eller utelat dette feltet for å velge hele gruppen. |

### Eksempel på kall · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Lesing · aktiver agenttilgang og lås opp appen

Viser valutakurser mot amerikanske dollar og basisvalutaen og identifiserer deres kilde. Angi en dato for å hente lagrede historiske valutakurser.

Resultatfelt (som aktuelt) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string Valgfritt | En siste dag; dens daglige rekordpriser. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kall · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder FIRE forutsetninger, omfang, mål, passiv inntekt og fremdriftsestimater.

Resultatfelt (som aktuelt) · `settings` · `counted_scope` · `counted` · `passive_income`

Dette verktøyet tar ingen inndataparametere.

### Eksempel på kall · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Lesing · aktiver agenttilgang og lås opp appen

Viser nettoformue, eiendeler, gjeld, antall posisjoner og resultatet for posisjoner med registrert anskaffelseskost.

Resultatfelt (som aktuelt) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |

### Eksempel på kall · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Lesing · aktiver agenttilgang og lås opp appen

Viser start- og sluttvurderingene, verdiendringen og investeringsavkastningen. Hvis historiske data er utilstrekkelige, kan noen felt være null. For CUSTOM, spesifiser begge datoene.

Resultatfelt (som aktuelt) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- |
| `range` | string Obligatorisk | 1W, 1M, 3M, 6M og 1Y slutter nå; MTD og YTD starter på måneden eller året; ALL dekker hele historien; CUSTOM trenger start_date og end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valgfritt | Brukes når scope = asset. |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |
| `curve` | string Valgfritt | Bruk value (standard) for å plotte den totale verdien av de valgte posisjonene. Bruk earnings for å plotte akkumulert fortjeneste eller tap siden den første dagen. value · earnings |
| `end_date` | string Valgfritt | Siste dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valgfritt | Returner også hvert diagrampunkt. Standard er false. |
| `scope` | string Valgfritt | Standard er net_worth. For asset, angi asset_id for en åpen eller lukket posisjon. For tag, oppgi tag_group_id. For å velge en enkelt kode i den gruppen, oppgi også tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valgfritt | Første dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valgfritt | Brukes når scope = tag. Hent ID-en med list_tags. |
| `tag_id` | string Valgfritt | Når scope = tag, spesifiser IDen til én tag i gruppen eller utelat dette feltet for å velge hele gruppen. |

### Eksempel på kall · tools/call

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

Lesing · aktiver agenttilgang og lås opp appen

Viser posisjonene, utestående gjeld og valutakurser i det valgte øyeblikksbildet, kildene til prisene og om dataene er fullstendige.

Resultatfelt (som aktuelt) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |
| `date` | string Valgfritt | En dag; dens daglige rekord brukes. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Valgfritt | En rekord fra list_snapshot_records. |

### Eksempel på kall · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder datert nettoverdi, aktiva- og forpliktelsesverdier og antall kildedager. max_points kontrollerer prøvetaking.

Resultatfelt (som aktuelt) · `currency` · `day_count` · `points`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |
| `end_date` | string Valgfritt | Siste dag, inkludert. Standard til i dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Valgfritt | Standard er 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Valgfritt | Første dag inkludert. Standard til den tidligste posten. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kall · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder den totale forpliktelsesbalansen i rapporteringsvalutaen og individuelle forpliktelsesposter.

Resultatfelt (som aktuelt) · `currency` · `total` · `liabilities`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |

### Eksempel på kall · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Lesing · aktiver agenttilgang og lås opp appen

Viser åpne investeringsposisjoner og kontantkontoer med deres IDer, originale valutaer, mengder, verdivurderinger, kostnader, porteføljevekter og tagger. Bruk currency for å velge valuta for rapportering av beløp.

Resultatfelt (som aktuelt) · `currency` · `as_of` · `positions`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- |
| `category` | string Valgfritt | Kun stillinger i denne kategorien. `custom` dekker kontanter, innskudd og manuelt verdsatte eiendeler. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Valgfritt | ISO valutakode for å rapportere beløp i. Standard til brukerens basisvaluta. |

### Eksempel på kall · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder daterte postidentifikatorer og kilder for øyeblikksbildedetaljer eller sletting.

Resultatfelt (som aktuelt) · `currency` · `records`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `end_date` | string Valgfritt | Siste dag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfritt | Standard er 100. maximum = 500 / minimum = 1 |
| `start_date` | string Valgfritt | Første dag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kall · tools/call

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: bytte porteføljens rapporteringsvaluta.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Obligatorisk | ISO 4217 valutakode, for eksempel USD eller CNY. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: en endring til FIRE forutsetninger. Bruk årlige utgifter i basisvaluta og priser som brøker.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `annual_contribution` | number | null Valgfritt | Lagt til hvert år, i basisvalutaen; null er automatisk (det som har kommet inn utenfra i løpet av de siste tolv månedene). minimum = 0 |
| `annual_spending` | number Valgfritt | Årlige utgifter i basisvalutaen. exclusiveMinimum = 0 |
| `birth_year` | integer | null Valgfritt | Med plan_to_age, planlegg til den alderen; både null å planlegge etter uttaksraten alene. |
| `expected_return` | number Valgfritt | Årlig avkastning som en brøkdel, kun for anslaget. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Valgfritt | Regn de neste tolv månedenes utbytte som passiv inntekt. |
| `include_interest` | boolean Valgfritt | Regn de neste tolv månedenes terminrenter som passiv inntekt. |
| `plan_to_age` | integer | null Valgfritt | Målalder for den økonomiske anslaget. Den må overstige gjeldende alder. |
| `withdrawal_rate` | number Valgfritt | Uttaksrate som desimaltall. Fireprosentregelen tilsvarer 0.04. Velg 0.03, 0.035, 0.04 eller en annen rate. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Relaterte veiledninger

- [Oversikt over MCP-verktøy](https://worthtrail.app/no/mcp/tools/)
- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Versjonshistorikk for porteføljen og MCP](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
