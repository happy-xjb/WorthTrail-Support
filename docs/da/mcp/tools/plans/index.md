[HTML](https://worthtrail.app/da/mcp/tools/plans/)

# Gæld, tidsindskud og faste planer

Gæld, tidsindskud og faste planer: tilladelser, parametre, resultater og eksempelkald. Verificeret mod v1.4.69. Læs de [fælles regler for tilladelser, svar, fejl og genforsøg](https://worthtrail.app/da/mcp/tools/#protocol).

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

Viser en forhåndsvisning af oprettelse af en gældspost med startsaldo og valuta.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `balance` | number Påkrævet | Skyldt beløb (0 er tilladt for et betalt kreditkort eller kreditlinje). minimum = 0 |
| `currency` | string Påkrævet | ISO valutakode. |
| `name` | string Påkrævet | Navn på gæld. maxLength = 100 / minLength = 1 |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `notes` | string Valgfri | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfri | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Viser en forhåndsvisning af permanent sletning af en gældspost, dens historik og tilhørende automatiske afdragsplan.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `liability_id` | string Påkrævet | Fra list_liabilities. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer gældssaldoen samt posteringer for afdrag, forhøjelser og korrektioner.

Resultatfelter (hvis relevant) · `liability` · `balance` · `state` · `transactions`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `liability_id` | string Påkrævet | Fra list_liabilities. |
| `limit` | integer Valgfri | Standard er 50. maximum = 500 / minimum = 1 |

### Eksempelkald · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer sideopdelte kørsler af investerings- og afdragsplaner.

Resultatfelter (hvis relevant) · `runs` · `next_offset`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `end_date` | string Valgfri | Forfalder denne dag eller før. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfri | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfri | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `plan_id` | string Valgfri | Kun denne plan kører fra list_recurring_plans. |
| `plan_kind` | string Valgfri |  investment · repayment |
| `start_date` | string Valgfri | Forfalder på eller efter denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkald · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Læsning · Agentadgang aktiveret, og appen låst op

Lister investerings- og afdragsplaner, valgfrit inklusive afsluttede planer.

Resultatfelter (hvis relevant) · `plans`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `include_ended` | boolean Valgfri | Angiv også afsluttede planer. Standard er false. |

### Eksempelkald · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer sideopdelte livscyklushændelser for et tidsindskud, inklusive renter og afregning.

Resultatfelter (hvis relevant) · `events` · `next_offset`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Valgfri | Kun denne indbetalings begivenheder. |
| `limit` | integer Valgfri | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfri | Rækker at springe over til næste side. Standard er 0. minimum = 0 |

### Eksempelkald · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Læsning · Agentadgang aktiveret, og appen låst op

Lister tidsindskud med hovedstol, rentesatser, udløb og afregningsdetaljer.

Resultatfelter (hvis relevant) · `term_deposits`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `include_closed` | boolean Valgfri | List også modnede, tilbagetrukne og fornyede indskud. Standard er false. |

### Eksempelkald · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af oprettelse af et tidsindskud. Angiv løbetid eller udløbsdato samt årlig rente som decimaltal.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `annual_rate` | number Påkrævet | Nominel årlig sats som brøk: 0.0215 er 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Påkrævet | ISO valutakode. |
| `name` | string Påkrævet | Produktnavn. maxLength = 100 / minLength = 1 |
| `principal` | number Påkrævet |  exclusiveMinimum = 0 |
| `at_maturity` | string Valgfri | Standard til confirm_manually: WorthTrail beder brugeren om at bekræfte beløbet. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Valgfri | Valgfri kassekonto hovedstolen kommer fra. |
| `institution` | string Valgfri | Valgfri bank eller udbyder. maxLength = 100 |
| `interest_destination` | string Valgfri | Vælg, hvor rentebetalingen krediteres. For cash_account skal du angive payout_cash_account_id. Standard er add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Valgfri | Standard er at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Valgfri |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Valgfri | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Valgfri | Kassekonto, der modtager renter og udbetalingen ved udløb. |
| `start_date` | string Valgfri | YYYY-MM-DD; standard til i dag. Kan ikke være i fremtiden. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Valgfri | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Valgfri |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Valgfri |  maximum = 600 / minimum = 1 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Viser en forhåndsvisning af forhøjelse af en eksisterende gældspost med et positivt beløb.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `amount` | number Påkrævet | Beløb tilføjet til gælden. exclusiveMinimum = 0 |
| `liability_id` | string Påkrævet | En aktiv gældspost fra list_liabilities. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Viser en forhåndsvisning af et afdrag, valgfrit trukket fra en kontantkonto.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `amount` | number Påkrævet | Beløb tilbagebetalt; ikke mere end man skylder. exclusiveMinimum = 0 |
| `liability_id` | string Påkrævet | En aktiv gældspost fra list_liabilities. |
| `cash_account_id` | string Valgfri | Valgfri kontantkonto tilbagebetalingen kommer ud af. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Viser en forhåndsvisning af en ny eller opdateret investeringsplan. Nye planer kræver beholdning samt beløb eller antal.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `amount` | number Valgfri | Penge pr. køb eller enheder med fixed_quantity. Påkrævet for en ny plan. exclusiveMinimum = 0 |
| `amount_mode` | string Valgfri | Invester et fast beløb (standard) eller køb et fast antal enheder. fixed_amount · fixed_quantity |
| `asset_id` | string Valgfri | Positionen til at købe, fra list_positions. Påkrævet for en ny plan. |
| `cash_account_id` | string Valgfri | Valgfri kontantkonto i samme valuta, der betaler; null fjerner det ved redigering. |
| `day_of_month` | integer Valgfri | For månedligt; en kortere måned bruger sin sidste dag. Som standard er startdatoens dag. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valgfri | Valgfri sidste dag, YYYY-MM-DD; null fjerner det ved redigering. |
| `fixed_price` | number Valgfri | Køb til denne pris hver gang i stedet for markedsprisen. Påkrævet for manuelt værdiansatte aktiver. exclusiveMinimum = 0 |
| `frequency` | string Valgfri | Påkrævet for en ny plan. daily · weekly · biweekly · monthly |
| `plan_id` | string Valgfri | Valgfri plan for redigering, fra list_recurring_plans. |
| `start_date` | string Valgfri | Første dag, YYYY-MM-DD; i dag eller senere. Standard til i dag for en ny plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valgfri | Lokal tid HH:mm. Standard er 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valgfri | 1 er søndag … 7 er lørdag, for ugentligt og hver anden uge. Som standard er startdatoens ugedag. maximum = 7 / minimum = 1 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Viser en forhåndsvisning af en ny eller opdateret afdragsplan. Nye planer kræver gældspost og beløb.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `allows_negative_cash` | boolean Valgfri | Fortsæt med at betale, når kontantkontoen ville gå under nul. Standard er false. |
| `amount` | number Valgfri | Beløb tilbagebetalt hver gang. Påkrævet for en ny plan. exclusiveMinimum = 0 |
| `cash_account_id` | string Valgfri | Valgfri kontantkonto i samme valuta, der betaler; null fjerner det ved redigering. |
| `day_of_month` | integer Valgfri | For månedligt; en kortere måned bruger sin sidste dag. Som standard er startdatoens dag. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valgfri | Valgfri sidste dag, YYYY-MM-DD; null fjerner det ved redigering. |
| `frequency` | string Valgfri | Påkrævet for en ny plan. daily · weekly · biweekly · monthly |
| `liability_id` | string Valgfri | Fra list_liabilities. Påkrævet for en ny plan. |
| `plan_id` | string Valgfri | Valgfri plan for redigering, fra list_recurring_plans. |
| `start_date` | string Valgfri | Første dag, YYYY-MM-DD; i dag eller senere. Standard til i dag for en ny plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valgfri | Lokal tid HH:mm. Standard er 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valgfri | 1 er søndag … 7 er lørdag, for ugentligt og hver anden uge. Som standard er startdatoens ugedag. maximum = 7 / minimum = 1 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Viser en forhåndsvisning af en korrektion til den faktisk skyldige saldo.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `balance` | number Påkrævet | Det skyldige beløb på den dato. minimum = 0 |
| `liability_id` | string Påkrævet | Fra list_liabilities. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Viser en forhåndsvisning af at sætte en fast plan på pause, genoptage den eller afslutte den.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `plan_id` | string Påkrævet | Fra list_recurring_plans. |
| `state` | string Påkrævet |  paused · active · ended |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Viser en forhåndsvisning af udløb eller førtidig hævning. Ved delvis hævning skal hovedstolen angives.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Indskuddet er asset_id, fra list_term_deposits. |
| `kind` | string Påkrævet |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Valgfri | Valgfri kontantkonto i samme valuta, som modtager pengene. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `fee` | number Valgfri |  minimum = 0 |
| `interest` | number Valgfri | Rentebeløb, der betales, når terminsindskuddet afregnes. minimum = 0 |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `penalty` | number Valgfri | Straf for tidlig tilbagetrækning, hvis nogen. minimum = 0 |
| `principal` | number Valgfri | Rektor udtaget; standard til det hele. Påkrævet til partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Viser en forhåndsvisning af redigering af navn, startdato, noter eller tags for en gældspost.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `liability_id` | string Påkrævet | Fra list_liabilities. |
| `name` | string Valgfri | Nyt navn. maxLength = 100 / minLength = 1 |
| `notes` | string Valgfri | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `start_date` | string Valgfri | Starttidspunkt for åbningsbalancen: ISO 8601 (lokal tid uden forskydning) eller YYYY-MM-DD for middag. Udelad for at beholde den aktuelle start. Kan ikke være senere end nu, den første efterfølgende indtastning eller enhver automatisk tilbagebetalingsplan starter. |
| `tags` | object Valgfri | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Relaterede guides

- [WorthTrail MCP-værktøjsreference](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
