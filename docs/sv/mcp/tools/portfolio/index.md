[HTML](https://worthtrail.app/sv/mcp/tools/portfolio/)

# Portfölj, avkastning och snapshots

Portfölj, avkastning och snapshots. Behörigheter, parametrar, resultat och exempel på anrop. Kontrollerat för v1.4.69. Läs om [behörigheter, svar, fel och nya försök](https://worthtrail.app/sv/mcp/tools/#protocol).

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: sparar dagens manuella ögonblicksbild, ersätter en tidigare manuell post för idag.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: radering av ögonblicksbild-ID:n. Det går inte att ångra. Automatisk historik kan fyllas på.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- |
| `snapshot_ids` | array[string] Obligatoriskt | Id från list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller medlemmarnas tillgångar och skulder, nettovärde och vikter för varje tagg i en grupp, inklusive omärkta poster.

Resultatfält (i tillämpliga fall) · `tag_group` · `total_assets` · `groups`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `tag_group_id` | string Obligatoriskt | Från list_tags. |
| `currency` | string Valfritt | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |

### Anropsexempel · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller daterade kvantiteter, priser, kostnad, värde och väntande utdelningar för en öppen, stängd eller raderad tillgång.

Resultatfält (i tillämpliga fall) · `asset_id` · `days` · `next_offset`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Från list_positions, list_closed_positions eller en ögonblicksbild. |
| `currency` | string Valfritt | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `end_date` | string Valfritt | Sista dagen, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valfritt | Standard är 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfritt | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `start_date` | string Valfritt | Första dagen, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Anropsexempel · tools/call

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

Läsning · aktivera agentåtkomst och lås upp appen

Listar kostnaden och marknadsvärdet för positioner med en registrerad inköpskostnad, deras realiserade och orealiserade vinster eller förluster samt vinster eller förluster från stängda positioner.

Resultatfält (i tillämpliga fall) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Valfritt | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |

### Anropsexempel · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller kalenderperioder med resultat, avkastning och slutvärde, eventuellt inklusive bidrag.

Resultatfält (i tillämpliga fall) · `period` · `scope` · `periods` · `next_offset`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- |
| `asset_id` | string Valfritt | Används när scope = asset. |
| `currency` | string Valfritt | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `end_date` | string Valfritt | Endast mens som börjar på eller före denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Valfritt | Ange också vad varje tillgång och skuld bidragit med. Upp till 400 perioder per samtal. |
| `limit` | integer Valfritt | Standard är 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfritt | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `period` | string Valfritt | Standardvärde: day. day · week · month · year |
| `scope` | string Valfritt | Standard är net_worth. För asset, ange asset_id för ett öppet eller stängt läge. För tag, ange tag_group_id. För att välja en enskild tagg i den gruppen, ange också tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valfritt | Endast mens som börjar på eller efter denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valfritt | Används när scope = tag. Hämta ID:t med list_tags. |
| `tag_id` | string Valfritt | När scope = tag, ange ID för en tagg i gruppen eller utelämna detta fält för att välja hela gruppen. |

### Anropsexempel · tools/call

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

Läsning · aktivera agentåtkomst och lås upp appen

Visar status för marknadspriser, de aktiverade marknadsdatakällorna, luckor i historiska data och framstegen med att fylla dessa luckor.

Resultatfält (i tillämpliga fall) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Detta verktyg tar inga indataparametrar.

### Anropsexempel · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Läsning · aktivera agentåtkomst och lås upp appen

Visar den aktuella och maximala nedgången och datumen för topp, dal och återhämtning för varje nedgång.

Resultatfält (i tillämpliga fall) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string Obligatoriskt | 1W, 1M, 3M, 6M och 1Y slutar nu; MTD och YTD börjar på månaden eller året; ALL täcker hela historien; CUSTOM behöver start_date och end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valfritt | Används när scope = asset. |
| `currency` | string Valfritt | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `end_date` | string Valfritt | Sista dagen i ett CUSTOM-intervall. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valfritt | Lämna också tillbaka utdraget för varje dag. Standard är false. |
| `scope` | string Valfritt | Standard är net_worth. För asset, ange asset_id för ett öppet eller stängt läge. För tag, ange tag_group_id. För att välja en enskild tagg i den gruppen, ange också tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valfritt | Första dagen i ett CUSTOM-intervall. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valfritt | Används när scope = tag. Hämta ID:t med list_tags. |
| `tag_id` | string Valfritt | När scope = tag, ange ID för en tagg i gruppen eller utelämna detta fält för att välja hela gruppen. |

### Anropsexempel · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Läsning · aktivera agentåtkomst och lås upp appen

Visar växelkurser mot den amerikanska dollarn och basvalutan och identifierar deras källa. Ange ett datum för att hämta lagrade historiska växelkurser.

Resultatfält (i tillämpliga fall) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string Valfritt | En förfluten dag; sina dagliga rekordkurser. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Anropsexempel · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller FIRE antaganden, omfattning, mål, passiv inkomst och framstegsuppskattningar.

Resultatfält (i tillämpliga fall) · `settings` · `counted_scope` · `counted` · `passive_income`

Detta verktyg tar inga indataparametrar.

### Anropsexempel · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Läsning · aktivera agentåtkomst och lås upp appen

Visar nettoförmögenhet, tillgångar, skulder, antal innehav och resultat för innehav med registrerat anskaffningsvärde.

Resultatfält (i tillämpliga fall) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- |
| `currency` | string Valfritt | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |

### Anropsexempel · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Läsning · aktivera agentåtkomst och lås upp appen

Visar start- och slutvärderingarna, värdeförändringen och investeringsavkastningen. Om historisk data är otillräcklig kan vissa fält vara null. För CUSTOM, ange båda datumen.

Resultatfält (i tillämpliga fall) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- |
| `range` | string Obligatoriskt | 1W, 1M, 3M, 6M och 1Y slutar nu; MTD och YTD börjar på månaden eller året; ALL täcker hela historien; CUSTOM behöver start_date och end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Valfritt | Används när scope = asset. |
| `currency` | string Valfritt | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `curve` | string Valfritt | Använd value (standard) för att plotta det totala värdet för de valda positionerna. Använd earnings för att rita ackumulerad vinst eller förlust sedan den första dagen. value · earnings |
| `end_date` | string Valfritt | Sista dagen i ett CUSTOM-intervall. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Valfritt | Returnera också varje diagrampunkt. Standard är false. |
| `scope` | string Valfritt | Standard är net_worth. För asset, ange asset_id för ett öppet eller stängt läge. För tag, ange tag_group_id. För att välja en enskild tagg i den gruppen, ange också tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Valfritt | Första dagen i ett CUSTOM-intervall. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Valfritt | Används när scope = tag. Hämta ID:t med list_tags. |
| `tag_id` | string Valfritt | När scope = tag, ange ID för en tagg i gruppen eller utelämna detta fält för att välja hela gruppen. |

### Anropsexempel · tools/call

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

Läsning · aktivera agentåtkomst och lås upp appen

Visar positioner, utestående skulder och växelkurser i den valda ögonblicksbilden, källorna till dess priser och om dess data är fullständiga.

Resultatfält (i tillämpliga fall) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Valfritt | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `date` | string Valfritt | En dag; dess dagliga rekord används. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Valfritt | Ett rekord från list_snapshot_records. |

### Anropsexempel · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller daterade nettoförmögenhet, tillgångar och skuldvärden och antalet källdagar. max_points kontrollerar provtagning.

Resultatfält (i tillämpliga fall) · `currency` · `day_count` · `points`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Valfritt | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |
| `end_date` | string Valfritt | Sista dagen, inklusive. Standard till idag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Valfritt | Standard är 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Valfritt | Första dagen, inklusive. Förinställer den tidigaste posten. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Anropsexempel · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller det totala skuldsaldot i rapporteringsvalutan och individuella skuldposter.

Resultatfält (i tillämpliga fall) · `currency` · `total` · `liabilities`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Valfritt | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |

### Anropsexempel · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Läsning · aktivera agentåtkomst och lås upp appen

Listar öppna investeringspositioner och kontantkonton med deras ID, ursprungliga valutor, kvantiteter, värderingar, kostnader, portföljvikter och taggar. Använd currency för att välja valuta för rapportering av belopp.

Resultatfält (i tillämpliga fall) · `currency` · `as_of` · `positions`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- |
| `category` | string Valfritt | Endast positioner i denna kategori. `custom` täcker kontanter, inlåning och manuellt värderade tillgångar. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Valfritt | ISO-valutakod att rapportera belopp i. Standardinställning till användarens basvaluta. |

### Anropsexempel · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller daterade postidentifierare och källor för ögonblicksbildsdetaljer eller radering.

Resultatfält (i tillämpliga fall) · `currency` · `records`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `end_date` | string Valfritt | Sista dagen, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valfritt | Standard är 100. maximum = 500 / minimum = 1 |
| `start_date` | string Valfritt | Första dagen, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Anropsexempel · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: byta portföljens rapporteringsvaluta.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Obligatoriskt | ISO 4217 valutakod, till exempel USD eller CNY. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: en ändring av FIRE antaganden. Använd årliga utgifter i basvaluta och kurser som bråkdelar.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `annual_contribution` | number | null Valfritt | Läggs till varje år, i basvalutan; null är automatiskt (det som har kommit in utifrån under de senaste tolv månaderna). minimum = 0 |
| `annual_spending` | number Valfritt | Årliga utgifter i basvalutan. exclusiveMinimum = 0 |
| `birth_year` | integer | null Valfritt | Med plan_to_age, planera till den åldern; både null att planera utifrån enbart uttagsfrekvensen. |
| `expected_return` | number Valfritt | Årlig avkastning som en bråkdel, endast för prognosen. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Valfritt | Räkna de kommande tolv månadernas utdelningar som passiv inkomst. |
| `include_interest` | boolean Valfritt | Räkna de kommande tolv månadernas löptidsränta som passiv inkomst. |
| `plan_to_age` | integer | null Valfritt | Målålder för den ekonomiska prognosen. Den måste överstiga den nuvarande åldern. |
| `withdrawal_rate` | number Valfritt | Uttagsandel som decimaltal. Fyrprocentsregeln motsvarar 0.04. Välj 0.03, 0.035, 0.04 eller en egen andel. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

- [Referens för MCP-verktyg](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik för portföljen och MCP](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
