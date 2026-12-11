[HTML](https://worthtrail.app/no/mcp/tools/plans/)

# Gjeld, fastrenteinnskudd og faste planer

Gjeld, fastrenteinnskudd og faste planer. Tillatelser, parametere, resultater og eksempler på kall. Kontrollert for v1.4.69. Les [reglene for tillatelser, svar, feil og nye forsøk](https://worthtrail.app/no/mcp/tools/#protocol).

## Verktøy på denne siden

- [`add_liability`](https://worthtrail.app/no/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/no/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/no/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/no/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/no/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/no/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/no/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/no/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/no/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/no/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/no/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/no/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/no/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/no/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/no/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/no/mcp/tools/plans/#update_liability)

## `add_liability`

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: opprettelse av en forpliktelse ved åpningsbalansen og valutaen.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- |
| `balance` | number Obligatorisk | Skyldt beløp (0 er tillatt for et betalt kredittkort eller kredittlinje). minimum = 0 |
| `currency` | string Obligatorisk | ISO valutakode. |
| `name` | string Obligatorisk | Ansvarsnavn. maxLength = 100 / minLength = 1 |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: permanent sletting av en forpliktelse, transaksjonshistorikk og automatisk tilbakebetalingsplan.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Obligatorisk | Fra list_liabilities. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder ansvarssaldoen og poster for tilbakebetalinger, økninger og korrigeringer.

Resultatfelt (som aktuelt) · `liability` · `balance` · `state` · `transactions`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `liability_id` | string Obligatorisk | Fra list_liabilities. |
| `limit` | integer Valgfritt | Standard er 50. maximum = 500 / minimum = 1 |

### Eksempel på kall · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder sidesøkte forekomster av investerings- og tilbakebetalingsplaner.

Resultatfelt (som aktuelt) · `runs` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `end_date` | string Valgfritt | Forfaller denne dagen eller før. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Valgfritt | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |
| `plan_id` | string Valgfritt | Bare denne planen kjører fra list_recurring_plans. |
| `plan_kind` | string Valgfritt |  investment · repayment |
| `start_date` | string Valgfritt | Forfaller denne dagen eller senere. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kall · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder investerings- og tilbakebetalingsplaner, eventuelt inkludert avsluttede planer.

Resultatfelt (som aktuelt) · `plans`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `include_ended` | boolean Valgfritt | Vis også avsluttede planer. Standard er false. |

### Eksempel på kall · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder sideordnede innskuddslivssyklushendelser inkludert renter og oppgjør.

Resultatfelt (som aktuelt) · `events` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- |
| `asset_id` | string Valgfritt | Bare dette innskuddets hendelser. |
| `limit` | integer Valgfritt | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |

### Eksempel på kall · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder termininnskudd, hovedstol, renter, forfall og oppgjørsdetaljer.

Resultatfelt (som aktuelt) · `term_deposits`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- |
| `include_closed` | boolean Valgfritt | Vis også modnede, trukket og fornyede innskudd. Standard er false. |

### Eksempel på kall · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: åpne et termininnskudd. Oppgi en termin eller forfallsdato og en årlig brøkdel.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- |
| `annual_rate` | number Obligatorisk | Nominell årlig rate som brøk: 0.0215 er 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Obligatorisk | ISO valutakode. |
| `name` | string Obligatorisk | Produktnavn. maxLength = 100 / minLength = 1 |
| `principal` | number Obligatorisk |  exclusiveMinimum = 0 |
| `at_maturity` | string Valgfritt | Standard er confirm_manually: WorthTrail ber brukeren bekrefte beløpet. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto hovedstolen kommer fra. |
| `institution` | string Valgfritt | Valgfri bank eller leverandør. maxLength = 100 |
| `interest_destination` | string Valgfritt | Velg hvor rentebetalingen skal krediteres. For cash_account, spesifiser payout_cash_account_id. Standard er add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Valgfritt | Standard er at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Valgfritt |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Valgfritt | Kontantkonto som mottar renter og utbetalingen ved forfall. |
| `start_date` | string Valgfritt | YYYY-MM-DD; standard til i dag. Kan ikke være i fremtiden. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Valgfritt |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Valgfritt |  maximum = 600 / minimum = 1 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: øke en eksisterende forpliktelse med et positivt beløp.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatorisk | Beløp lagt til gjelden. exclusiveMinimum = 0 |
| `liability_id` | string Obligatorisk | Et aktivt ansvar, fra list_liabilities. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: en tilbakebetaling og valgfri finansiering fra en kontantkonto.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatorisk | Beløp tilbakebetalt; ikke mer enn man skylder. exclusiveMinimum = 0 |
| `liability_id` | string Obligatorisk | Et aktivt ansvar, fra list_liabilities. |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto tilbakebetalingen kommer ut av. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: en ny eller oppdatert investeringsplan. Nye planer krever investeringsposisjonen og et beløp eller kvantum.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Valgfritt | Penger per kjøp, eller enheter med fixed_quantity. Nødvendig for en ny plan. exclusiveMinimum = 0 |
| `amount_mode` | string Valgfritt | Invester et fast beløp (standard) eller kjøp et fast antall enheter. fixed_amount · fixed_quantity |
| `asset_id` | string Valgfritt | Posisjonen til å kjøpe, fra list_positions. Nødvendig for en ny plan. |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som betaler; null fjerner den ved redigering. |
| `day_of_month` | integer Valgfritt | For månedlig; en kortere måned bruker sin siste dag. Standard til startdatoens dag. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valgfritt | Valgfri siste dag, YYYY-MM-DD; null fjerner den ved redigering. |
| `fixed_price` | number Valgfritt | Kjøp til denne prisen hver gang i stedet for markedsprisen. Påkrevd for manuelt verdsatte eiendeler. exclusiveMinimum = 0 |
| `frequency` | string Valgfritt | Nødvendig for en ny plan. daily · weekly · biweekly · monthly |
| `plan_id` | string Valgfritt | Valgfri plan for redigering, fra list_recurring_plans. |
| `start_date` | string Valgfritt | Første dag, YYYY-MM-DD; i dag eller senere. Standard til i dag for en ny plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valgfritt | Lokal tid HH:mm. Standard er 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valgfritt | 1 er søndag … 7 er lørdag, for ukentlig og annenhver uke. Standard til startdatoens ukedag. maximum = 7 / minimum = 1 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: en ny eller oppdatert nedbetalingsplan. Nye planer krever et ansvar og beløp.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `allows_negative_cash` | boolean Valgfritt | Fortsett å betale når kontantkontoen vil gå under null. Standard er false. |
| `amount` | number Valgfritt | Beløp tilbakebetalt hver gang. Nødvendig for en ny plan. exclusiveMinimum = 0 |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som betaler; null fjerner den ved redigering. |
| `day_of_month` | integer Valgfritt | For månedlig; en kortere måned bruker sin siste dag. Standard til startdatoens dag. maximum = 31 / minimum = 1 |
| `end_date` | string | null Valgfritt | Valgfri siste dag, YYYY-MM-DD; null fjerner den ved redigering. |
| `frequency` | string Valgfritt | Nødvendig for en ny plan. daily · weekly · biweekly · monthly |
| `liability_id` | string Valgfritt | Fra list_liabilities. Nødvendig for en ny plan. |
| `plan_id` | string Valgfritt | Valgfri plan for redigering, fra list_recurring_plans. |
| `start_date` | string Valgfritt | Første dag, YYYY-MM-DD; i dag eller senere. Standard til i dag for en ny plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Valgfritt | Lokal tid HH:mm. Standard er 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Valgfritt | 1 er søndag … 7 er lørdag, for ukentlig og annenhver uke. Standard til startdatoens ukedag. maximum = 7 / minimum = 1 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: en korreksjon av den faktiske skyldige saldoen.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `balance` | number Obligatorisk | Skyldbeløpet på den datoen. minimum = 0 |
| `liability_id` | string Obligatorisk | Fra list_liabilities. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: pause, gjenoppta eller avslutte en tilbakevendende plan.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `plan_id` | string Obligatorisk | Fra list_recurring_plans. |
| `state` | string Obligatorisk |  paused · active · ended |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: forfall eller tidlig tilbaketrekking. For et delvis uttak, spesifiser hvor mye hovedstol som skal trekkes.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | Innskuddet er asset_id, fra list_term_deposits. |
| `kind` | string Obligatorisk |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som mottar pengene. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `fee` | number Valgfritt |  minimum = 0 |
| `interest` | number Valgfritt | Rentebeløp som betales når termininnskuddet gjøres opp. minimum = 0 |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `penalty` | number Valgfritt | Eventuell straff for tidlig uttak. minimum = 0 |
| `principal` | number Valgfritt | Rektor tatt ut; standard til alt. Påkrevd for partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: redigering av et ansvars navn, startdato, notater eller tagger.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Obligatorisk | Fra list_liabilities. |
| `name` | string Valgfritt | Nytt navn. maxLength = 100 / minLength = 1 |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `start_date` | string Valgfritt | Starttidspunkt for åpningssaldo: ISO 8601 (lokal tid uten forskyvning), eller YYYY-MM-DD for middag. Utelat for å beholde gjeldende start. Kan ikke være senere enn nå, første påfølgende oppføring eller en eventuell automatisk tilbakebetalingsplan starter. |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Relaterte veiledninger

- [Oversikt over MCP-verktøy](https://worthtrail.app/no/mcp/tools/)
- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Versjonshistorikk for porteføljen og MCP](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
