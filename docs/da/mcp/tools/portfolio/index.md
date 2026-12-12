[HTML](https://worthtrail.app/da/mcp/tools/portfolio/)

# Portefølje, afkast og snapshots

Portefølje, afkast og snapshots: tilladelser, parametre, resultater og eksempelkald. Verificeret mod v1.4.69. Læs de [fælles regler for tilladelser, svar, fejl og genforsøg](https://worthtrail.app/da/mcp/tools/#protocol).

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

Viser en forhåndsvisning af at gemme dagens manuelle snapshot og erstatte et eventuelt tidligere manuelt snapshot fra i dag.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af sletning af snapshots efter ID. Kan ikke fortrydes; automatisk historik kan genopbygges.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `snapshot_ids` | array[string] Påkrævet | Id'er fra list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer aktiver, gæld, nettoværdi og vægte for hvert tag i en gruppe, inklusive poster uden tag.

Resultatfelter (hvis relevant) · `tag_group` · `total_assets` · `groups`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `tag_group_id` | string Påkrævet | Fra list_tags. |
| `currency` | string Valgfri | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |

### Eksempelkald · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer daterede antal, kurser, kostpris, værdi og afventende udbytter for et åbent, lukket eller slettet aktiv.

Resultatfelter (hvis relevant) · `asset_id` · `days` · `next_offset`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Fra list_positions, list_closed_positions eller et snapshot. |
| `currency` | string Valgfri | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `end_date` | string Valgfri | Sidste dag inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfri | Standard er 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfri | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfri | Første dag inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkald · tools/call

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

Læsning · Agentadgang aktiveret, og appen låst op

Lister positioner med registreret anskaffelsespris, kostpris, markedsværdi, realiseret og urealiseret resultat samt resultat for lukkede positioner.

Resultatfelter (hvis relevant) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `currency` | string Valgfri | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |

### Eksempelkald · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer kalenderperioder med afkast, procentvist afkast og slutværdi, valgfrit opdelt med bidrag fra hver position og gældspost.

Resultatfelter (hvis relevant) · `period` · `scope` · `periods` · `next_offset`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Valgfri | Bruges når scope = asset. |
| `currency` | string Valgfri | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `end_date` | string Valgfri | Kun perioder, der starter på eller før denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Valgfri | Angiv også, hvad hvert aktiv og passiv har bidraget med. Op til 400 perioder pr. opkald. |
| `limit` | integer Valgfri | Standard er 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfri | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `period` | string Valgfri | Standardværdi: day. day · week · month · year |
| `scope` | string Valgfri | Standard er net_worth. For asset skal du angive asset_id for en åben eller lukket position. For tag skal du angive tag_group_id. For at vælge et enkelt tag i den gruppe skal du også angive tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valgfri | Kun perioder, der starter på eller efter denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valgfri | Bruges når scope = tag. Hent ID'et med list_tags. |
| `tag_id` | string Valgfri | Når scope = tag, angiv ID'et for et tag i gruppen eller udelad dette felt for at vælge hele gruppen. |

### Eksempelkald · tools/call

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

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer kursstatus, aktiverede datakilder, historikhuller og status for genberegning.

Resultatfelter (hvis relevant) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Ingen inputparametre.

### Eksempelkald · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer aktuel og maksimal drawdown samt enkelte faldsperioder med top-, bund- og genopretningsdato.

Resultatfelter (hvis relevant) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `range` | string Påkrævet | 1W, 1M, 3M, 6M og 1Y slutter nu; MTD og YTD starter ved måneden eller året; ALL dækker hele historien; CUSTOM har brug for start_date og end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valgfri | Bruges når scope = asset. |
| `currency` | string Valgfri | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `end_date` | string Valgfri | Sidste dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valgfri | Returnér også daglig drawdown. Standard er false. |
| `scope` | string Valgfri | Standard er net_worth. For asset skal du angive asset_id for en åben eller lukket position. For tag skal du angive tag_group_id. For at vælge et enkelt tag i den gruppe skal du også angive tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valgfri | Første dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valgfri | Bruges når scope = tag. Hent ID'et med list_tags. |
| `tag_id` | string Valgfri | Når scope = tag, angiv ID'et for et tag i gruppen eller udelad dette felt for at vælge hele gruppen. |

### Eksempelkald · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer valutakurser pr. USD og i basisvalutaen med kildeangivelse. Angiv en dato for at hente gemte historiske kurser.

Resultatfelter (hvis relevant) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `date` | string Valgfri | En tidligere dato; bruger valutakurserne fra dagens daglige registrering. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkald · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer FIRE-forudsætninger, afgrænsning, målbeløb, passiv indkomst og fremskridtsestimat.

Resultatfelter (hvis relevant) · `settings` · `counted_scope` · `counted` · `passive_income`

Ingen inputparametre.

### Eksempelkald · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer nettoformue, aktiver, gæld, antal poster og gevinst eller tab på positioner med registreret anskaffelsespris.

Resultatfelter (hvis relevant) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `currency` | string Valgfri | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |

### Eksempelkald · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer start- og slutværdi, værdiændring og investeringsafkast. Ved manglende historik kan felter være null. CUSTOM kræver begge datoer.

Resultatfelter (hvis relevant) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `range` | string Påkrævet | 1W, 1M, 3M, 6M og 1Y slutter nu; MTD og YTD starter ved måneden eller året; ALL dækker hele historien; CUSTOM har brug for start_date og end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valgfri | Bruges når scope = asset. |
| `currency` | string Valgfri | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `curve` | string Valgfri | value (standard) viser værdien af afgrænsningen; earnings viser akkumuleret gevinst og tab fra første dag, ligesom Afkast-grafen. value · earnings |
| `end_date` | string Valgfri | Sidste dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valgfri | Returner også hvert diagrampunkt. Standard er false. |
| `scope` | string Valgfri | Standard er net_worth. For asset skal du angive asset_id for en åben eller lukket position. For tag skal du angive tag_group_id. For at vælge et enkelt tag i den gruppe skal du også angive tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valgfri | Første dag i et CUSTOM-område. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valgfri | Bruges når scope = tag. Hent ID'et med list_tags. |
| `tag_id` | string Valgfri | Når scope = tag, angiv ID'et for et tag i gruppen eller udelad dette felt for at vælge hele gruppen. |

### Eksempelkald · tools/call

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

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer beholdninger, gæld, valutakurser, kurskilder og fuldstændighed for et enkelt snapshot.

Resultatfelter (hvis relevant) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `currency` | string Valgfri | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `date` | string Valgfri | En dato; den daglige registrering for denne dag bruges. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Valgfri | En rekord fra list_snapshot_records. |

### Eksempelkald · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer daterede værdier for nettoformue, aktiver og gæld samt antallet af kildedage. max_points begrænser antallet af returnerede datapunkter.

Resultatfelter (hvis relevant) · `currency` · `day_count` · `points`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `currency` | string Valgfri | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |
| `end_date` | string Valgfri | Sidste dag inklusive. Standard til i dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Valgfri | Standard er 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Valgfri | Første dag inklusive. Standard til den tidligste rekord. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkald · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer den samlede gældssaldo i rapporteringsvalutaen samt hver enkelt gældspost.

Resultatfelter (hvis relevant) · `currency` · `total` · `liabilities`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `currency` | string Valgfri | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |

### Eksempelkald · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Læsning · Agentadgang aktiveret, og appen låst op

Lister åbne positioner og kontantkonti med ID’er, oprindelig valuta, antal, værdier, anskaffelsespris, vægte og tags. Parametret currency styrer rapporteringsvalutaen.

Resultatfelter (hvis relevant) · `currency` · `as_of` · `positions`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `category` | string Valgfri | Kun stillinger i denne kategori. `custom` dækker kontanter, indskud og manuelt værdiansatte aktiver. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Valgfri | ISO-valutakode til at rapportere beløb i. Standard til brugerens basisvaluta. |

### Eksempelkald · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Læsning · Agentadgang aktiveret, og appen låst op

Lister daterede snapshot-ID’er og kilder til detailopslag eller sletning.

Resultatfelter (hvis relevant) · `currency` · `records`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `end_date` | string Valgfri | Sidste dag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfri | Standard er 100. maximum = 500 / minimum = 1 |
| `start_date` | string Valgfri | Første dag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkald · tools/call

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

Viser en forhåndsvisning af at skifte porteføljens rapporteringsvaluta.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `currency` | string Påkrævet | ISO 4217 valutakode, såsom USD eller CNY. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Viser en forhåndsvisning af ændringer i FIRE-forudsætningerne. Angiv årligt forbrug i basisvalutaen og satser som decimaltal.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `annual_contribution` | number | null Valgfri | Tilføjes hvert år i basisvalutaen; null er automatisk (det, der kom ind udefra i løbet af de sidste tolv måneder). minimum = 0 |
| `annual_spending` | number Valgfri | Årligt forbrug i basisvalutaen. exclusiveMinimum = 0 |
| `birth_year` | integer | null Valgfri | Med plan_to_age, planlæg til den alder; både null at planlægge efter tilbagetrækningssatsen alene. |
| `expected_return` | number Valgfri | Årligt afkast som en brøkdel, kun for fremskrivningen. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Valgfri | Tæl de næste 12 måneders udbytte som passiv indkomst. |
| `include_interest` | boolean Valgfri | Tæl de næste 12 måneders indskudsrente som passiv indkomst. |
| `plan_to_age` | integer | null Valgfri | Målalder for den økonomiske fremskrivning. Det skal overstige den nuværende alder. |
| `withdrawal_rate` | number Valgfri | Udbetalingsrate som decimaltal. Fireprocentsreglen svarer til 0.04. Vælg 0.03, 0.035, 0.04 eller en anden rate. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Relaterede guides

- [WorthTrail MCP-værktøjsreference](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
