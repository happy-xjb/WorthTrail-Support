[HTML](https://worthtrail.app/sv/mcp/tools/income/)

# Utdelningar och utdragsavstämning

Utdelningar och utdragsavstämning: behörigheter, parametrar, resultat och exempelanrop. Verifierad mot v1.4.69. Läs de [gemensamma reglerna för behörigheter, svar, fel och omförsök](https://worthtrail.app/sv/mcp/tools/#protocol).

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

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar annonserade och uppskattade utdelningar kommande tolv månader per månad, utbetalning och innehav.

Resultatfält (i förekommande fall) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Inga indataparametrar.

### Exempelanrop · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar utdelningsinställningar på innehavsnivå och som standard för taggar.

Resultatfält (i förekommande fall) · `basis_tag_group` · `defaults` · `holdings`

Inga indataparametrar.

### Exempelanrop · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar antal och likvidsaldo vid utdragets brytdatum samt avvikelser mot angivna förväntningar.

Resultatfält (i förekommande fall) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `date` | string Obligatorisk | Uttalandets stängningsdag, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Valfri | Begränsa kontanter till detta konto; utan en tagg, inkludera värdepapper som regleras genom den. |
| `expected_cash` | object Valfri | Konto-ID till förväntat slutsaldo. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Valfri | Tillgångs-ID till förväntade slutenheter. Utelämnade positioner lämnas ojämförda. additionalProperties = {"type": "number"} |
| `limit` | integer Valfri | Standard är 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Valfri | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `start_date` | string Valfri | Första dagen med stödjande reskontraposter, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Valfri | Tagg från list_tags. |
| `time_zone` | string Valfri | IANA tidszon, till exempel America/New_York. Förinställer portföljrapporteringens tidszon. |

### Exempelanrop · tools/call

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

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar utdelningshändelser från dataleverantörer och belopp per andel.

Resultatfält (i förekommande fall) · `holdings`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Valfri | Endast denna tillgångs händelser. |

### Exempelanrop · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar sidindelade utdelningsposter efter ex-datum med belopp och bokföringsstatus.

Resultatfält (i förekommande fall) · `records` · `next_offset`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Valfri | Endast denna tillgångs utdelning. |
| `end_date` | string Valfri | Ex-utdelning på eller före denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valfri | Standard är 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfri | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `start_date` | string Valfri | Ex-utdelning på eller efter denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Valfri |  pending · paid · ignored |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar samlade korrigeringar från ett utdrag. Ett stabilt batch_id tillåter identiskt omförsök; återanvändning med andra parametrar misslyckas.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `batch_id` | string Obligatorisk | Unikt, stabilt uttalande eller korrigerings-ID. |
| `cash_entries` | array[object] Valfri | — |
| `cash_entries[].amount` | number Obligatorisk | — |
| `cash_entries[].date` | string Obligatorisk | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `cash_entries[].cash_account_id` | string Valfri | Likvidkonto för ny justering. |
| `cash_entries[].cash_entry_id` | string Valfri | Befintlig manuell kontantjustering att redigera. |
| `cash_entries[].note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Valfri | Unikt, stabilt ID för en ny justering. |
| `date` | string Valfri | Utdragets gränsdag för kontantförhandsvisningen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Valfri |  Argument för kontantutdelning från update_dividend_record, utan bekräftelse eller accept_provider_revision. |
| `dividends` | array[object] Valfri | — |
| `dividends[].asset_id` | string Obligatorisk | Öppen eller stängd hållning. |
| `dividends[].ex_dividend_date` | string Obligatorisk | Ex-utdelningsdatum som framgår av uttalandet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Obligatorisk |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Obligatorisk | Betalningsdatum som visas på kontoutdraget. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Obligatorisk | Unikt, stabilt utdelnings-ID. |
| `dividends[].withholding_amount` | number Obligatorisk |  minimum = 0 |
| `dividends[].cash_account_id` | string Valfri | Kontantkvittokonto. Utelämna endast för inkomst. |
| `dividends[].currency` | string Valfri | Utdelningsvaluta. Standard är innehavets valuta. |
| `dividends[].eligible_quantity` | number Valfri |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Valfri | Befintliga manuella justeringar för bruttobelopp, källskatt och avgifter i denna ordning. Utelämna poster med värdet noll. |
| `dividends[].fees` | number Valfri |  minimum = 0 |
| `dividends[].kind` | string Valfri |  regular · special |
| `dividends[].record_id` | string Valfri | Befintlig leverantörspost att byta ut vid behov. |
| `expected_cash` | object Valfri | Likvidkonto-ID till förväntat slutsaldo. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Valfri | Ignorera oredigerade leverantörsposter vars ex-dag är efter stängningen. Gäller alla innehav om inte tag_id ges. |
| `tag_id` | string Valfri | Begränsa berörda tillgångar och konton till denna tagg från list_tags. |
| `time_zone` | string Valfri | Påstående IANA tidszon, till exempel America/New_York. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en exakt utdragsutdelning med bruttobelopp, källskatt och avgifter som valfritt ersätter en leverantörspost.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Öppen eller stängd hållning. |
| `ex_dividend_date` | string Obligatorisk | Ex-utdelningsdatum som framgår av uttalandet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Obligatorisk |  exclusiveMinimum = 0 |
| `payment_date` | string Obligatorisk | Betalningsdatum som visas på kontoutdraget. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Obligatorisk | Unikt, stabilt utdelnings-ID. |
| `withholding_amount` | number Obligatorisk |  minimum = 0 |
| `cash_account_id` | string Valfri | Kontantkvittokonto. Utelämna endast för inkomst. |
| `currency` | string Valfri | Utdelningsvaluta. Standard är innehavets valuta. |
| `eligible_quantity` | number Valfri |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Valfri | Befintliga manuella justeringar för bruttobelopp, källskatt och avgifter i denna ordning. Utelämna poster med värdet noll. |
| `fees` | number Valfri |  minimum = 0 |
| `kind` | string Valfri |  regular · special |
| `record_id` | string Valfri | Befintlig leverantörspost att byta ut vid behov. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar val av den taggrupp som styr standardinställningar för utdelning.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `tag_group_id` | string | null Obligatorisk | Från list_tags; null för ingen. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar att ignorera eller återställa en utdelningspost.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `ignored` | boolean Obligatorisk | — |
| `record_id` | string Obligatorisk | Från list_dividends. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar ändring av standardinställningar för utdelning för en tagg eller omärkta innehav.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `default_id` | string Obligatorisk | Använd ett tagg-ID från gruppen som bestämmer utdelningsinställningar, eller den bokstavliga untagged. Se get_dividend_settings. |
| `cash_accounts` | object Valfri | Valutakod → likvidkonto-id i den valutan, eller null för att rensa den. Valutor som lämnas utanför behåller sina. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Valfri |  cash · reinvested |
| `update_existing_records` | boolean Valfri | Beräkna även om befintliga poster till tidigare kurs. Standard är false. |
| `withholding_rate` | number | null Valfri | Källskattesats som en decimal. Använd null för ingen källskatt. maximum = 1 / minimum = 0 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar redigering av datum, bokföring eller belopp för en utdelning. Utdragsposter tar även emot exakt brutto, skatt och avgifter.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `record_id` | string Obligatorisk | Från list_dividends. |
| `accept_provider_revision` | boolean Valfri | Ta datakällans nyare värden istället; passera inget annat. |
| `amount_per_unit` | number Valfri | Utdelning per enhet före skatt, i postens valuta. minimum = 0 |
| `cash_account_id` | string | null Valfri | Med kontanter: det likvidkonto som det betalas till, i postens valuta; null registrerar det endast som inkomst. Ett kvitto som skiljer sig från placeringspositionens inställning gäller endast för denna post. |
| `eligible_quantity` | number Valfri | Enheter som kvalificerade sig på ex-utdelningsdagen. minimum = 0 |
| `fees` | number Valfri | Exakta avgifter på en utdelning. minimum = 0 |
| `gross_amount` | number Valfri | Total bruttoutdelning före avdrag, precis som framgår av mäklaruppgiften. exclusiveMinimum = 0 |
| `payment_date` | string Valfri | Betalningsdagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Valfri |  cash · reinvested |
| `reinvested_quantity` | number | null Valfri | För reinvested, ange hur många enheter som köptes med utdelningen. Använd null för att beräkna kvantiteten från slutkursen på betalningsdagen. exclusiveMinimum = 0 |
| `withholding_amount` | number Valfri | Exakt belopp för innehållen skatt på utdelningen, som framgår av mäklarutdraget. minimum = 0 |
| `withholding_rate` | number Valfri | Källskattesats som decimal, t.ex. 0.1 för 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar ändring av utdelningshantering eller källskatt för ett innehav.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Ett innehav med utdelning, från get_dividend_settings. |
| `cash_account_id` | string | null Valfri | Med kontanter: kontot i placeringspositionens valuta; null registrerar endast utdelningar som inkomst. |
| `receipt_method` | string Valfri |  cash · reinvested |
| `update_existing_records` | boolean Valfri | Beräkna även om befintliga poster till tidigare kurs. Standardinställningen är false (endast framtida utdelningar). |
| `withholding_rate` | number | null Valfri | Källskattesats som en decimal. Använd null för ingen källskatt. maximum = 1 / minimum = 0 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

- [WorthTrail MCP-verktygsreferens](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
