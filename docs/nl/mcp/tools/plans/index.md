[HTML](https://worthtrail.app/nl/mcp/tools/plans/)

# Schulden, termijndeposito’s en periodieke plannen

Schulden, termijndeposito’s en periodieke plannen. Machtigingen, invoerparameters, resultaten en voorbeeldaanroepen. Gecontroleerd voor v1.4.69. Lees de [regels voor machtigingen, antwoorden, fouten en herhaalde verzoeken](https://worthtrail.app/nl/mcp/tools/#protocol).

## Tools op deze pagina

- [`add_liability`](https://worthtrail.app/nl/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/nl/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/nl/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/nl/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/nl/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/nl/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/nl/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/nl/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/nl/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/nl/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/nl/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/nl/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/nl/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/nl/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/nl/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/nl/mcp/tools/plans/#update_liability)

## `add_liability`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het creëren van een verplichting op basis van het openingssaldo en de valuta ervan.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `balance` | number Vereist | Verschuldigd bedrag (0 is toegestaan voor een afbetaalde creditcard of kredietlijn). minimum = 0 |
| `currency` | string Vereist | ISO-valutacode. |
| `name` | string Vereist | Naam van aansprakelijkheid. maxLength = 100 / minLength = 1 |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat het de volgende wijziging registreert: permanente verwijdering van een verplichting, de transactiegeschiedenis ervan en een automatisch terugbetalingsplan.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Vereist | Vanaf list_liabilities. |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat het passiefsaldo en gegevens over aflossingen, verhogingen en correcties.

Resultaatvelden (indien van toepassing) · `liability` · `balance` · `state` · `transactions`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `liability_id` | string Vereist | Vanaf list_liabilities. |
| `limit` | integer Optioneel | Standaard ingesteld op 50. maximum = 500 / minimum = 1 |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat pagina's met investerings- en aflossingsplannen.

Resultaatvelden (indien van toepassing) · `runs` · `next_offset`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `end_date` | string Optioneel | Verschijnt op of vóór deze dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optioneel | Standaard ingesteld op 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optioneel | Rijen om over te slaan, voor de volgende pagina. Standaard ingesteld op 0. minimum = 0 |
| `plan_id` | string Optioneel | Alleen dit plan loopt vanaf list_recurring_plans. |
| `plan_kind` | string Optioneel |  investment · repayment |
| `start_date` | string Optioneel | Te verwachten op of na deze dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat investerings- en aflossingsplannen, eventueel inclusief beëindigde plannen.

Resultaatvelden (indien van toepassing) · `plans`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `include_ended` | boolean Optioneel | Vermeld ook beëindigde plannen. Standaard ingesteld op false. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat op pagina's weergegeven levenscyclusgebeurtenissen van deposito's, waaronder rente en afwikkeling.

Resultaatvelden (indien van toepassing) · `events` · `next_offset`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- |
| `asset_id` | string Optioneel | Alleen de gebeurtenissen van deze storting. |
| `limit` | integer Optioneel | Standaard ingesteld op 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optioneel | Rijen om over te slaan, voor de volgende pagina. Standaard ingesteld op 0. minimum = 0 |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat details over termijndeposito's, hoofdsom, tarieven, looptijd en afwikkeling.

Resultaatvelden (indien van toepassing) · `term_deposits`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- |
| `include_closed` | boolean Optioneel | Vermeld ook de vervallen, ingetrokken en hernieuwde deposito's. Standaard ingesteld op false. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat hij de volgende wijziging registreert: het openen van een termijndeposito. Geef een looptijd of vervaldatum en een fractioneel jaarlijks tarief op.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- |
| `annual_rate` | number Vereist | Nominaal jaartarief als breuk: 0.0215 is 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Vereist | ISO-valutacode. |
| `name` | string Vereist | Productnaam. maxLength = 100 / minLength = 1 |
| `principal` | number Vereist |  exclusiveMinimum = 0 |
| `at_maturity` | string Optioneel | Standaard ingesteld op confirm_manually: WorthTrail vraagt de gebruiker om het bedrag te bevestigen. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Optioneel | Optionele geldrekening waar de hoofdsom vandaan komt. |
| `institution` | string Optioneel | Optionele bank of aanbieder. maxLength = 100 |
| `interest_destination` | string Optioneel | Kies waar de rentebetaling wordt bijgeschreven. Voor cash_account specificeert u payout_cash_account_id. De standaardwaarde is add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Optioneel | Standaard ingesteld op at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Optioneel |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Optioneel | Geldrekening waarop rente en uitbetaling op de vervaldag worden ontvangen. |
| `start_date` | string Optioneel | YYYY-MM-DD; standaard op vandaag. Kan niet in de toekomst. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Optioneel |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Optioneel |  maximum = 600 / minimum = 1 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: een bestaande verplichting met een positief bedrag verhogen.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Vereist | Bedrag toegevoegd aan de schuld. exclusiveMinimum = 0 |
| `liability_id` | string Vereist | Een actieve verplichting, vanaf list_liabilities. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat hij de volgende wijziging registreert: een terugbetaling en optionele financiering vanaf een geldrekening.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Vereist | Bedrag terugbetaald; niet meer dan verschuldigd is. exclusiveMinimum = 0 |
| `liability_id` | string Vereist | Een actieve verplichting, vanaf list_liabilities. |
| `cash_account_id` | string Optioneel | Optionele geldrekening waar de terugbetaling vandaan komt. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een preview voordat hij de volgende wijziging vastlegt: een nieuw of aangepast investeringsplan. Nieuwe plannen vereisen de investeringspositie en een bedrag of hoeveelheid.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Optioneel | Geld per aankoop, of eenheden met fixed_quantity. Vereist voor een nieuw plan. exclusiveMinimum = 0 |
| `amount_mode` | string Optioneel | Investeer een vast bedrag (standaard) of koop een vast aantal eenheden. fixed_amount · fixed_quantity |
| `asset_id` | string Optioneel | De positie om te kopen, vanaf list_positions. Vereist voor een nieuw plan. |
| `cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta die betaalt; null verwijdert het tijdens het bewerken. |
| `day_of_month` | integer Optioneel | Voor maandelijks; een kortere maand gebruikt zijn laatste dag. Standaard ingesteld op de dag van de startdatum. maximum = 31 / minimum = 1 |
| `end_date` | string | null Optioneel | Optionele laatste dag, YYYY-MM-DD; null verwijdert het tijdens het bewerken. |
| `fixed_price` | number Optioneel | Koop elke keer tegen deze prijs in plaats van tegen de marktprijs. Vereist voor handmatig getaxeerde activa. exclusiveMinimum = 0 |
| `frequency` | string Optioneel | Vereist voor een nieuw plan. daily · weekly · biweekly · monthly |
| `plan_id` | string Optioneel | Optioneel plan om te bewerken, vanaf list_recurring_plans. |
| `start_date` | string Optioneel | Eerste dag, YYYY-MM-DD; vandaag of later. Standaard ingesteld op vandaag voor een nieuw abonnement. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Optioneel | Lokale tijd HH:mm. Standaard ingesteld op 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Optioneel | 1 is zondag … 7 is zaterdag, voor wekelijks en tweewekelijks. Standaard ingesteld op de weekdag van de startdatum. maximum = 7 / minimum = 1 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een preview voordat hij de volgende wijziging vastlegt: een nieuw of aangepast aflossingsplan. Nieuwe plannen vereisen een verplichting en een bedrag.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `allows_negative_cash` | boolean Optioneel | Blijf betalen als de geldrekening onder nul zou gaan. Standaard ingesteld op false. |
| `amount` | number Optioneel | Bedrag telkens terugbetaald. Vereist voor een nieuw plan. exclusiveMinimum = 0 |
| `cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta die betaalt; null verwijdert het tijdens het bewerken. |
| `day_of_month` | integer Optioneel | Voor maandelijks; een kortere maand gebruikt zijn laatste dag. Standaard ingesteld op de dag van de startdatum. maximum = 31 / minimum = 1 |
| `end_date` | string | null Optioneel | Optionele laatste dag, YYYY-MM-DD; null verwijdert het tijdens het bewerken. |
| `frequency` | string Optioneel | Vereist voor een nieuw plan. daily · weekly · biweekly · monthly |
| `liability_id` | string Optioneel | Vanaf list_liabilities. Vereist voor een nieuw plan. |
| `plan_id` | string Optioneel | Optioneel plan om te bewerken, vanaf list_recurring_plans. |
| `start_date` | string Optioneel | Eerste dag, YYYY-MM-DD; vandaag of later. Standaard ingesteld op vandaag voor een nieuw abonnement. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Optioneel | Lokale tijd HH:mm. Standaard ingesteld op 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Optioneel | 1 is zondag … 7 is zaterdag, voor wekelijks en tweewekelijks. Standaard ingesteld op de weekdag van de startdatum. maximum = 7 / minimum = 1 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat hij de volgende wijziging registreert: een correctie op het daadwerkelijk verschuldigde saldo.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `balance` | number Vereist | Het op die datum verschuldigde bedrag. minimum = 0 |
| `liability_id` | string Vereist | Vanaf list_liabilities. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het pauzeren, hervatten of beëindigen van een terugkerend abonnement.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `plan_id` | string Vereist | Vanaf list_recurring_plans. |
| `state` | string Vereist |  paused · active · ended |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: looptijd of vervroegde opname. Voor een gedeeltelijke opname specificeert u hoeveel hoofdsom u wilt opnemen.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | De aanbetaling is asset_id, vanaf list_term_deposits. |
| `kind` | string Vereist |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta waarin het geld wordt ontvangen. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `fee` | number Optioneel |  minimum = 0 |
| `interest` | number Optioneel | Bedrag van de rente die wordt betaald bij vereffening van het termijndeposito. minimum = 0 |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `penalty` | number Optioneel | Eventuele boete voor vroegtijdige uittreding. minimum = 0 |
| `principal` | number Optioneel | Directeur eruit gehaald; staat standaard op alles. Vereist voor partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het bewerken van de naam, startdatum, notities of tags van een verplichting.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Vereist | Vanaf list_liabilities. |
| `name` | string Optioneel | Nieuwe naam. maxLength = 100 / minLength = 1 |
| `notes` | string Optioneel | Optionele opmerkingen getoond in WorthTrail. maxLength = 500 |
| `start_date` | string Optioneel | Begintijd van het openingssaldo: ISO 8601 (lokale tijd zonder offset), of YYYY-MM-DD voor de middag. Laat dit achterwege om de huidige start te behouden. Kan niet later zijn dan nu, de eerste volgende inschrijving of een eventueel automatisch aflossingsplan gaat in. |
| `tags` | object Optioneel | Optionele tags als {"tag group": "tag"}, op naam of id van list_tags; null wist een groep en de weggelaten groepen behouden hun tag. Een groep of tag die nog niet bestaat, wordt eerst aangemaakt met save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Gerelateerde handleidingen

- [Overzicht van MCP-tools](https://worthtrail.app/nl/mcp/tools/)
- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Versiegeschiedenis van de portefeuille en MCP](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
