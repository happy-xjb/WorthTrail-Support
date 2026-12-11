[HTML](https://worthtrail.app/sv/mcp/tools/income/)

# Utdelningar och avstämning av kontoutdrag

Utdelningar och avstämning av kontoutdrag. Behörigheter, parametrar, resultat och exempel på anrop. Kontrollerat för v1.4.69. Läs om [behörigheter, svar, fel och nya försök](https://worthtrail.app/sv/mcp/tools/#protocol).

## Verktyg på den här sidan

- [`get_dividend_forecast`](https://worthtrail.app/sv/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/sv/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/sv/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/sv/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/sv/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/sv/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/sv/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/sv/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/sv/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/sv/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/sv/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/sv/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller aviserade och beräknade utdelningar under de kommande tolv månaderna per månad, betalning och innehav.

Resultatfält (i tillämpliga fall) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Detta verktyg tar inga indataparametrar.

### Anropsexempel · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller inställningar för innehavsnivå och tagg-standardutdelningsbokning.

Resultatfält (i tillämpliga fall) · `basis_tag_group` · `defaults` · `holdings`

Detta verktyg tar inga indataparametrar.

### Anropsexempel · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller kvantiteter och kontanter vid utdragsavbrott och skillnader mot uppgivna förväntningar.

Resultatfält (i tillämpliga fall) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- |
| `date` | string Obligatoriskt | Uttalandets stängningsdag, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Valfritt | Begränsa kontanter till detta konto; utan en tagg, inkludera värdepapper som regleras genom den. |
| `expected_cash` | object Valfritt | Konto-ID till förväntat slutsaldo. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Valfritt | Tillgångs-ID till förväntade slutenheter. Utelämnade positioner lämnas ojämförda. additionalProperties = {"type": "number"} |
| `limit` | integer Valfritt | Standard är 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valfritt | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `start_date` | string Valfritt | Första dagen med stödjande reskontraposter, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Valfritt | Tagg från list_tags. |
| `time_zone` | string Valfritt | IANA tidszon, till exempel America/New_York. Förinställer portföljrapporteringens tidszon. |

### Anropsexempel · tools/call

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

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller utdelningshändelser från leverantörer och belopp per andel för innehav.

Resultatfält (i tillämpliga fall) · `holdings`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Valfritt | Endast denna tillgångs händelser. |

### Anropsexempel · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller sidställda utdelningsposter per ex-datum, inklusive belopp och bokningsstatus.

Resultatfält (i tillämpliga fall) · `records` · `next_offset`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- |
| `asset_id` | string Valfritt | Endast denna tillgångs utdelning. |
| `end_date` | string Valfritt | Ex-utdelning på eller före denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valfritt | Standard är 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfritt | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `start_date` | string Valfritt | Ex-utdelning på eller efter denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Valfritt |  pending · paid · ignored |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: uttalandekorrigeringar tillsammans. En stabil batch_id tillåter ett matchande nytt försök. Att återanvända det med olika argument misslyckas.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `batch_id` | string Obligatoriskt | Unikt, stabilt uttalande eller korrigerings-ID. |
| `cash_entries` | array[object] Valfritt | — |
| `cash_entries[].amount` | number Obligatoriskt | — |
| `cash_entries[].date` | string Obligatoriskt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `cash_entries[].cash_account_id` | string Valfritt | Kontantkonto för ny justering. |
| `cash_entries[].cash_entry_id` | string Valfritt | Befintlig manuell kontantjustering att redigera. |
| `cash_entries[].note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Valfritt | Unikt, stabilt ID för en ny justering. |
| `date` | string Valfritt | Utdragets gränsdag för kontantförhandsvisningen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Valfritt |  Argument för kontantutdelning från update_dividend_record, utan bekräftelse eller accept_provider_revision. |
| `dividends` | array[object] Valfritt | — |
| `dividends[].asset_id` | string Obligatoriskt | Öppen eller stängd hållning. |
| `dividends[].ex_dividend_date` | string Obligatoriskt | Ex-utdelningsdatum som framgår av uttalandet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Obligatoriskt |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Obligatoriskt | Betalningsdatum som visas på kontoutdraget. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Obligatoriskt | Unikt, stabilt utdelnings-ID. |
| `dividends[].withholding_amount` | number Obligatoriskt |  minimum = 0 |
| `dividends[].cash_account_id` | string Valfritt | Kontantkvittokonto. Utelämna endast för inkomst. |
| `dividends[].currency` | string Valfritt | Utdelningens valuta. Som standard används innehavets valuta. |
| `dividends[].eligible_quantity` | number Valfritt |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Valfritt | Befintliga manuella justeringar för brutto, innehållande och avgifter, i den ordningen. Utelämna noll ben. |
| `dividends[].fees` | number Valfritt |  minimum = 0 |
| `dividends[].kind` | string Valfritt |  regular · special |
| `dividends[].record_id` | string Valfritt | Befintlig leverantörspost att byta ut vid behov. |
| `expected_cash` | object Valfritt | Kontantkonto-ID till förväntat slutsaldo. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Valfritt | Ignorera oredigerade leverantörsposter vars ex-dag är efter stängningen. Gäller alla innehav om inte tag_id ges. |
| `tag_id` | string Valfritt | Begränsa berörda tillgångar och konton till denna tagg från list_tags. |
| `time_zone` | string Valfritt | Påstående IANA tidszon, till exempel America/New_York. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: en exakt utdelningsutdelning med bruttobelopp, innehållande och avgifter, eventuellt ersätter en matchad leverantörspost.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Öppen eller stängd hållning. |
| `ex_dividend_date` | string Obligatoriskt | Ex-utdelningsdatum som framgår av uttalandet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Obligatoriskt |  exclusiveMinimum = 0 |
| `payment_date` | string Obligatoriskt | Betalningsdatum som visas på kontoutdraget. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Obligatoriskt | Unikt, stabilt utdelnings-ID. |
| `withholding_amount` | number Obligatoriskt |  minimum = 0 |
| `cash_account_id` | string Valfritt | Kontantkvittokonto. Utelämna endast för inkomst. |
| `currency` | string Valfritt | Utdelningens valuta. Som standard används innehavets valuta. |
| `eligible_quantity` | number Valfritt |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Valfritt | Befintliga manuella justeringar för brutto, innehållande och avgifter, i den ordningen. Utelämna noll ben. |
| `fees` | number Valfritt |  minimum = 0 |
| `kind` | string Valfritt |  regular · special |
| `record_id` | string Valfritt | Befintlig leverantörspost att byta ut vid behov. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: välja tagggruppen som bestämmer utdelningsstandard.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tag_group_id` | string | null Obligatoriskt | Från list_tags; null för ingen. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: ignorera eller återställa en utdelningspost.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `ignored` | boolean Obligatoriskt | — |
| `record_id` | string Obligatoriskt | Från list_dividends. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: ändra standardutdelningsinställningar för en tagg eller otaggade innehav.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- |
| `default_id` | string Obligatoriskt | Använd ett tagg-ID från gruppen som bestämmer utdelningsinställningar, eller den bokstavliga untagged. Se get_dividend_settings. |
| `cash_accounts` | object Valfritt | Valutakod → kontantkonto-id i den valutan, eller null för att rensa den. Valutor som lämnas utanför behåller sina. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Valfritt |  cash · reinvested |
| `update_existing_records` | boolean Valfritt | Beräkna även om befintliga poster till tidigare kurs. Standard är false. |
| `withholding_rate` | number | null Valfritt | Källskattesats som en decimal. Använd null för ingen källskatt. maximum = 1 / minimum = 0 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: redigera en utdelnings datum, bokning eller belopp. Utdragsregister accepterar också exakt brutto, innehållande och avgifter.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `record_id` | string Obligatoriskt | Från list_dividends. |
| `accept_provider_revision` | boolean Valfritt | Ta datakällans nyare värden istället; passera inget annat. |
| `amount_per_unit` | number Valfritt | Utdelning per enhet före skatt, i postens valuta. minimum = 0 |
| `cash_account_id` | string | null Valfritt | Med kontanter: det kontantkonto som det betalas till, i postens valuta; null registrerar det endast som inkomst. Ett kvitto som skiljer sig från placeringspositionens inställning gäller endast för denna post. |
| `eligible_quantity` | number Valfritt | Enheter som kvalificerade sig på ex-utdelningsdagen. minimum = 0 |
| `fees` | number Valfritt | Exakta avgifter på en utdelning. minimum = 0 |
| `gross_amount` | number Valfritt | Total bruttoutdelning före avdrag, precis som framgår av mäklaruppgiften. exclusiveMinimum = 0 |
| `payment_date` | string Valfritt | Betalningsdagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Valfritt |  cash · reinvested |
| `reinvested_quantity` | number | null Valfritt | För reinvested, ange hur många enheter som köptes med utdelningen. Använd null för att beräkna kvantiteten från slutkursen på betalningsdagen. exclusiveMinimum = 0 |
| `withholding_amount` | number Valfritt | Exakt belopp för innehållen skatt på utdelningen, som framgår av mäklarutdraget. minimum = 0 |
| `withholding_rate` | number Valfritt | Källskattesats som decimal, t.ex. 0.1 för 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: ändra utdelningsbehandling eller innehållande för en investeringsposition.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Ett innehav med utdelning, från get_dividend_settings. |
| `cash_account_id` | string | null Valfritt | Med kontanter: kontot i placeringspositionens valuta; null registrerar endast utdelningar som inkomst. |
| `receipt_method` | string Valfritt |  cash · reinvested |
| `update_existing_records` | boolean Valfritt | Beräkna även om befintliga poster till tidigare kurs. Standardinställningen är false (endast framtida utdelningar). |
| `withholding_rate` | number | null Valfritt | Källskattesats som en decimal. Använd null för ingen källskatt. maximum = 1 / minimum = 0 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Relaterade guider

- [Referens för MCP-verktyg](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik för portföljen och MCP](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
