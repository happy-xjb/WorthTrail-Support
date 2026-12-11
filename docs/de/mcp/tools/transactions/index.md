[HTML](https://worthtrail.app/de/mcp/tools/transactions/)

# Wertpapiergeschäfte und Kontobuchungen

Wertpapiergeschäfte und Kontobuchungen – Berechtigungen, Parameter, Ergebnisse und Beispielaufrufe. Geprüft für v1.4.69. Beachten Sie die [Regeln zu Berechtigungen, Antworten, Fehlern und erneuten Aufrufen](https://worthtrail.app/de/mcp/tools/#protocol).

## Werkzeuge auf dieser Seite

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: eine datierte Korrektur der tatsächlichen Bestandsmenge oder der vom Makler gemeldeten Kosten.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Ein Bestand, ab list_positions. |
| `average_cost` | number Optional | Durchschnittliche Kosten pro Einheit in der Währung des Vermögenswerts. minimum = 0 |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `diluted_cost` | number Optional | Verwässerte Kosten pro Einheit in der Währung des Vermögenswerts statt average_cost. minimum = 0 |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `quantity` | number Optional | Gesamtzahl der Einheiten, die zum angegebenen Datum tatsächlich gehalten wurden. Wenn es weggelassen wird, bleibt die Menge unverändert und nur die Kosten werden korrigiert. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Entfernung eines berechtigten Bestands-, Bargeld- oder Verbindlichkeitsdatensatzes und Neuberechnung seines Saldos. Dieser Löschvorgang kann nicht rückgängig gemacht werden.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Erforderlich | Ab list_transactions oder list_liability_transactions. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Die Antwort enthält eine seitenweise Portfolio-weite Zeitleiste, gefiltert nach Datum, Bestand, Verbindlichkeit, Kategorie oder Art.

Ergebnisfelder (sofern zutreffend) · `records` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Optional | Nur Datensätze, die diesen Vermögenswert betreffen, offen oder geschlossen. |
| `category` | string Optional |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Optional | An oder vor diesem Tag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Optional |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Optional | Nur Aufzeichnungen, die diese Haftung betreffen. |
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

Die Antwort enthält Transaktionen und Korrekturen für einen Bestand oder Einträge für ein Geldkonto, einschließlich Datensatz-IDs.

Ergebnisfelder (sofern zutreffend) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Ein offenes oder geschlossenes Bestands- oder Geldkonto, ab list_positions oder list_closed_positions. |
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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Überprüft 1–100 Transaktionen in der angegebenen Reihenfolge. Das Ergebnis enthält eine Vorschau für jede Zeile, oder validation_failed. Der gesamte Stapel verwendet eine Bestätigung und erzeugt einen Eintrag im Agentenänderungsprotokoll.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `items` | array[object] Erforderlich | Liste der Transaktionen in Ausführungsreihenfolge. Jede Zeile erfordert type (cash_change, cash_interest, cash_fee, cash_transfer, buy oder sell) und die Parameter des entsprechenden Einzelwerkzeugs. Lassen Sie confirmation in jeder Zeile weg. maxItems = 100 / minItems = 1 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Zeigt eine Vorschau eines Aktienkaufs oder einer bestätigten Zeichnung von Fondsanteilen in einem bestehenden Bestand. Geben Sie den Ausführungspreis an, wenn Sie Gebühren erfassen oder über ein Geldkonto in derselben Währung abrechnen.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Der Bestand, ab list_positions. |
| `quantity` | number Erforderlich | Gehandelte Einheiten. exclusiveMinimum = 0 |
| `cash_account_id` | string Optional | Optionales Geldkonto in derselben Währung, mit der ein Kauf bezahlt oder ein Verkauf entgegengenommen wird. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `fee` | number Optional | Optionale Transaktionsgebühr (Provision/Steuer) in der Währung der Anlageposition. Addiert die Kaufkostenbasis und den Mittelabfluss; subtrahiert vom Verkaufserlös den realisierten Gewinn und den Barerlös. Preis erforderlich. minimum = 0 |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `price` | number Optional | Optionaler Preis pro Anteil in der Währung der Anlageposition. Ohne sie ändert sich die Investitionsposition, nicht aber die durchschnittlichen Kosten, und bei einem Verkauf wird kein realisierter Gewinn erzielt. Erforderlich mit cash_account_id. minimum = 0 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung erfasst: eine Bareinzahlung oder -abhebung in der Kontowährung. Verwenden Sie einen unterschriebenen Betrag.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Erforderlich | Unterzeichneter Betrag in der Währung des Kontos. |
| `cash_account_id` | string Erforderlich | ID des Geldkontos. Benutzen Sie list_positions und wählen Sie mit kind = cash einen Datensatz aus. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: einen eigenständigen Investitionsaufwand, der vom Bargeld abgezogen wird. Geben Sie einen positiven Gebührenbetrag an.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Erforderlich | Positiver Gebührenbetrag in der Währung des Kontos. exclusiveMinimum = 0 |
| `cash_account_id` | string Erforderlich | ID des Kontos, von dem die Gebühr abgebucht wird. Benutzen Sie list_positions und wählen Sie mit kind = cash einen Datensatz aus. |
| `asset_id` | string Optional | Auf das optionale Halten bezieht sich diese Gebühr (z. B. eine ADR-Verwahrungsgebühr). |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung erfasst: positive Zinsen, die dem Bargeld gutgeschrieben und in den Kapitalerträgen enthalten sind.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Erforderlich | Positiver Zinsbetrag in der Währung des Kontos. exclusiveMinimum = 0 |
| `cash_account_id` | string Erforderlich | ID des Kontos, auf dem Zinsen gutgeschrieben werden. Benutzen Sie list_positions und wählen Sie mit kind = cash einen Datensatz aus. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: verknüpfter Geldtransfer oder FX Beine und Provision. Lieferziel läuft für FX.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Erforderlich | Betrag, der das Quellkonto verlässt, in der Quellwährung. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Erforderlich | Das Konto, das das Geld hinterlässt. |
| `to_cash_account_id` | string Erforderlich | Das Konto, auf dem das Geld eingeht. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `fee` | number Optional | Optionale Überweisung oder FX Provision in der Währung des Gebührenkontos. Zählt als Investitionsaufwand und wird mit der Übertragung automatisch rückgängig gemacht. minimum = 0 |
| `fee_account` | string Optional | Das Konto hat die Gebühr erhoben. Für die Währungsumrechnung ist der Standardwert destination. Für Überweisungen in derselben Währung ist der Standardwert source. source · destination |
| `fee_cash_account_id` | string Optional | Optionales Bargeldkonto eines Drittanbieters, auf dem die Gebühr gezahlt wird (z. B. USD Provision bei einer HKD→CNY-Börse). Überschreibt fee_account. |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `received_amount` | number Optional | Auf dem Zielkonto eingegangener Betrag in seiner Währung. Erforderlich für den währungsübergreifenden Austausch; Lassen Sie den Betrag bei Überweisungen in derselben Währung weg (oder passen Sie den Betrag an). exclusiveMinimum = 0 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: einen Split, einen umgekehrten Split oder eine Bonusemission für einen berechtigten Bestand unter Verwendung des Ex-Datums und des Verhältnisses.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Ein börsennotierter Betrieb, ab list_positions. |
| `denominator` | integer Erforderlich | Anzahl der Aktien vor der Kapitalmaßnahme: 1 für einen 3-für-1-Split, 5 für einen 1-für-5-Reverse-Split oder 10 für 2 Bonusaktien pro gehaltenen 10. Muss sich von numerator unterscheiden. minimum = 1 |
| `ex_date` | string Erforderlich | Das Ex-Datum (YYYY-MM-DD), an dem die Split- oder Bonusausgabe wirksam wird. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Erforderlich | Post-Action-Aktien (z. B. 3 für einen 3-für-1-Split, 1 für einen 1-für-5-Reverse-Split, 12 für einen 10-für-2-Bonus). minimum = 1 |
| `kind` | string Optional | Optionaler Kapitalmaßnahmentyp. Der Standardwert ist split, wenn numerator > denominator, andernfalls reverse_split. split · reverse_split · bonus_issue |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Zeigt eine Vorschau eines Verkaufs von Anteilen oder einer Rücknahme von Fondsanteilen. Die Menge darf die Anzahl der gehaltenen Einheiten nicht überschreiten. Wenn Sie den Ausführungspreis angeben und die Kosten bekannt sind, berechnet das Tool den realisierten Gewinn oder Verlust.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Der Bestand, ab list_positions. |
| `quantity` | number Erforderlich | Gehandelte Einheiten. exclusiveMinimum = 0 |
| `cash_account_id` | string Optional | Optionales Geldkonto in derselben Währung, mit der ein Kauf bezahlt oder ein Verkauf entgegengenommen wird. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `fee` | number Optional | Optionale Transaktionsgebühr (Provision/Steuer) in der Währung der Anlageposition. Addiert die Kaufkostenbasis und den Mittelabfluss; subtrahiert vom Verkaufserlös den realisierten Gewinn und den Barerlös. Preis erforderlich. minimum = 0 |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `price` | number Optional | Optionaler Preis pro Anteil in der Währung der Anlageposition. Ohne sie ändert sich die Investitionsposition, nicht aber die durchschnittlichen Kosten, und bei einem Verkauf wird kein realisierter Gewinn erzielt. Erforderlich mit cash_account_id. minimum = 0 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Einnahmen, die als zusätzliche Holdingeinheiten erhalten wurden.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Ein Bestand, ab list_positions. |
| `quantity` | number Erforderlich | Erhaltene Einheiten. exclusiveMinimum = 0 |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Bearbeiten eines unterstützten Bargeldeintrags oder einer verknüpften FX-Überweisung. Gültige Felder hängen von ihrer Art ab.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Erforderlich | Eine Bargeldeintrags-ID von list_transactions. |
| `amount` | number Optional | Neuer Betrag in der Währung des Eintrags. Verwenden Sie für manualAdjustment einen vorzeichenbehafteten Betrag. Verwenden Sie für openingBalance Null oder einen positiven Betrag. Für Überweisungen und Währungsumtausch ist ein positiver Betrag erforderlich. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `fee` | number | null Optional | Nur für Überweisungen oder FX Umtausch: neuer Gebührenbetrag in der Währung des Gebührenkontos; null oder 0 entfernt die angehängte Gebühr. minimum = 0 |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `received_amount` | number Optional | Nur für währungsübergreifende FX-Umtausche: Neuer Betrag in der Zielwährung erhalten. exclusiveMinimum = 0 |
| `sent_amount` | number Optional | Nur für währungsübergreifende FX-Umtausche: Neuer Betrag wird in der Quellwährung gesendet. exclusiveMinimum = 0 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Bearbeiten eines Handels, Haltekorrektur oder Einheitsrendite. Bearbeitbare Felder hängen von der Datensatzart ab.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Erforderlich | Eine Kauf-, Verkaufs- oder Haltekorrektur ab list_transactions. |
| `action` | string Optional | Wenn es weggelassen wird, bleibt die bestehende Handelsrichtung erhalten. Lassen Sie dieses Feld für eine Positionskorrektur weg. buy · sell |
| `average_cost` | number | null Optional | Die durchschnittlichen Kosten pro Einheit einer Bestandskorrektur; null lässt die Berechnung zum Marktpreis zu. Nur für eine Korrektur der Anlageposition. minimum = 0 |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `fee` | number | null Optional | Transaktionsgebühr in der Währung des Vermögenswerts; null oder 0 löscht es. Standardmäßig wird die aktuelle Gebühr verwendet. Nicht für eine Korrektur der Anlageposition. minimum = 0 |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `price` | number | null Optional | Preis pro Einheit in der Währung des Vermögenswerts; null löscht es. Standardmäßig wird der aktuelle Preis verwendet. Nicht für eine Korrektur der Anlageposition. minimum = 0 |
| `quantity` | number Optional | Die Einheiten eines Handels (über Null) oder die Investitionsposition, die durch eine Korrektur festgelegt wird. Standardmäßig wird die aktuelle verwendet. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

- [MCP-Werkzeugreferenz](https://worthtrail.app/de/mcp/tools/)
- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Versionsverlauf für Portfolio und MCP](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
