[HTML](https://worthtrail.app/da/mcp/tools/portfolio/)

# Portefølje, afkast og snapshots

Portefølje, afkast og snapshots. Tilladelser, parametre, resultater og eksempler på kald. Kontrolleret for v1.4.69. Læs [reglerne for tilladelser, svar, fejl og nye forsøg](https://worthtrail.app/da/mcp/tools/#protocol).

## Værktøjer på denne side

- [`create_snapshot`](https://worthtrail.app/da/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/da/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/da/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/da/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/da/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/da/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/da/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/da/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/da/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/da/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/da/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/da/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/da/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/da/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/da/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/da/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/da/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/da/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/da/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: gemmer dagens manuelle snapshot, erstatter en tidligere manuel registrering for i dag.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: sletning af snapshot-id'er. Det kan ikke fortrydes. Automatisk historie kan genopfyldes.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- |
| `snapshot_ids` | array[string] Påkrævet | Id'er fra list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder medlemmernes aktiver og passiver, nettoværdi og vægte for hvert tag i en gruppe, inklusive ukodede poster.

Resultatfelter (hvis relevant) · `tag_group` · `total_assets` · `groups`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `tag_group_id` | string Påkrævet | Fra list_tags. |
| `currency` | string Valgfrit | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |

### Eksempel på kald · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder daterede mængder, priser, omkostninger, værdi og ventende udbytte for et åbent, lukket eller slettet aktiv.

Resultatfelter (hvis relevant) · `asset_id` · `days` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | Fra list_positions, list_closed_positions eller et øjebliksbillede. |
| `currency` | string Valgfrit | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `end_date` | string Valgfrit | Sidste dag inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfrit | Standard er 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfrit | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfrit | Første dag inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kald · tools/call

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

Læsning · aktivér agentadgang, og lås appen op

Viser omkostningerne og markedsværdien af positioner med en registreret købspris, deres realiserede og urealiserede gevinster eller tab og gevinster eller tab fra lukkede positioner.

Resultatfelter (hvis relevant) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Valgfrit | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |

### Eksempel på kald · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder kalenderperioder med indtjening, afkast og slutværdi, eventuelt inklusive bidrag.

Resultatfelter (hvis relevant) · `period` · `scope` · `periods` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- |
| `asset_id` | string Valgfrit | Bruges når scope = asset. |
| `currency` | string Valgfrit | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `end_date` | string Valgfrit | Kun perioder, der starter på eller før denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Valgfrit | Angiv også, hvad hvert aktiv og passiv har bidraget med. Op til 400 perioder pr. opkald. |
| `limit` | integer Valgfrit | Standard er 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfrit | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `period` | string Valgfrit | Standardværdi: day. day · week · month · year |
| `scope` | string Valgfrit | Standard er net_worth. For asset skal du angive asset_id for en åben eller lukket position. For tag skal du angive tag_group_id. For at vælge et enkelt tag i den gruppe skal du også angive tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valgfrit | Kun perioder, der starter på eller efter denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valgfrit | Bruges når scope = tag. Hent ID'et med list_tags. |
| `tag_id` | string Valgfrit | Når scope = tag, angiv ID'et for et tag i gruppen eller udelad dette felt for at vælge hele gruppen. |

### Eksempel på kald · tools/call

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

Læsning · aktivér agentadgang, og lås appen op

Viser status for markedspriser, de aktiverede markedsdatakilder, huller i historiske data og fremskridt med at udfylde disse huller.

Resultatfelter (hvis relevant) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Dette værktøj tager ingen inputparametre.

### Eksempel på kald · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Læsning · aktivér agentadgang, og lås appen op

Viser den aktuelle og maksimale nedgang og datoerne for top, lavpunkt og genopretning for hvert fald.

Resultatfelter (hvis relevant) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string Påkrævet | 1W, 1M, 3M, 6M og 1Y slutter nu; MTD og YTD starter ved måneden eller året; ALL dækker hele historien; CUSTOM har brug for start_date og end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valgfrit | Bruges når scope = asset. |
| `currency` | string Valgfrit | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `end_date` | string Valgfrit | Sidste dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valgfrit | Returner også udtrækningen af hver dag. Standard er false. |
| `scope` | string Valgfrit | Standard er net_worth. For asset skal du angive asset_id for en åben eller lukket position. For tag skal du angive tag_group_id. For at vælge et enkelt tag i den gruppe skal du også angive tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valgfrit | Første dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valgfrit | Bruges når scope = tag. Hent ID'et med list_tags. |
| `tag_id` | string Valgfrit | Når scope = tag, angiv ID'et for et tag i gruppen eller udelad dette felt for at vælge hele gruppen. |

### Eksempel på kald · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Læsning · aktivér agentadgang, og lås appen op

Viser valutakurser i forhold til den amerikanske dollar og basisvalutaen og identificerer deres kilde. Angiv en dato for at hente gemte historiske valutakurser.

Resultatfelter (hvis relevant) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string Valgfrit | En sidste dag; dens daglige rekordkurser. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kald · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder FIRE antagelser, omfang, mål, passiv indkomst og fremskridtsestimater.

Resultatfelter (hvis relevant) · `settings` · `counted_scope` · `counted` · `passive_income`

Dette værktøj tager ingen inputparametre.

### Eksempel på kald · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Læsning · aktivér agentadgang, og lås appen op

Viser nettoformue, aktiver, gæld, antal positioner og resultatet for positioner med registreret anskaffelsespris.

Resultatfelter (hvis relevant) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- |
| `currency` | string Valgfrit | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |

### Eksempel på kald · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Læsning · aktivér agentadgang, og lås appen op

Viser start- og slutvurderingerne, værdiændringen og investeringsafkastet. Hvis historiske data er utilstrækkelige, kan nogle felter være null. For CUSTOM skal du angive begge datoer.

Resultatfelter (hvis relevant) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- |
| `range` | string Påkrævet | 1W, 1M, 3M, 6M og 1Y slutter nu; MTD og YTD starter ved måneden eller året; ALL dækker hele historien; CUSTOM har brug for start_date og end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valgfrit | Bruges når scope = asset. |
| `currency` | string Valgfrit | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `curve` | string Valgfrit | Brug value (standard) til at plotte den samlede værdi af de valgte positioner. Brug earnings til at plotte akkumuleret fortjeneste eller tab siden den første dag. value · earnings |
| `end_date` | string Valgfrit | Sidste dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valgfrit | Returner også hvert diagrampunkt. Standard er false. |
| `scope` | string Valgfrit | Standard er net_worth. For asset skal du angive asset_id for en åben eller lukket position. For tag skal du angive tag_group_id. For at vælge et enkelt tag i den gruppe skal du også angive tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valgfrit | Første dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valgfrit | Bruges når scope = tag. Hent ID'et med list_tags. |
| `tag_id` | string Valgfrit | Når scope = tag, angiv ID'et for et tag i gruppen eller udelad dette felt for at vælge hele gruppen. |

### Eksempel på kald · tools/call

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

Læsning · aktivér agentadgang, og lås appen op

Viser positionerne, udestående gæld og valutakurser i det valgte øjebliksbillede, kilderne til dets priser og om dets data er fuldstændige.

Resultatfelter (hvis relevant) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Valgfrit | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `date` | string Valgfrit | En dag; dens daglige rekord bruges. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Valgfrit | En rekord fra list_snapshot_records. |

### Eksempel på kald · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder daterede nettoværdier, aktiv- og passivværdier og kildedage. max_points kontrollerer prøvetagning.

Resultatfelter (hvis relevant) · `currency` · `day_count` · `points`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Valgfrit | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `end_date` | string Valgfrit | Sidste dag inklusive. Standard til i dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Valgfrit | Standard er 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Valgfrit | Første dag inklusive. Standard til den tidligste rekord. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kald · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder den samlede passivsaldo i rapporteringsvalutaen og individuelle passivposter.

Resultatfelter (hvis relevant) · `currency` · `total` · `liabilities`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Valgfrit | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |

### Eksempel på kald · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Læsning · aktivér agentadgang, og lås appen op

Viser åbne investeringspositioner og kontantkonti med deres id'er, originale valutaer, mængder, værdiansættelser, omkostninger, porteføljevægte og tags. Brug currency til at vælge valutaen for rapportering af beløb.

Resultatfelter (hvis relevant) · `currency` · `as_of` · `positions`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- |
| `category` | string Valgfrit | Kun stillinger i denne kategori. `custom` dækker kontanter, indskud og manuelt værdiansatte aktiver. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Valgfrit | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |

### Eksempel på kald · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder daterede postidentifikatorer og kilder til snapshotdetaljer eller sletning.

Resultatfelter (hvis relevant) · `currency` · `records`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `end_date` | string Valgfrit | Sidste dag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfrit | Standard er 100. maximum = 500 / minimum = 1 |
| `start_date` | string Valgfrit | Første dag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kald · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: skift af porteføljens rapporteringsvaluta.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Påkrævet | ISO 4217 valutakode, såsom USD eller CNY. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: en ændring til FIRE-antagelser. Brug årlige udgifter i basisvaluta og satser som brøker.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `annual_contribution` | number | null Valgfrit | Tilføjes hvert år i basisvalutaen; null er automatisk (det, der kom ind udefra i løbet af de sidste tolv måneder). minimum = 0 |
| `annual_spending` | number Valgfrit | Årligt forbrug i basisvalutaen. exclusiveMinimum = 0 |
| `birth_year` | integer | null Valgfrit | Med plan_to_age, planlæg til den alder; både null at planlægge efter tilbagetrækningssatsen alene. |
| `expected_return` | number Valgfrit | Årligt afkast som en brøkdel, kun for fremskrivningen. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Valgfrit | Tæl de næste 12 måneders udbytte som passiv indkomst. |
| `include_interest` | boolean Valgfrit | Tæl de næste 12 måneders indskudsrente som passiv indkomst. |
| `plan_to_age` | integer | null Valgfrit | Målalder for den økonomiske fremskrivning. Det skal overstige den nuværende alder. |
| `withdrawal_rate` | number Valgfrit | Udbetalingsrate som decimaltal. Fireprocentsreglen svarer til 0.04. Vælg 0.03, 0.035, 0.04 eller en anden rate. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Relaterede vejledninger

- [Oversigt over MCP-værktøjer](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik for porteføljen og MCP](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
