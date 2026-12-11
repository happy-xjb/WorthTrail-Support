[HTML](https://worthtrail.app/sv/mcp/tools/plans/)

# Skulder, fasträntekonton och återkommande planer

Skulder, fasträntekonton och återkommande planer. Behörigheter, parametrar, resultat och exempel på anrop. Kontrollerat för v1.4.69. Läs om [behörigheter, svar, fel och nya försök](https://worthtrail.app/sv/mcp/tools/#protocol).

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: skapa en skuld vid ingående balans och valuta.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- |
| `balance` | number Obligatoriskt | Skuldbelopp (0 är tillåtet för ett betalt kreditkort eller kredit). minimum = 0 |
| `currency` | string Obligatoriskt | ISO valutakod. |
| `name` | string Obligatoriskt | Ansvarsnamn. maxLength = 100 / minLength = 1 |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `notes` | string Valfritt | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `tags` | object Valfritt | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: permanent radering av en skuld, dess transaktionshistorik och automatisk återbetalningsplan.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Obligatoriskt | Från list_liabilities. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller skuldsaldo och register för återbetalningar, höjningar och korrigeringar.

Resultatfält (i tillämpliga fall) · `liability` · `balance` · `state` · `transactions`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `liability_id` | string Obligatoriskt | Från list_liabilities. |
| `limit` | integer Valfritt | Standard är 50. maximum = 500 / minimum = 1 |

### Anropsexempel · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller sökta förekomster av investerings- och återbetalningsplaner.

Resultatfält (i tillämpliga fall) · `runs` · `next_offset`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `end_date` | string Valfritt | Förfaller denna dag eller före. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valfritt | Standard är 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfritt | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `plan_id` | string Valfritt | Endast den här planen gäller från list_recurring_plans. |
| `plan_kind` | string Valfritt |  investment · repayment |
| `start_date` | string Valfritt | Förfaller denna dag eller senare. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Anropsexempel · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller investerings- och återbetalningsplaner, eventuellt inklusive avslutade planer.

Resultatfält (i tillämpliga fall) · `plans`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `include_ended` | boolean Valfritt | Lista också avslutade planer. Standard är false. |

### Anropsexempel · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller sökta insättningslivscykelhändelser inklusive ränta och avveckling.

Resultatfält (i tillämpliga fall) · `events` · `next_offset`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- |
| `asset_id` | string Valfritt | Endast denna insättnings händelser. |
| `limit` | integer Valfritt | Standard är 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfritt | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |

### Anropsexempel · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller tidsbundna insättningar, kapitalbelopp, räntor, löptid och avvecklingsdetaljer.

Resultatfält (i tillämpliga fall) · `term_deposits`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- |
| `include_closed` | boolean Valfritt | Lista även förfallna, uttagna och förnyade insättningar. Standard är false. |

### Anropsexempel · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: öppnar en tidsinsättning. Ange en löptid eller ett förfallodatum och en bråkdel av årstakten.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- |
| `annual_rate` | number Obligatoriskt | Nominell årlig ränta som en bråkdel: 0.0215 är 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Obligatoriskt | ISO valutakod. |
| `name` | string Obligatoriskt | Produktnamn. maxLength = 100 / minLength = 1 |
| `principal` | number Obligatoriskt |  exclusiveMinimum = 0 |
| `at_maturity` | string Valfritt | Standardinställningen är confirm_manually: WorthTrail ber användaren att bekräfta beloppet. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Valfritt | Valfritt kassakonto huvudmannen kommer från. |
| `institution` | string Valfritt | Valfri bank eller leverantör. maxLength = 100 |
| `interest_destination` | string Valfritt | Välj var räntebetalningen krediteras. För cash_account, ange payout_cash_account_id. Standard är add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Valfritt | Standard är at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Valfritt |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Valfritt | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Valfritt | Kontantkonto som får ränta och utbetalningen vid förfall. |
| `start_date` | string Valfritt | YYYY-MM-DD; standard till idag. Kan inte vara i framtiden. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Valfritt | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Valfritt |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Valfritt |  maximum = 600 / minimum = 1 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: att öka en befintlig skuld med ett positivt belopp.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoriskt | Belopp som lagts till skulden. exclusiveMinimum = 0 |
| `liability_id` | string Obligatoriskt | En aktiv skuld, från list_liabilities. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: en återbetalning och valfri finansiering från ett kontantkonto.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoriskt | Återbetalat belopp; inte mer än vad som är skyldigt. exclusiveMinimum = 0 |
| `liability_id` | string Obligatoriskt | En aktiv skuld, från list_liabilities. |
| `cash_account_id` | string Valfritt | Valfritt kassakonto återbetalningen kommer från. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: en ny eller uppdaterad investeringsplan. Nya planer kräver investeringspositionen och ett belopp eller kvantitet.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Valfritt | Pengar per köp, eller enheter med fixed_quantity. Krävs för en ny plan. exclusiveMinimum = 0 |
| `amount_mode` | string Valfritt | Investera en fast summa pengar (standard) eller köp ett fast antal enheter. fixed_amount · fixed_quantity |
| `asset_id` | string Valfritt | Positionen att köpa, från list_positions. Krävs för en ny plan. |
| `cash_account_id` | string Valfritt | Valfritt kontantkonto i samma valuta som betalar; null tar bort det vid redigering. |
| `day_of_month` | integer Valfritt | För månatlig; en kortare månad använder sin sista dag. Förinställer startdatumets dag. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valfritt | Valfri sista dag, YYYY-MM-DD; null tar bort det vid redigering. |
| `fixed_price` | number Valfritt | Köp till detta pris varje gång istället för marknadspriset. Krävs för manuellt värderade tillgångar. exclusiveMinimum = 0 |
| `frequency` | string Valfritt | Krävs för en ny plan. daily · weekly · biweekly · monthly |
| `plan_id` | string Valfritt | Valfri plan för redigering, från list_recurring_plans. |
| `start_date` | string Valfritt | Första dagen, YYYY-MM-DD; idag eller senare. Standard till idag för en ny plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valfritt | Lokal tid HH:mm. Standard är 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valfritt | 1 är söndag … 7 är lördag, för varje vecka och varannan vecka. Förinställer startdatumets veckodag. maximum = 7 / minimum = 1 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: en ny eller uppdaterad återbetalningsplan. Nya planer kräver en skuld och ett belopp.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `allows_negative_cash` | boolean Valfritt | Fortsätt betala när kontantkontot skulle gå under noll. Standard är false. |
| `amount` | number Valfritt | Belopp som återbetalas varje gång. Krävs för en ny plan. exclusiveMinimum = 0 |
| `cash_account_id` | string Valfritt | Valfritt kontantkonto i samma valuta som betalar; null tar bort det vid redigering. |
| `day_of_month` | integer Valfritt | För månatlig; en kortare månad använder sin sista dag. Förinställer startdatumets dag. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valfritt | Valfri sista dag, YYYY-MM-DD; null tar bort det vid redigering. |
| `frequency` | string Valfritt | Krävs för en ny plan. daily · weekly · biweekly · monthly |
| `liability_id` | string Valfritt | Från list_liabilities. Krävs för en ny plan. |
| `plan_id` | string Valfritt | Valfri plan för redigering, från list_recurring_plans. |
| `start_date` | string Valfritt | Första dagen, YYYY-MM-DD; idag eller senare. Standard till idag för en ny plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valfritt | Lokal tid HH:mm. Standard är 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valfritt | 1 är söndag … 7 är lördag, för varje vecka och varannan vecka. Förinställer startdatumets veckodag. maximum = 7 / minimum = 1 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: en korrigering av det faktiska skulden.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `balance` | number Obligatoriskt | Beloppet som var skyldigt det datumet. minimum = 0 |
| `liability_id` | string Obligatoriskt | Från list_liabilities. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: pausa, återuppta eller avsluta en återkommande plan.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `plan_id` | string Obligatoriskt | Från list_recurring_plans. |
| `state` | string Obligatoriskt |  paused · active · ended |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: löptid eller tidigt uttag. För ett partiellt uttag, ange hur mycket kapital som ska tas ut.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Insättningen är asset_id, från list_term_deposits. |
| `kind` | string Obligatoriskt |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Valfritt | Valfritt kontantkonto i samma valuta som tar emot pengarna. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `fee` | number Valfritt |  minimum = 0 |
| `interest` | number Valfritt | Räntebelopp som betalas när terminsdepositionen regleras. minimum = 0 |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `penalty` | number Valfritt | Straff för förtida uttag, om någon. minimum = 0 |
| `principal` | number Valfritt | Rektor uttagen; förinställer allt. Krävs för partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: redigera en skulds namn, startdatum, anteckningar eller taggar.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Obligatoriskt | Från list_liabilities. |
| `name` | string Valfritt | Nytt namn. maxLength = 100 / minLength = 1 |
| `notes` | string Valfritt | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `start_date` | string Valfritt | Starttid för ingående balans: ISO 8601 (lokal tid utan förskjutning), eller YYYY-MM-DD för kl. Uteslut för att behålla nuvarande start. Kan inte vara senare än nu, första efterföljande inträde eller någon automatisk återbetalningsplan startar. |
| `tags` | object Valfritt | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

- [Referens för MCP-verktyg](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik för portföljen och MCP](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
