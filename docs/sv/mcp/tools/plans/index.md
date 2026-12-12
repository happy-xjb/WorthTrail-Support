[HTML](https://worthtrail.app/sv/mcp/tools/plans/)

# Skulder, fasträntekonton och regelbundna planer

Skulder, fasträntekonton och regelbundna planer: behörigheter, parametrar, resultat och exempelanrop. Verifierad mot v1.4.69. Läs de [gemensamma reglerna för behörigheter, svar, fel och omförsök](https://worthtrail.app/sv/mcp/tools/#protocol).

## Verktyg på den här sidan

- [`add_liability`](https://worthtrail.app/sv/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/sv/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/sv/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/sv/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/sv/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/sv/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/sv/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/sv/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/sv/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/sv/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/sv/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/sv/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/sv/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/sv/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/sv/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/sv/mcp/tools/plans/#update_liability)

## `add_liability`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar skapande av en skuld med ingående saldo och valuta.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `balance` | number Obligatorisk | Skuldbelopp (0 är tillåtet för ett betalt kreditkort eller kredit). minimum = 0 |
| `currency` | string Obligatorisk | ISO valutakod. |
| `name` | string Obligatorisk | Namn på skuld. maxLength = 100 / minLength = 1 |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `notes` | string Valfri | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `tags` | object Valfri | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "add_liability",
  "arguments": {
    "name": "Loan",
    "currency": "USD",
    "balance": 10000
  }
}
````

## `delete_liability`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar permanent radering av en skuld, dess historik och automatiska amorteringsplan.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `liability_id` | string Obligatorisk | Från list_liabilities. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar skuldsaldot samt poster för amorteringar, ökningar och korrigeringar.

Resultatfält (i förekommande fall) · `liability` · `balance` · `state` · `transactions`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `liability_id` | string Obligatorisk | Från list_liabilities. |
| `limit` | integer Valfri | Standard är 50. maximum = 500 / minimum = 1 |

### Exempelanrop · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar sidindelade körningar av investerings- och amorteringsplaner.

Resultatfält (i förekommande fall) · `runs` · `next_offset`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `end_date` | string Valfri | Förfaller denna dag eller före. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valfri | Standard är 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfri | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `plan_id` | string Valfri | Endast den här planen gäller från list_recurring_plans. |
| `plan_kind` | string Valfri |  investment · repayment |
| `start_date` | string Valfri | Förfaller denna dag eller senare. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exempelanrop · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Läsning · Agentåtkomst aktiverad och appen upplåst

Listar investerings- och amorteringsplaner, valfritt inklusive avslutade planer.

Resultatfält (i förekommande fall) · `plans`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `include_ended` | boolean Valfri | Lista också avslutade planer. Standard är false. |

### Exempelanrop · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar sidindelade livscykelhändelser för ett fasträntekonto inklusive ränta och avveckling.

Resultatfält (i förekommande fall) · `events` · `next_offset`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Valfri | Endast denna insättnings händelser. |
| `limit` | integer Valfri | Standard är 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfri | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |

### Exempelanrop · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Läsning · Agentåtkomst aktiverad och appen upplåst

Listar fasträntekonton med kapitalbelopp, ränta, förfallodag och avvecklingsuppgifter.

Resultatfält (i förekommande fall) · `term_deposits`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `include_closed` | boolean Valfri | Lista även förfallna, uttagna och förnyade insättningar. Standard är false. |

### Exempelanrop · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar öppning av ett fasträntekonto. Ange löptid eller förfallodag och årsränta som decimaltal.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `annual_rate` | number Obligatorisk | Nominell årlig ränta som en bråkdel: 0.0215 är 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Obligatorisk | ISO valutakod. |
| `name` | string Obligatorisk | Produktnamn. maxLength = 100 / minLength = 1 |
| `principal` | number Obligatorisk |  exclusiveMinimum = 0 |
| `at_maturity` | string Valfri | Standardinställningen är confirm_manually: WorthTrail ber användaren att bekräfta beloppet. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Valfri | Valfritt kassakonto huvudmannen kommer från. |
| `institution` | string Valfri | Valfri bank eller leverantör. maxLength = 100 |
| `interest_destination` | string Valfri | Välj var räntebetalningen krediteras. För cash_account, ange payout_cash_account_id. Standard är add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Valfri | Standard är at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Valfri |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Valfri | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Valfri | Likvidkonto som får ränta och utbetalningen vid förfall. |
| `start_date` | string Valfri | YYYY-MM-DD; standard till idag. Kan inte vara i framtiden. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Valfri | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Valfri |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Valfri |  maximum = 600 / minimum = 1 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "open_term_deposit",
  "arguments": {
    "name": "Six-month deposit",
    "currency": "USD",
    "principal": 1000,
    "annual_rate": 0.02,
    "term_months": 6
  }
}
````

## `record_liability_increase`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar ökning av en befintlig skuld med ett positivt belopp.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `amount` | number Obligatorisk | Belopp som lagts till skulden. exclusiveMinimum = 0 |
| `liability_id` | string Obligatorisk | En aktiv skuld från list_liabilities. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "record_liability_increase",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 250
  }
}
````

## `record_liability_repayment`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en amortering, valfritt finansierad från ett likvidkonto.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `amount` | number Obligatorisk | Återbetalat belopp; inte mer än vad som är skyldigt. exclusiveMinimum = 0 |
| `liability_id` | string Obligatorisk | En aktiv skuld från list_liabilities. |
| `cash_account_id` | string Valfri | Valfritt kassakonto återbetalningen kommer från. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "record_liability_repayment",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200
  }
}
````

## `save_investment_plan`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en ny eller uppdaterad investeringsplan. Nya planer kräver innehav samt belopp eller antal.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `amount` | number Valfri | Pengar per köp, eller enheter med fixed_quantity. Krävs för en ny plan. exclusiveMinimum = 0 |
| `amount_mode` | string Valfri | Investera en fast summa pengar (standard) eller köp ett fast antal enheter. fixed_amount · fixed_quantity |
| `asset_id` | string Valfri | Positionen att köpa, från list_positions. Krävs för en ny plan. |
| `cash_account_id` | string Valfri | Valfritt likvidkonto i samma valuta som betalar; null tar bort det vid redigering. |
| `day_of_month` | integer Valfri | För månatlig; en kortare månad använder sin sista dag. Förinställer startdatumets dag. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valfri | Valfri sista dag, YYYY-MM-DD; null tar bort det vid redigering. |
| `fixed_price` | number Valfri | Köp till detta pris varje gång istället för marknadspriset. Krävs för manuellt värderade tillgångar. exclusiveMinimum = 0 |
| `frequency` | string Valfri | Krävs för en ny plan. daily · weekly · biweekly · monthly |
| `plan_id` | string Valfri | Valfri plan för redigering, från list_recurring_plans. |
| `start_date` | string Valfri | Första dagen, YYYY-MM-DD; idag eller senare. Standard till idag för en ny plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valfri | Lokal tid HH:mm. Standard är 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valfri | 1 är söndag … 7 är lördag, för varje vecka och varannan vecka. Förinställer startdatumets veckodag. maximum = 7 / minimum = 1 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "save_investment_plan",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "amount": 100,
    "frequency": "monthly"
  }
}
````

## `save_repayment_plan`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en ny eller uppdaterad amorteringsplan. Nya planer kräver skuld och belopp.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `allows_negative_cash` | boolean Valfri | Fortsätt betala när likvidkontot skulle gå under noll. Standard är false. |
| `amount` | number Valfri | Belopp som återbetalas varje gång. Krävs för en ny plan. exclusiveMinimum = 0 |
| `cash_account_id` | string Valfri | Valfritt likvidkonto i samma valuta som betalar; null tar bort det vid redigering. |
| `day_of_month` | integer Valfri | För månatlig; en kortare månad använder sin sista dag. Förinställer startdatumets dag. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valfri | Valfri sista dag, YYYY-MM-DD; null tar bort det vid redigering. |
| `frequency` | string Valfri | Krävs för en ny plan. daily · weekly · biweekly · monthly |
| `liability_id` | string Valfri | Från list_liabilities. Krävs för en ny plan. |
| `plan_id` | string Valfri | Valfri plan för redigering, från list_recurring_plans. |
| `start_date` | string Valfri | Första dagen, YYYY-MM-DD; idag eller senare. Standard till idag för en ny plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valfri | Lokal tid HH:mm. Standard är 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valfri | 1 är söndag … 7 är lördag, för varje vecka och varannan vecka. Förinställer startdatumets veckodag. maximum = 7 / minimum = 1 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "save_repayment_plan",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200,
    "frequency": "monthly"
  }
}
````

## `set_liability_balance`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en korrigering av det faktiskt skyldiga saldot.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `balance` | number Obligatorisk | Beloppet som var skyldigt det datumet. minimum = 0 |
| `liability_id` | string Obligatorisk | Från list_liabilities. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "set_liability_balance",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "balance": 8500
  }
}
````

## `set_plan_state`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar att pausa, återuppta eller avsluta en regelbunden plan.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `plan_id` | string Obligatorisk | Från list_recurring_plans. |
| `state` | string Obligatorisk |  paused · active · ended |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "set_plan_state",
  "arguments": {
    "plan_id": "00000000-0000-4000-8000-000000000007",
    "state": "paused"
  }
}
````

## `settle_term_deposit`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar förfall eller förtida uttag. Ett deluttag kräver kapitalbelopp.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Insättningen är asset_id, från list_term_deposits. |
| `kind` | string Obligatorisk |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Valfri | Valfritt likvidkonto i samma valuta som tar emot pengarna. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `fee` | number Valfri |  minimum = 0 |
| `interest` | number Valfri | Räntebelopp som betalas när terminsdepositionen regleras. minimum = 0 |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `penalty` | number Valfri | Straff för förtida uttag, om någon. minimum = 0 |
| `principal` | number Valfri | Rektor uttagen; förinställer allt. Krävs för partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "settle_term_deposit",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "kind": "partial_withdrawal",
    "principal": 100
  }
}
````

## `update_liability`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar redigering av namn, startdatum, anteckningar eller taggar för en skuld.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `liability_id` | string Obligatorisk | Från list_liabilities. |
| `name` | string Valfri | Nytt namn. maxLength = 100 / minLength = 1 |
| `notes` | string Valfri | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `start_date` | string Valfri | Starttid för ingående balans: ISO 8601 (lokal tid utan förskjutning), eller YYYY-MM-DD för kl. Uteslut för att behålla nuvarande start. Kan inte vara senare än nu, första efterföljande inträde eller någon automatisk återbetalningsplan startar. |
| `tags` | object Valfri | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Relaterade guider

- [WorthTrail MCP-verktygsreferens](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
