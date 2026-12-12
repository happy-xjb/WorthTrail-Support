[HTML](https://worthtrail.app/sv/mcp/tools/portfolio/)

# Portfölj, utveckling och snapshots

Portfölj, utveckling och snapshots: behörigheter, parametrar, resultat och exempelanrop. Verifierad mot v1.4.69. Läs de [gemensamma reglerna för behörigheter, svar, fel och omförsök](https://worthtrail.app/sv/mcp/tools/#protocol).

## Verktyg på den här sidan

- [`create_snapshot`](https://worthtrail.app/sv/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/sv/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/sv/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/sv/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/sv/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/sv/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/sv/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar att spara dagens manuella snapshot och ersätta en eventuell tidigare manuell snapshot från i dag.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar radering av snapshots via ID. Kan inte ångras; automatisk historik kan byggas upp på nytt.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `snapshot_ids` | array[string] Obligatorisk | Id från list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar tillgångar, skulder, nettovärde och vikter för varje tagg i en grupp, inklusive omärkta poster.

Resultatfält (i förekommande fall) · `tag_group` · `total_assets` · `groups`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `tag_group_id` | string Obligatorisk | Från list_tags. |
| `currency` | string Valfri | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |

### Exempelanrop · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar daterade antal, kurser, anskaffningsvärde, värde och kommande utdelningar för en öppen, stängd eller raderad tillgång.

Resultatfält (i förekommande fall) · `asset_id` · `days` · `next_offset`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Från list_positions, list_closed_positions eller en snapshot. |
| `currency` | string Valfri | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `end_date` | string Valfri | Sista dagen, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valfri | Standard är 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfri | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `start_date` | string Valfri | Första dagen, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exempelanrop · tools/call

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

Läsning · Agentåtkomst aktiverad och appen upplåst

Listar innehav med registrerat anskaffningsvärde, anskaffningskostnad, marknadsvärde, realiserat och orealiserat resultat samt vinster från stängda positioner.

Resultatfält (i förekommande fall) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `currency` | string Valfri | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |

### Exempelanrop · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar kalenderperioder med resultat, avkastning och slutvärde, valfritt med bidrag från varje tillgång och skuld.

Resultatfält (i förekommande fall) · `period` · `scope` · `periods` · `next_offset`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Valfri | Används när scope = asset. |
| `currency` | string Valfri | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `end_date` | string Valfri | Endast mens som börjar på eller före denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Valfri | Ange också vad varje tillgång och skuld bidragit med. Upp till 400 perioder per samtal. |
| `limit` | integer Valfri | Standard är 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfri | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `period` | string Valfri | Standardvärde: day. day · week · month · year |
| `scope` | string Valfri | Standard är net_worth. För asset, ange asset_id för ett öppet eller stängt läge. För tag, ange tag_group_id. För att välja en enskild tagg i den gruppen, ange också tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valfri | Endast mens som börjar på eller efter denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valfri | Används när scope = tag. Hämta ID:t med list_tags. |
| `tag_id` | string Valfri | När scope = tag, ange ID för en tagg i gruppen eller utelämna detta fält för att välja hela gruppen. |

### Exempelanrop · tools/call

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

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar kursstatus, aktiverade datakällor, historikluckor och förlopp för efterfyllnad.

Resultatfält (i förekommande fall) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Inga indataparametrar.

### Exempelanrop · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar aktuell och maximal drawdown samt nedgångsperioder med topp-, dal- och återhämtningsdatum.

Resultatfält (i förekommande fall) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `range` | string Obligatorisk | 1W, 1M, 3M, 6M och 1Y slutar nu; MTD och YTD börjar på månaden eller året; ALL täcker hela historien; CUSTOM behöver start_date och end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valfri | Används när scope = asset. |
| `currency` | string Valfri | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `end_date` | string Valfri | Sista dagen i ett CUSTOM-intervall. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valfri | Returnera även daglig drawdown. Standard är false. |
| `scope` | string Valfri | Standard är net_worth. För asset, ange asset_id för ett öppet eller stängt läge. För tag, ange tag_group_id. För att välja en enskild tagg i den gruppen, ange också tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valfri | Första dagen i ett CUSTOM-intervall. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valfri | Används när scope = tag. Hämta ID:t med list_tags. |
| `tag_id` | string Valfri | När scope = tag, ange ID för en tagg i gruppen eller utelämna detta fält för att välja hela gruppen. |

### Exempelanrop · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar växelkurser per USD och i basvalutan med källinformation. Ange ett datum för lagrade historiska kurser.

Resultatfält (i förekommande fall) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `date` | string Valfri | Ett tidigare datum; använder valutakurserna från den dagliga posten för den dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exempelanrop · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar FIRE-antaganden, urval, målbelopp, passiv inkomst och framstegsuppskattningar.

Resultatfält (i förekommande fall) · `settings` · `counted_scope` · `counted` · `passive_income`

Inga indataparametrar.

### Exempelanrop · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar nettoförmögenhet, tillgångar, skulder, antal poster och resultat för innehav med registrerat anskaffningsvärde.

Resultatfält (i förekommande fall) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `currency` | string Valfri | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |

### Exempelanrop · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar start- och slutvärde, värdeförändring och investeringsavkastning. Vid otillräcklig historik kan fält vara null. CUSTOM kräver båda datumen.

Resultatfält (i förekommande fall) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `range` | string Obligatorisk | 1W, 1M, 3M, 6M och 1Y slutar nu; MTD och YTD börjar på månaden eller året; ALL täcker hela historien; CUSTOM behöver start_date och end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valfri | Används när scope = asset. |
| `currency` | string Valfri | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `curve` | string Valfri | value (standard) visar värdet för urvalet; earnings visar ackumulerad vinst och förlust från första dagen, precis som i Resultatgrafen. value · earnings |
| `end_date` | string Valfri | Sista dagen i ett CUSTOM-intervall. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valfri | Returnera också varje diagrampunkt. Standard är false. |
| `scope` | string Valfri | Standard är net_worth. För asset, ange asset_id för ett öppet eller stängt läge. För tag, ange tag_group_id. För att välja en enskild tagg i den gruppen, ange också tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valfri | Första dagen i ett CUSTOM-intervall. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valfri | Används när scope = tag. Hämta ID:t med list_tags. |
| `tag_id` | string Valfri | När scope = tag, ange ID för en tagg i gruppen eller utelämna detta fält för att välja hela gruppen. |

### Exempelanrop · tools/call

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

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar innehav, skulder, växelkurser, priskällor och fullständighet för en enskild snapshot.

Resultatfält (i förekommande fall) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `currency` | string Valfri | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `date` | string Valfri | Ett datum; den dagliga posten för den dagen används. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Valfri | Ett rekord från list_snapshot_records. |

### Exempelanrop · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar daterade värden för nettoförmögenhet, tillgångar och skulder samt antal källdagar. max_points begränsar antalet returnerade datapunkter.

Resultatfält (i förekommande fall) · `currency` · `day_count` · `points`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `currency` | string Valfri | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `end_date` | string Valfri | Sista dagen, inklusive. Standard till idag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Valfri | Standard är 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Valfri | Första dagen, inklusive. Förinställer den tidigaste posten. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exempelanrop · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar totalt skuldsaldo i rapportvalutan samt varje enskild skuldpost.

Resultatfält (i förekommande fall) · `currency` · `total` · `liabilities`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `currency` | string Valfri | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |

### Exempelanrop · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Läsning · Agentåtkomst aktiverad och appen upplåst

Listar öppna innehav och likvidkonton med ID:n, ursprungsvaluta, antal, värden, anskaffningsvärde, vikter och taggar. Parametern currency styr rapportvalutan.

Resultatfält (i förekommande fall) · `currency` · `as_of` · `positions`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `category` | string Valfri | Endast positioner i denna kategori. `custom` täcker kontanter, inlåning och manuellt värderade tillgångar. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Valfri | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |

### Exempelanrop · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Läsning · Agentåtkomst aktiverad och appen upplåst

Listar daterade snapshot-ID:n och källor för detaljvisning eller radering.

Resultatfält (i förekommande fall) · `currency` · `records`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `end_date` | string Valfri | Sista dagen, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valfri | Standard är 100. maximum = 500 / minimum = 1 |
| `start_date` | string Valfri | Första dagen, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exempelanrop · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar byte av portföljens rapportvaluta.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `currency` | string Obligatorisk | ISO 4217 valutakod, till exempel USD eller CNY. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar ändringar i FIRE-antagandena. Ange årliga utgifter i basvalutan och procentsatser som decimaltal.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `annual_contribution` | number | null Valfri | Läggs till varje år, i basvalutan; null är automatiskt (det som har kommit in utifrån under de senaste tolv månaderna). minimum = 0 |
| `annual_spending` | number Valfri | Årliga utgifter i basvalutan. exclusiveMinimum = 0 |
| `birth_year` | integer | null Valfri | Med plan_to_age, planera till den åldern; både null att planera utifrån enbart uttagsfrekvensen. |
| `expected_return` | number Valfri | Årlig avkastning som en bråkdel, endast för prognosen. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Valfri | Räkna de kommande tolv månadernas utdelningar som passiv inkomst. |
| `include_interest` | boolean Valfri | Räkna de kommande tolv månadernas löptidsränta som passiv inkomst. |
| `plan_to_age` | integer | null Valfri | Målålder för den ekonomiska prognosen. Den måste överstiga den nuvarande åldern. |
| `withdrawal_rate` | number Valfri | Uttagsandel som decimaltal. Fyrprocentsregeln motsvarar 0.04. Välj 0.03, 0.035, 0.04 eller en egen andel. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Relaterade guider

- [WorthTrail MCP-verktygsreferens](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
