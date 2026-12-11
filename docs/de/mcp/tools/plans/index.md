[HTML](https://worthtrail.app/de/mcp/tools/plans/)

# Verbindlichkeiten, Festgeld und Sparpläne

Verbindlichkeiten, Festgeld und Sparpläne – Berechtigungen, Parameter, Ergebnisse und Beispielaufrufe. Geprüft für v1.4.69. Beachten Sie die [Regeln zu Berechtigungen, Antworten, Fehlern und erneuten Aufrufen](https://worthtrail.app/de/mcp/tools/#protocol).

## Werkzeuge auf dieser Seite

- [`add_liability`](https://worthtrail.app/de/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/de/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/de/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/de/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/de/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/de/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/de/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/de/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/de/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/de/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/de/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/de/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/de/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/de/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/de/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/de/mcp/tools/plans/#update_liability)

## `add_liability`

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Erstellen einer Verbindlichkeit mit ihrem Anfangssaldo und ihrer Währung.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `balance` | number Erforderlich | Geschuldeter Betrag (0 ist für eine abbezahlte Kreditkarte oder Kreditlinie zulässig). minimum = 0 |
| `currency` | string Erforderlich | ISO-Währungscode. |
| `name` | string Erforderlich | Haftungsname. maxLength = 100 / minLength = 1 |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `notes` | string Optional | Optionale Hinweise siehe WorthTrail. maxLength = 500 |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: dauerhafte Löschung einer Verbindlichkeit, deren Transaktionshistorie und automatischen Rückzahlungsplan.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Erforderlich | Ab list_liabilities. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält den Verbindlichkeitssaldo sowie Aufzeichnungen zu Rückzahlungen, Erhöhungen und Korrekturen.

Ergebnisfelder (sofern zutreffend) · `liability` · `balance` · `state` · `transactions`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `liability_id` | string Erforderlich | Ab list_liabilities. |
| `limit` | integer Optional | Standardmäßig ist 50. maximum = 500 / minimum = 1 |

### Beispielaufruf · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält seitenweise Vorkommen von Investitions- und Rückzahlungsplänen.

Ergebnisfelder (sofern zutreffend) · `runs` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `end_date` | string Optional | Fällig an oder vor diesem Tag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optional | Standardmäßig ist 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Zu überspringende Zeilen für die nächste Seite. Standardmäßig ist 0. minimum = 0 |
| `plan_id` | string Optional | Nur dieser Plan läuft ab list_recurring_plans. |
| `plan_kind` | string Optional |  investment · repayment |
| `start_date` | string Optional | Fällig an oder nach diesem Tag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Beispielaufruf · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält Investitions- und Rückzahlungspläne, optional auch beendete Pläne.

Ergebnisfelder (sofern zutreffend) · `plans`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `include_ended` | boolean Optional | Listen Sie auch beendete Pläne auf. Standardmäßig ist false. |

### Beispielaufruf · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält seitenweise Ereignisse im Einzahlungslebenszyklus, einschließlich Zinsen und Abrechnung.

Ergebnisfelder (sofern zutreffend) · `events` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- |
| `asset_id` | string Optional | Nur die Ereignisse dieser Einzahlung. |
| `limit` | integer Optional | Standardmäßig ist 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Zu überspringende Zeilen für die nächste Seite. Standardmäßig ist 0. minimum = 0 |

### Beispielaufruf · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält Termineinlagen, Kapital, Zinssätze, Laufzeit und Abwicklungsdetails.

Ergebnisfelder (sofern zutreffend) · `term_deposits`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- |
| `include_closed` | boolean Optional | Listen Sie auch fällige, abgehobene und erneuerte Einlagen auf. Standardmäßig ist false. |

### Beispielaufruf · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Eröffnung eines Festgelds. Geben Sie eine Laufzeit oder ein Fälligkeitsdatum und einen Bruchteil der Jahresrate an.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- |
| `annual_rate` | number Erforderlich | Nomineller Jahreszins als Bruch: 0.0215 ist 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Erforderlich | ISO-Währungscode. |
| `name` | string Erforderlich | Produktname. maxLength = 100 / minLength = 1 |
| `principal` | number Erforderlich |  exclusiveMinimum = 0 |
| `at_maturity` | string Optional | Standardmäßig ist confirm_manually: WorthTrail fordert den Benutzer auf, den Betrag zu bestätigen. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Optional | Optionales Geldkonto, von dem das Kapital stammt. |
| `institution` | string Optional | Optionale Bank oder Anbieter. maxLength = 100 |
| `interest_destination` | string Optional | Wählen Sie, wo die Zinszahlung gutgeschrieben wird. Geben Sie für cash_account payout_cash_account_id an. Der Standardwert ist add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Optional | Standardmäßig ist at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Optional |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Optional | Optionale Hinweise siehe WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Optional | Geldkonto, das Zinsen erhält und bei Fälligkeit ausgezahlt wird. |
| `start_date` | string Optional | YYYY-MM-DD; Die Standardeinstellung ist „heute“. Kann nicht in der Zukunft liegen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Optional |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Optional |  maximum = 600 / minimum = 1 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Erhöhung einer bestehenden Verbindlichkeit um einen positiven Betrag.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Erforderlich | Zur Schuld hinzugerechneter Betrag. exclusiveMinimum = 0 |
| `liability_id` | string Erforderlich | Eine aktive Verbindlichkeit, ab list_liabilities. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung erfasst: eine Rückzahlung und optionale Finanzierung von einem Geldkonto.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Erforderlich | Zurückgezahlter Betrag; nicht mehr als geschuldet wird. exclusiveMinimum = 0 |
| `liability_id` | string Erforderlich | Eine aktive Verbindlichkeit, ab list_liabilities. |
| `cash_account_id` | string Optional | Optionales Geldkonto, von dem die Rückzahlung erfolgt. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: einen neuen oder aktualisierten Investitionsplan. Für neue Pläne sind die Investitionsposition und ein Betrag bzw. eine Menge erforderlich.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Optional | Geld pro Einkauf oder Einheiten mit fixed_quantity. Erforderlich für einen neuen Plan. exclusiveMinimum = 0 |
| `amount_mode` | string Optional | Investieren Sie einen festen Geldbetrag (Standard) oder kaufen Sie eine feste Anzahl an Einheiten. fixed_amount · fixed_quantity |
| `asset_id` | string Optional | Die Kaufposition ab list_positions. Erforderlich für einen neuen Plan. |
| `cash_account_id` | string Optional | Optionales Geldkonto in derselben Währung, in der die Zahlung erfolgt; null entfernt es beim Bearbeiten. |
| `day_of_month` | integer Optional | Für monatlich; ein kürzerer Monat verwendet seinen letzten Tag. Standardmäßig wird der Tag des Startdatums verwendet. maximum = 31 / minimum = 1 |
| `end_date` | string | null Optional | Optionaler letzter Tag, YYYY-MM-DD; null entfernt es beim Bearbeiten. |
| `fixed_price` | number Optional | Kaufen Sie jedes Mal zu diesem Preis statt zum Marktpreis. Erforderlich für manuell bewertete Vermögenswerte. exclusiveMinimum = 0 |
| `frequency` | string Optional | Erforderlich für einen neuen Plan. daily · weekly · biweekly · monthly |
| `plan_id` | string Optional | Optionaler Plan zum Bearbeiten, ab list_recurring_plans. |
| `start_date` | string Optional | Erster Tag, YYYY-MM-DD; heute oder später. Bei einem neuen Plan wird standardmäßig der heutige Tag verwendet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Optional | Ortszeit HH:mm. Standardmäßig ist 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Optional | 1 ist Sonntag … 7 ist Samstag, für wöchentlich und zweiwöchentlich. Standardmäßig wird der Wochentag des Startdatums verwendet. maximum = 7 / minimum = 1 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: einen neuen oder aktualisierten Rückzahlungsplan. Neue Pläne erfordern eine Verbindlichkeit und einen Betrag.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `allows_negative_cash` | boolean Optional | Zahlen Sie weiter, wenn das Geldkonto unter Null sinken würde. Standardmäßig ist false. |
| `amount` | number Optional | Jedes Mal wird der Betrag zurückgezahlt. Erforderlich für einen neuen Plan. exclusiveMinimum = 0 |
| `cash_account_id` | string Optional | Optionales Geldkonto in derselben Währung, in der die Zahlung erfolgt; null entfernt es beim Bearbeiten. |
| `day_of_month` | integer Optional | Für monatlich; ein kürzerer Monat verwendet seinen letzten Tag. Standardmäßig wird der Tag des Startdatums verwendet. maximum = 31 / minimum = 1 |
| `end_date` | string | null Optional | Optionaler letzter Tag, YYYY-MM-DD; null entfernt es beim Bearbeiten. |
| `frequency` | string Optional | Erforderlich für einen neuen Plan. daily · weekly · biweekly · monthly |
| `liability_id` | string Optional | Ab list_liabilities. Erforderlich für einen neuen Plan. |
| `plan_id` | string Optional | Optionaler Plan zum Bearbeiten, ab list_recurring_plans. |
| `start_date` | string Optional | Erster Tag, YYYY-MM-DD; heute oder später. Bei einem neuen Plan wird standardmäßig der heutige Tag verwendet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Optional | Ortszeit HH:mm. Standardmäßig ist 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Optional | 1 ist Sonntag … 7 ist Samstag, für wöchentlich und zweiwöchentlich. Standardmäßig wird der Wochentag des Startdatums verwendet. maximum = 7 / minimum = 1 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung erfasst: eine Korrektur des tatsächlich geschuldeten Saldos.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `balance` | number Erforderlich | Der an diesem Tag geschuldete Betrag. minimum = 0 |
| `liability_id` | string Erforderlich | Ab list_liabilities. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Pausieren, Fortsetzen oder Beenden eines wiederkehrenden Plans.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `plan_id` | string Erforderlich | Ab list_recurring_plans. |
| `state` | string Erforderlich |  paused · active · ended |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung erfasst: Fälligkeit oder vorzeitige Auszahlung. Geben Sie bei einer Teilabhebung an, wie viel Kapital abgehoben werden soll.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Die Anzahlung beträgt asset_id, ab list_term_deposits. |
| `kind` | string Erforderlich |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Optional | Optionales Geldkonto in derselben Währung, in der das Geld eingeht. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `fee` | number Optional |  minimum = 0 |
| `interest` | number Optional | Höhe der Zinsen, die bei der Begleichung der Festgeldeinlage gezahlt werden. minimum = 0 |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `penalty` | number Optional | Gegebenenfalls Vorfälligkeitsentschädigung. minimum = 0 |
| `principal` | number Optional | Kapital herausgenommen; Standardmäßig ist alles vorhanden. Erforderlich für partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Bearbeiten des Namens, des Startdatums, der Notizen oder Tags einer Verbindlichkeit.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Erforderlich | Ab list_liabilities. |
| `name` | string Optional | Neuer Name. maxLength = 100 / minLength = 1 |
| `notes` | string Optional | Optionale Hinweise siehe WorthTrail. maxLength = 500 |
| `start_date` | string Optional | Startzeit des Eröffnungssaldos: ISO 8601 (Ortszeit ohne Zeitverschiebung) oder YYYY-MM-DD für Mittag. Weglassen, um den aktuellen Start beizubehalten. Kann nicht später als jetzt sein, der erste Folgeeintrag oder der Beginn eines automatischen Rückzahlungsplans. |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Weiterführende Anleitungen

- [MCP-Werkzeugreferenz](https://worthtrail.app/de/mcp/tools/)
- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Versionsverlauf für Portfolio und MCP](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
