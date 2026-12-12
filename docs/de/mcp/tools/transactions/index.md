[HTML](https://worthtrail.app/de/mcp/tools/transactions/)

# Wertpapiergeschäfte und Verrechnungskonten

Wertpapiergeschäfte und Verrechnungskonten – Berechtigungen, Parameter, Rückgabewerte und Beispielaufrufe. Geprüft für v1.4.69. Beachten Sie die [gemeinsamen Regeln zu Berechtigungen, Antworten, Fehlern und Wiederholungen](https://worthtrail.app/de/mcp/tools/#protocol).

## Tools auf dieser Seite

- [`correct_holding`](https://worthtrail.app/de/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/de/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/de/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/de/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/de/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/de/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/de/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/de/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/de/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/de/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/de/mcp/tools/transactions/#update_transaction)

## `correct_holding`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau für eine datierte Korrektur der tatsächlichen Stückzahl oder der vom Broker ausgewiesenen Einstandskosten.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Eine Position aus list_positions. |
| `average_cost` | number Optional | Durchschnittliche Kosten pro Einheit in der Währung des Vermögenswerts. minimum = 0 |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `diluted_cost` | number Optional | Verwässerte Kosten pro Einheit in der Währung des Vermögenswerts statt average_cost. minimum = 0 |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `quantity` | number Optional | Gesamtzahl der Einheiten, die zum angegebenen Datum tatsächlich gehalten wurden. Wenn es weggelassen wird, bleibt die Menge unverändert und nur die Kosten werden korrigiert. |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "correct_holding",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 20,
    "average_cost": 125
  }
}
````

## `delete_transaction`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Löschen einer berechtigten Positions-, Konto- oder Verbindlichkeitsbuchung inklusive Neuberechnung des Saldos. Dieser Vorgang kann nicht rückgängig gemacht werden.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `transaction_id` | string Erforderlich | Aus list_transactions oder list_liability_transactions. |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Lesen · Agent-Zugriff aktivieren und App entsperren

Liefert eine paginierte, portfolioübergreifende Chronik, filterbar nach Datum, Position, Verbindlichkeit, Kategorie oder Buchungstyp.

Rückgabefelder (sofern zutreffend) · `records` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Optional | Nur Datensätze, die diesen Vermögenswert betreffen, offen oder geschlossen. |
| `category` | string Optional |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Optional | An oder vor diesem Tag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Optional |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Optional | Nur Einträge, die diese Verbindlichkeit betreffen. |
| `limit` | integer Optional | Standardmäßig ist 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Zu überspringende Zeilen für die nächste Seite. Standardmäßig ist 0. minimum = 0 |
| `start_date` | string Optional | An oder nach diesem Tag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Beispielaufruf · tools/call

````
{
  "name": "list_history",
  "arguments": {
    "start_date": "2026-06-01",
    "end_date": "2026-06-30"
  }
}
````

## `list_transactions`

Lesen · Agent-Zugriff aktivieren und App entsperren

Liefert Transaktionen und Bestandskorrekturen einer Position oder Buchungen eines Verrechnungskontos samt Datensatz-IDs.

Rückgabefelder (sofern zutreffend) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Eine offene oder geschlossene Position bzw. ein Verrechnungskonto aus list_positions oder list_closed_positions. |
| `limit` | integer Optional | Standardmäßig ist 50. maximum = 500 / minimum = 1 |

### Beispielaufruf · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Prüft 1–100 Buchungszeilen in der angegebenen Reihenfolge und liefert Zeilenvorschauen oder validation_failed. Eine Bestätigung und ein Protokolleintrag decken den gesamten Stapel ab.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `items` | array[object] Erforderlich | Liste der Transaktionen in Ausführungsreihenfolge. Jede Zeile erfordert type (cash_change, cash_interest, cash_fee, cash_transfer, buy oder sell) und die Parameter des entsprechenden Einzelwerkzeugs. Lassen Sie confirmation in jeder Zeile weg. maxItems = 100 / minItems = 1 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "record_batch_transactions",
  "arguments": {
    "items": [
      {
        "type": "buy",
        "asset_id": "00000000-0000-4000-8000-000000000001",
        "quantity": 5,
        "price": 80,
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "date": "2026-06-02"
      },
      {
        "type": "cash_fee",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 2,
        "date": "2026-06-03"
      },
      {
        "type": "cash_interest",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 4,
        "date": "2026-06-04"
      }
    ]
  }
}
````

## `record_buy`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau für einen Kauf oder eine bestätigte Fondszeichnung in einer bestehenden Position. Ein Kurs ist bei Gebühren oder Verrechnung über ein Konto derselben Währung erforderlich.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Die Position aus list_positions. |
| `quantity` | number Erforderlich | Gehandelte Einheiten. exclusiveMinimum = 0 |
| `cash_account_id` | string Optional | Optionales Verrechnungskonto in derselben Währung, über das ein Kauf bezahlt oder ein Verkaufserlös gutgeschrieben wird. |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `fee` | number Optional | Optionale Transaktionsgebühr (Ordergebühr/Steuer) in der Positionswährung. Erhöht beim Kauf die Einstandskosten und den Mittelabfluss; mindert beim Verkauf den realisierten Gewinn und den Auszahlungsbetrag. Erfordert price. minimum = 0 |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `price` | number Optional | Optionaler Kurs je Einheit in der Positionswährung. Ohne Kurs ändert sich der Bestand ohne Anpassung der Einstandskosten, und ein Verkauf weist keinen realisierten Gewinn aus. Erforderlich bei cash_account_id. minimum = 0 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "record_buy",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 10,
    "price": 125,
    "fee": 1,
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "date": "2026-06-02T10:30:00-04:00"
  }
}
````

## `record_cash_change`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau für eine Einzahlung oder Auszahlung auf einem Verrechnungskonto in Kontowährung. Verwenden Sie einen Betrag mit Vorzeichen.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `amount` | number Erforderlich | Unterzeichneter Betrag in der Währung des Kontos. |
| `cash_account_id` | string Erforderlich | ID des Verrechnungskontos. Benutzen Sie list_positions und wählen Sie mit kind = cash einen Datensatz aus. |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "record_cash_change",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 500
  }
}
````

## `record_cash_fee`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau für eine eigenständige Anlagegebühr, die von einem Verrechnungskonto abgebucht wird. Geben Sie einen positiven Gebührenbetrag an.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `amount` | number Erforderlich | Positiver Gebührenbetrag in der Währung des Kontos. exclusiveMinimum = 0 |
| `cash_account_id` | string Erforderlich | ID des Kontos, von dem die Gebühr abgebucht wird. Benutzen Sie list_positions und wählen Sie mit kind = cash einen Datensatz aus. |
| `asset_id` | string Optional | Optionale Position, auf die sich diese Gebühr bezieht (z. B. eine ADR-Verwahrgebühr). |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "record_cash_fee",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 2
  }
}
````

## `record_cash_interest`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau für positive Zinsgutschriften auf einem Verrechnungskonto, die als Anlageertrag gewertet werden.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `amount` | number Erforderlich | Positiver Zinsbetrag in der Währung des Kontos. exclusiveMinimum = 0 |
| `cash_account_id` | string Erforderlich | ID des Kontos, auf dem Zinsen gutgeschrieben werden. Benutzen Sie list_positions und wählen Sie mit kind = cash einen Datensatz aus. |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "record_cash_interest",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 4
  }
}
````

## `record_cash_transfer`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau für eine verknüpfte Umbuchung oder einen Währungstausch samt Gebühr. Geben Sie bei Währungstausch den gutgeschriebenen Zielbetrag an.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `amount` | number Erforderlich | Betrag, der das Quellkonto verlässt, in der Quellwährung. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Erforderlich | Das Konto, das das Geld hinterlässt. |
| `to_cash_account_id` | string Erforderlich | Das Konto, auf dem das Geld eingeht. |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `fee` | number Optional | Optionale Überweisung oder FX Provision in der Währung des Gebührenkontos. Zählt als Investitionsaufwand und wird mit der Übertragung automatisch rückgängig gemacht. minimum = 0 |
| `fee_account` | string Optional | Das Konto hat die Gebühr erhoben. Für die Währungsumrechnung ist der Standardwert destination. Für Überweisungen in derselben Währung ist der Standardwert source. source · destination |
| `fee_cash_account_id` | string Optional | Optionales Verrechnungskonto in einer dritten Währung für die Gebühr (z. B. USD-Gebühr bei einem HKD→CNY-Währungstausch). Hat Vorrang vor fee_account. |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `received_amount` | number Optional | Auf dem Zielkonto eingegangener Betrag in seiner Währung. Erforderlich für den währungsübergreifenden Austausch; Lassen Sie den Betrag bei Überweisungen in derselben Währung weg (oder passen Sie den Betrag an). exclusiveMinimum = 0 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "record_cash_transfer",
  "arguments": {
    "from_cash_account_id": "00000000-0000-4000-8000-000000000002",
    "to_cash_account_id": "00000000-0000-4000-8000-000000000003",
    "amount": 100,
    "received_amount": 720
  }
}
````

## `record_corporate_action`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau für einen Aktiensplit, Reverse Split oder eine Gratisaktienausgabe auf einer geeigneten Position anhand von Ex-Datum und Verhältnis.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Eine börsennotierte Position aus list_positions. |
| `denominator` | integer Erforderlich | Anzahl der Aktien vor der Kapitalmaßnahme: 1 für einen 3-für-1-Split, 5 für einen 1-für-5-Reverse-Split oder 10 für 2 Bonusaktien pro gehaltenen 10. Muss sich von numerator unterscheiden. minimum = 1 |
| `ex_date` | string Erforderlich | Das Ex-Datum (YYYY-MM-DD), an dem die Split- oder Bonusausgabe wirksam wird. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Erforderlich | Post-Action-Aktien (z. B. 3 für einen 3-für-1-Split, 1 für einen 1-für-5-Reverse-Split, 12 für einen 10-für-2-Bonus). minimum = 1 |
| `kind` | string Optional | Optionaler Kapitalmaßnahmentyp. Der Standardwert ist split, wenn numerator > denominator, andernfalls reverse_split. split · reverse_split · bonus_issue |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "record_corporate_action",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "ex_date": "2026-06-02",
    "numerator": 3,
    "denominator": 1
  }
}
````

## `record_sell`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau für einen Verkauf oder eine Fondsrückgabe im Rahmen des verfügbaren Bestands. Mit Ausführungskurs und bekannten Einstandskosten wird der realisierte Gewinn berechnet.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Die Position aus list_positions. |
| `quantity` | number Erforderlich | Gehandelte Einheiten. exclusiveMinimum = 0 |
| `cash_account_id` | string Optional | Optionales Verrechnungskonto in derselben Währung, über das ein Kauf bezahlt oder ein Verkaufserlös gutgeschrieben wird. |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `fee` | number Optional | Optionale Transaktionsgebühr (Ordergebühr/Steuer) in der Positionswährung. Erhöht beim Kauf die Einstandskosten und den Mittelabfluss; mindert beim Verkauf den realisierten Gewinn und den Auszahlungsbetrag. Erfordert price. minimum = 0 |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `price` | number Optional | Optionaler Kurs je Einheit in der Positionswährung. Ohne Kurs ändert sich der Bestand ohne Anpassung der Einstandskosten, und ein Verkauf weist keinen realisierten Gewinn aus. Erforderlich bei cash_account_id. minimum = 0 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "record_sell",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 3,
    "price": 130,
    "fee": 1
  }
}
````

## `record_unit_yield`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau für Erträge, die als zusätzliche Anteile einer Position gutgeschrieben werden.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Eine Position aus list_positions. |
| `quantity` | number Erforderlich | Erhaltene Einheiten. exclusiveMinimum = 0 |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "record_unit_yield",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 0.5
  }
}
````

## `update_cash_transaction`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Bearbeiten einer unterstützten Kontobuchung oder verknüpften FX-Umbuchung. Zulässige Felder hängen vom Buchungstyp ab.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `transaction_id` | string Erforderlich | Eine Bargeldeintrags-ID von list_transactions. |
| `amount` | number Optional | Neuer Betrag in der Währung des Eintrags. Verwenden Sie für manualAdjustment einen vorzeichenbehafteten Betrag. Verwenden Sie für openingBalance Null oder einen positiven Betrag. Für Überweisungen und Währungsumtausch ist ein positiver Betrag erforderlich. |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `fee` | number | null Optional | Nur für Überweisungen oder FX Umtausch: neuer Gebührenbetrag in der Währung des Gebührenkontos; null oder 0 entfernt die angehängte Gebühr. minimum = 0 |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `received_amount` | number Optional | Nur für währungsübergreifende FX-Umtausche: Neuer Betrag in der Zielwährung erhalten. exclusiveMinimum = 0 |
| `sent_amount` | number Optional | Nur für währungsübergreifende FX-Umtausche: Neuer Betrag wird in der Quellwährung gesendet. exclusiveMinimum = 0 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "update_cash_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "amount": 480
  }
}
````

## `update_transaction`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Bearbeiten einer Transaktion, Bestandskorrektur oder Anteilsgutschrift. Welche Felder änderbar sind, hängt vom Buchungstyp ab.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `transaction_id` | string Erforderlich | Ein Kauf, Verkauf oder eine Bestandskorrektur aus list_transactions. |
| `action` | string Optional | Wenn es weggelassen wird, bleibt die bestehende Handelsrichtung erhalten. Lassen Sie dieses Feld für eine Positionskorrektur weg. buy · sell |
| `average_cost` | number | null Optional | Die durchschnittlichen Kosten pro Einheit einer Bestandskorrektur; null lässt die Berechnung zum Marktpreis zu. Nur für eine Korrektur der Anlageposition. minimum = 0 |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `fee` | number | null Optional | Transaktionsgebühr in der Währung des Vermögenswerts; null oder 0 löscht es. Standardmäßig wird die aktuelle Gebühr verwendet. Nicht für eine Korrektur der Anlageposition. minimum = 0 |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `price` | number | null Optional | Preis pro Einheit in der Währung des Vermögenswerts; null löscht es. Standardmäßig wird der aktuelle Preis verwendet. Nicht für eine Korrektur der Anlageposition. minimum = 0 |
| `quantity` | number Optional | Die Einheiten eines Handels (über Null) oder die Investitionsposition, die durch eine Korrektur festgelegt wird. Standardmäßig wird die aktuelle verwendet. |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "update_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "quantity": 4,
    "price": 120
  }
}
````

## Weiterführende Anleitungen

- [WorthTrail MCP-Tool-Referenz](https://worthtrail.app/de/mcp/tools/)
- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Versionsverlauf](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
