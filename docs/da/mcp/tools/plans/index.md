[HTML](https://worthtrail.app/da/mcp/tools/plans/)

# Gæld, tidsindskud og faste planer

Gæld, tidsindskud og faste planer. Tilladelser, parametre, resultater og eksempler på kald. Kontrolleret for v1.4.69. Læs [reglerne for tilladelser, svar, fejl og nye forsøg](https://worthtrail.app/da/mcp/tools/#protocol).

## Værktøjer på denne side

- [`add_liability`](https://worthtrail.app/da/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/da/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/da/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/da/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/da/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/da/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/da/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/da/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/da/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/da/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/da/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/da/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/da/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/da/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/da/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/da/mcp/tools/plans/#update_liability)

## `add_liability`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: oprettelse af en forpligtelse ved åbningsbalance og valuta.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- |
| `balance` | number Påkrævet | Skyldt beløb (0 er tilladt for et betalt kreditkort eller kreditlinje). minimum = 0 |
| `currency` | string Påkrævet | ISO valutakode. |
| `name` | string Påkrævet | Ansvarsnavn. maxLength = 100 / minLength = 1 |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `notes` | string Valgfrit | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfrit | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: permanent sletning af en forpligtelse, dets transaktionshistorik og automatisk tilbagebetalingsplan.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Påkrævet | Fra list_liabilities. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder passivsaldoen og registreringer for tilbagebetalinger, forhøjelser og korrektioner.

Resultatfelter (hvis relevant) · `liability` · `balance` · `state` · `transactions`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `liability_id` | string Påkrævet | Fra list_liabilities. |
| `limit` | integer Valgfrit | Standard er 50. maximum = 500 / minimum = 1 |

### Eksempel på kald · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder sideordnede forekomster af investerings- og tilbagebetalingsplaner.

Resultatfelter (hvis relevant) · `runs` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `end_date` | string Valgfrit | Forfalder denne dag eller før. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfrit | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfrit | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `plan_id` | string Valgfrit | Kun denne plan kører fra list_recurring_plans. |
| `plan_kind` | string Valgfrit |  investment · repayment |
| `start_date` | string Valgfrit | Forfalder på eller efter denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kald · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder investerings- og tilbagebetalingsplaner, eventuelt inklusive afsluttede planer.

Resultatfelter (hvis relevant) · `plans`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `include_ended` | boolean Valgfrit | Angiv også afsluttede planer. Standard er false. |

### Eksempel på kald · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder sidede indbetalingslivscyklushændelser, herunder renter og afregning.

Resultatfelter (hvis relevant) · `events` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- |
| `asset_id` | string Valgfrit | Kun denne indbetalings begivenheder. |
| `limit` | integer Valgfrit | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfrit | Rækker at springe over til næste side. Standard er 0. minimum = 0 |

### Eksempel på kald · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder tidsindskud, hovedstol, satser, løbetid og afviklingsdetaljer.

Resultatfelter (hvis relevant) · `term_deposits`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- |
| `include_closed` | boolean Valgfrit | List også modnede, tilbagetrukne og fornyede indskud. Standard er false. |

### Eksempel på kald · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser en forhåndsvisning, før det registrerer følgende ændring: åbning af et tidsindskud. Angiv en løbetid eller en udløbsdato og en årlig sats.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- |
| `annual_rate` | number Påkrævet | Nominel årlig sats som brøk: 0.0215 er 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Påkrævet | ISO valutakode. |
| `name` | string Påkrævet | Produktnavn. maxLength = 100 / minLength = 1 |
| `principal` | number Påkrævet |  exclusiveMinimum = 0 |
| `at_maturity` | string Valgfrit | Standard til confirm_manually: WorthTrail beder brugeren om at bekræfte beløbet. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Valgfrit | Valgfri kassekonto hovedstolen kommer fra. |
| `institution` | string Valgfrit | Valgfri bank eller udbyder. maxLength = 100 |
| `interest_destination` | string Valgfrit | Vælg, hvor rentebetalingen krediteres. For cash_account skal du angive payout_cash_account_id. Standard er add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Valgfrit | Standard er at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Valgfrit |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Valgfrit | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Valgfrit | Kassekonto, der modtager renter og udbetalingen ved udløb. |
| `start_date` | string Valgfrit | YYYY-MM-DD; standard til i dag. Kan ikke være i fremtiden. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Valgfrit | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Valgfrit |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Valgfrit |  maximum = 600 / minimum = 1 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser en forhåndsvisning, før det registrerer følgende ændring: at øge en eksisterende forpligtelse med et positivt beløb.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Påkrævet | Beløb tilføjet til gælden. exclusiveMinimum = 0 |
| `liability_id` | string Påkrævet | Et aktivt ansvar, fra list_liabilities. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: en tilbagebetaling og valgfri finansiering fra en kontantkonto.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Påkrævet | Beløb tilbagebetalt; ikke mere end man skylder. exclusiveMinimum = 0 |
| `liability_id` | string Påkrævet | Et aktivt ansvar, fra list_liabilities. |
| `cash_account_id` | string Valgfrit | Valgfri kontantkonto tilbagebetalingen kommer ud af. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: en ny eller opdateret investeringsplan. Nye planer kræver investeringspositionen og et beløb eller en mængde.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Valgfrit | Penge pr. køb eller enheder med fixed_quantity. Påkrævet for en ny plan. exclusiveMinimum = 0 |
| `amount_mode` | string Valgfrit | Invester et fast beløb (standard) eller køb et fast antal enheder. fixed_amount · fixed_quantity |
| `asset_id` | string Valgfrit | Positionen til at købe, fra list_positions. Påkrævet for en ny plan. |
| `cash_account_id` | string Valgfrit | Valgfri kontantkonto i samme valuta, der betaler; null fjerner det ved redigering. |
| `day_of_month` | integer Valgfrit | For månedligt; en kortere måned bruger sin sidste dag. Som standard er startdatoens dag. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valgfrit | Valgfri sidste dag, YYYY-MM-DD; null fjerner det ved redigering. |
| `fixed_price` | number Valgfrit | Køb til denne pris hver gang i stedet for markedsprisen. Påkrævet for manuelt værdiansatte aktiver. exclusiveMinimum = 0 |
| `frequency` | string Valgfrit | Påkrævet for en ny plan. daily · weekly · biweekly · monthly |
| `plan_id` | string Valgfrit | Valgfri plan for redigering, fra list_recurring_plans. |
| `start_date` | string Valgfrit | Første dag, YYYY-MM-DD; i dag eller senere. Standard til i dag for en ny plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valgfrit | Lokal tid HH:mm. Standard er 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valgfrit | 1 er søndag … 7 er lørdag, for ugentligt og hver anden uge. Som standard er startdatoens ugedag. maximum = 7 / minimum = 1 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: en ny eller opdateret tilbagebetalingsplan. Nye planer kræver en forpligtelse og et beløb.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `allows_negative_cash` | boolean Valgfrit | Fortsæt med at betale, når kontantkontoen ville gå under nul. Standard er false. |
| `amount` | number Valgfrit | Beløb tilbagebetalt hver gang. Påkrævet for en ny plan. exclusiveMinimum = 0 |
| `cash_account_id` | string Valgfrit | Valgfri kontantkonto i samme valuta, der betaler; null fjerner det ved redigering. |
| `day_of_month` | integer Valgfrit | For månedligt; en kortere måned bruger sin sidste dag. Som standard er startdatoens dag. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valgfrit | Valgfri sidste dag, YYYY-MM-DD; null fjerner det ved redigering. |
| `frequency` | string Valgfrit | Påkrævet for en ny plan. daily · weekly · biweekly · monthly |
| `liability_id` | string Valgfrit | Fra list_liabilities. Påkrævet for en ny plan. |
| `plan_id` | string Valgfrit | Valgfri plan for redigering, fra list_recurring_plans. |
| `start_date` | string Valgfrit | Første dag, YYYY-MM-DD; i dag eller senere. Standard til i dag for en ny plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valgfrit | Lokal tid HH:mm. Standard er 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valgfrit | 1 er søndag … 7 er lørdag, for ugentligt og hver anden uge. Som standard er startdatoens ugedag. maximum = 7 / minimum = 1 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: en korrektion af den faktisk skyldte saldo.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `balance` | number Påkrævet | Det skyldige beløb på den dato. minimum = 0 |
| `liability_id` | string Påkrævet | Fra list_liabilities. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: pause, genoptagelse eller afslutning af en tilbagevendende plan.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `plan_id` | string Påkrævet | Fra list_recurring_plans. |
| `state` | string Påkrævet |  paused · active · ended |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: modenhed eller tidlig tilbagetrækning. For en delvis tilbagetrækning skal du angive, hvor meget hovedstol der skal trækkes.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | Indskuddet er asset_id, fra list_term_deposits. |
| `kind` | string Påkrævet |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Valgfrit | Valgfri kontantkonto i samme valuta, som modtager pengene. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `fee` | number Valgfrit |  minimum = 0 |
| `interest` | number Valgfrit | Rentebeløb, der betales, når terminsindskuddet afregnes. minimum = 0 |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `penalty` | number Valgfrit | Straf for tidlig tilbagetrækning, hvis nogen. minimum = 0 |
| `principal` | number Valgfrit | Rektor udtaget; standard til det hele. Påkrævet til partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Dette værktøj viser et eksempel, før det registrerer følgende ændring: redigering af en forpligtelses navn, startdato, noter eller tags.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Påkrævet | Fra list_liabilities. |
| `name` | string Valgfrit | Nyt navn. maxLength = 100 / minLength = 1 |
| `notes` | string Valgfrit | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `start_date` | string Valgfrit | Starttidspunkt for åbningsbalancen: ISO 8601 (lokal tid uden forskydning) eller YYYY-MM-DD for middag. Udelad for at beholde den aktuelle start. Kan ikke være senere end nu, den første efterfølgende indtastning eller enhver automatisk tilbagebetalingsplan starter. |
| `tags` | object Valgfrit | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Relaterede vejledninger

- [Oversigt over MCP-værktøjer](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik for porteføljen og MCP](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
