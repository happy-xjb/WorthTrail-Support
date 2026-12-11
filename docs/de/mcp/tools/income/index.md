[HTML](https://worthtrail.app/de/mcp/tools/income/)

# Dividenden und Abgleich mit der Abrechnung

Dividenden und Abgleich mit der Abrechnung – Berechtigungen, Parameter, Ergebnisse und Beispielaufrufe. Geprüft für v1.4.69. Beachten Sie die [Regeln zu Berechtigungen, Antworten, Fehlern und erneuten Aufrufen](https://worthtrail.app/de/mcp/tools/#protocol).

## Werkzeuge auf dieser Seite

- [`get_dividend_forecast`](https://worthtrail.app/de/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/de/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/de/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/de/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/de/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/de/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/de/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/de/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/de/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/de/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/de/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/de/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält angekündigte und geschätzte Dividenden für die nächsten zwölf Monate, aufgeschlüsselt nach Monat, Auszahlung und Bestand.

Ergebnisfelder (sofern zutreffend) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Dieses Tool benötigt keine Eingabeparameter.

### Beispielaufruf · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält Einstellungen für die Dividendenbuchung auf Beteiligungsebene und Tag-Standard.

Ergebnisfelder (sofern zutreffend) · `basis_tag_group` · `defaults` · `holdings`

Dieses Tool benötigt keine Eingabeparameter.

### Beispielaufruf · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält Beträge und Bargeld zum Abrechnungsschluss sowie Differenzen zu den gelieferten Erwartungen.

Ergebnisfelder (sofern zutreffend) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `date` | string Erforderlich | Abschlusstag der Abrechnung, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Optional | Bargeld auf dieses Konto beschränken; ohne Tag, einschließlich der darüber abgewickelten Wertpapiere. |
| `expected_cash` | object Optional | Konto-ID zum erwarteten Endsaldo. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Optional | Asset-ID für erwartete Endeinheiten. Ausgelassene Positionen werden nicht verglichen. additionalProperties = {"type": "number"} |
| `limit` | integer Optional | Standardmäßig ist 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Optional | Zu überspringende Zeilen für die nächste Seite. Standardmäßig ist 0. minimum = 0 |
| `start_date` | string Optional | Erster Tag der unterstützenden Hauptbucheinträge, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Optional | Markieren Sie von list_tags. |
| `time_zone` | string Optional | IANA Zeitzone, z. B. America/New_York. Standardmäßig wird die Zeitzone für die Portfolioberichterstattung verwendet. |

### Beispielaufruf · tools/call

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

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält Anbieterdividendenereignisse und Beträge pro Einheit für Bestände.

Ergebnisfelder (sofern zutreffend) · `holdings`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Optional | Nur die Ereignisse dieses Assets. |

### Beispielaufruf · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält ausgelagerte Dividendendatensätze nach Ex-Datum, einschließlich Beträgen und Buchungsstatus.

Ergebnisfelder (sofern zutreffend) · `records` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- |
| `asset_id` | string Optional | Nur die Dividenden dieses Vermögenswerts. |
| `end_date` | string Optional | Ex-Dividende an oder vor diesem Tag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optional | Standardmäßig ist 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Zu überspringende Zeilen für die nächste Seite. Standardmäßig ist 0. minimum = 0 |
| `start_date` | string Optional | Ex-Dividende an oder nach diesem Tag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Optional |  pending · paid · ignored |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Anweisungskorrekturen zusammen. Eine stabile batch_id ermöglicht einen passenden Wiederholungsversuch. Die Wiederverwendung mit anderen Argumenten schlägt fehl.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `batch_id` | string Erforderlich | Eindeutige, stabile Anweisungs- oder Korrektur-ID. |
| `cash_entries` | array[object] Optional | — |
| `cash_entries[].amount` | number Erforderlich | — |
| `cash_entries[].date` | string Erforderlich | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `cash_entries[].cash_account_id` | string Optional | Geldkonto für eine neue Anpassung. |
| `cash_entries[].cash_entry_id` | string Optional | Vorhandene manuelle Bargeldanpassung zum Bearbeiten. |
| `cash_entries[].note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Optional | Eindeutige, stabile ID für eine erneute Anpassung. |
| `date` | string Optional | Stichtag des Kontoauszugs für die Bargeldvorschau. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Optional |  Bardividendenargumente ab update_dividend_record, ohne Bestätigung oder accept_provider_revision. |
| `dividends` | array[object] Optional | — |
| `dividends[].asset_id` | string Erforderlich | Offener oder geschlossener Betrieb. |
| `dividends[].ex_dividend_date` | string Erforderlich | Ex-Dividende-Datum, wie auf dem Kontoauszug angegeben. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Erforderlich |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Erforderlich | Zahlungsdatum wie auf der Abrechnung angegeben. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Erforderlich | Einzigartige, stabile Dividenden-ID. |
| `dividends[].withholding_amount` | number Erforderlich |  minimum = 0 |
| `dividends[].cash_account_id` | string Optional | Kassenkonto. Nur für Einkommen weglassen. |
| `dividends[].currency` | string Optional | Währung der Dividende. Standardmäßig gilt die Währung der Position. |
| `dividends[].eligible_quantity` | number Optional |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Optional | Vorhandene manuelle Anpassungen für Brutto, Quellensteuer und Gebühren, in dieser Reihenfolge. Nullbeine weglassen. |
| `dividends[].fees` | number Optional |  minimum = 0 |
| `dividends[].kind` | string Optional |  regular · special |
| `dividends[].record_id` | string Optional | Vorhandener Anbieterdatensatz, der bei Bedarf ersetzt werden soll. |
| `expected_cash` | object Optional | Geldkonto-ID zum erwarteten Endsaldo. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Optional | Ignorieren Sie unbearbeitete Anbieterdatensätze, deren Ex-Tag nach dem Börsenschluss liegt. Gilt für alle Bestände, sofern nicht tag_id angegeben ist. |
| `tag_id` | string Optional | Beschränken Sie betroffene Vermögenswerte und Konten auf diesen Tag ab list_tags. |
| `time_zone` | string Optional | Angabe IANA Zeitzone, z. B. America/New_York. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: eine genaue Abrechnung der Dividende mit Bruttobetrag, Quellensteuer und Gebühren, optional anstelle eines übereinstimmenden Anbieterdatensatzes.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Offener oder geschlossener Betrieb. |
| `ex_dividend_date` | string Erforderlich | Ex-Dividende-Datum, wie auf dem Kontoauszug angegeben. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Erforderlich |  exclusiveMinimum = 0 |
| `payment_date` | string Erforderlich | Zahlungsdatum wie auf der Abrechnung angegeben. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Erforderlich | Einzigartige, stabile Dividenden-ID. |
| `withholding_amount` | number Erforderlich |  minimum = 0 |
| `cash_account_id` | string Optional | Kassenkonto. Nur für Einkommen weglassen. |
| `currency` | string Optional | Währung der Dividende. Standardmäßig gilt die Währung der Position. |
| `eligible_quantity` | number Optional |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Optional | Vorhandene manuelle Anpassungen für Brutto, Quellensteuer und Gebühren, in dieser Reihenfolge. Nullbeine weglassen. |
| `fees` | number Optional |  minimum = 0 |
| `kind` | string Optional |  regular · special |
| `record_id` | string Optional | Vorhandener Anbieterdatensatz, der bei Bedarf ersetzt werden soll. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Auswahl der Tag-Gruppe, die die Dividendenstandards bestimmt.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tag_group_id` | string | null Erforderlich | Ab list_tags; null für keine. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Ignorieren oder Wiederherstellen eines Dividendendatensatzes.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `ignored` | boolean Erforderlich | — |
| `record_id` | string Erforderlich | Ab list_dividends. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Änderung der Standarddividendeneinstellungen für einen Tag oder nicht markierte Bestände.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- |
| `default_id` | string Erforderlich | Verwenden Sie eine Tag-ID aus der Gruppe, die die Dividendeneinstellungen bestimmt, oder das Literal untagged. Siehe get_dividend_settings. |
| `cash_accounts` | object Optional | Währungscode → Geldkonto-ID in dieser Währung oder null zum Löschen. Ausgelassene Währungen behalten ihre. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Optional |  cash · reinvested |
| `update_existing_records` | boolean Optional | Berechnen Sie auch vorhandene Datensätze zum vorherigen Tarif neu. Standardmäßig ist false. |
| `withholding_rate` | number | null Optional | Quellensteuersatz als Dezimalzahl. Verwenden Sie null für keine Quellensteuer. maximum = 1 / minimum = 0 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Bearbeiten der Daten, Buchungen oder Beträge einer Dividende. In den Kontoauszügen werden auch genaue Brutto-, Einbehaltungs- und Gebührenbeträge berücksichtigt.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `record_id` | string Erforderlich | Ab list_dividends. |
| `accept_provider_revision` | boolean Optional | Nehmen Sie stattdessen die neueren Werte der Datenquelle. nichts anderes passieren. |
| `amount_per_unit` | number Optional | Dividende pro Anteil vor Steuern, in der Währung des Datensatzes. minimum = 0 |
| `cash_account_id` | string | null Optional | Bei Bargeld: das Geldkonto, auf das es eingezahlt wird, in der Währung des Datensatzes; null erfasst es nur als Einkommen. Ein von der Anlagepositionseinstellung abweichender Beleg gilt nur für diesen Datensatz. |
| `eligible_quantity` | number Optional | Anteile, die am Ex-Dividendentag qualifiziert waren. minimum = 0 |
| `fees` | number Optional | Genaue Gebühren für eine Dividendenabrechnung. minimum = 0 |
| `gross_amount` | number Optional | Gesamtbruttodividende vor Abzügen, genau wie auf der Maklerabrechnung angegeben. exclusiveMinimum = 0 |
| `payment_date` | string Optional | Der Zahlungstag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Optional |  cash · reinvested |
| `reinvested_quantity` | number | null Optional | Geben Sie für reinvested an, wie viele Anteile mit der Dividende gekauft wurden. Verwenden Sie null, um die Menge aus dem Schlusskurs am Zahlungstag zu berechnen. exclusiveMinimum = 0 |
| `withholding_amount` | number Optional | Genauer Betrag der auf die Dividende einbehaltenen Steuern, wie auf der Maklerabrechnung angegeben. minimum = 0 |
| `withholding_rate` | number Optional | Quellensteuersatz als Dezimalzahl, z.B. 0.1 für 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Änderung der Dividendenbehandlung oder Quellensteuer für eine Anlageposition.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Eine Beteiligung mit Dividenden, ab get_dividend_settings. |
| `cash_account_id` | string | null Optional | Bei Bargeld: das Konto in der Währung der Anlageposition; null erfasst Dividenden nur als Einkommen. |
| `receipt_method` | string Optional |  cash · reinvested |
| `update_existing_records` | boolean Optional | Berechnen Sie auch vorhandene Datensätze zum vorherigen Tarif neu. Der Standardwert ist false (nur zukünftige Dividenden). |
| `withholding_rate` | number | null Optional | Quellensteuersatz als Dezimalzahl. Verwenden Sie null für keine Quellensteuer. maximum = 1 / minimum = 0 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Weiterführende Anleitungen

- [MCP-Werkzeugreferenz](https://worthtrail.app/de/mcp/tools/)
- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Versionsverlauf für Portfolio und MCP](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
