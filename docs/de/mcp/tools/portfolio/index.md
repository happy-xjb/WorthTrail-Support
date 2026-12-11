[HTML](https://worthtrail.app/de/mcp/tools/portfolio/)

# Portfolio, Wertentwicklung und Snapshots

Portfolio, Wertentwicklung und Snapshots – Berechtigungen, Parameter, Ergebnisse und Beispielaufrufe. Geprüft für v1.4.69. Beachten Sie die [Regeln zu Berechtigungen, Antworten, Fehlern und erneuten Aufrufen](https://worthtrail.app/de/mcp/tools/#protocol).

## Werkzeuge auf dieser Seite

- [`create_snapshot`](https://worthtrail.app/de/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/de/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/de/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/de/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/de/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/de/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/de/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/de/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/de/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/de/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/de/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/de/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/de/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/de/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/de/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/de/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/de/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/de/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/de/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Speichern des heutigen manuellen Snapshots, Ersetzen eines früheren manuellen Datensatzes für heute.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Löschung nach Snapshot-IDs. Es kann nicht rückgängig gemacht werden. Der automatische Verlauf kann aufgefüllt werden.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- |
| `snapshot_ids` | array[string] Erforderlich | IDs von list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "delete_snapshots",
  "arguments": {
    "snapshot_ids": [
      "00000000-0000-4000-8000-000000000004"
    ]
  }
}
````

## `get_allocation`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält die Vermögenswerte und Verbindlichkeiten der Mitglieder, den Nettowert und die Gewichte für jedes Tag in einer Gruppe, einschließlich nicht markierter Elemente.

Ergebnisfelder (sofern zutreffend) · `tag_group` · `total_assets` · `groups`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `tag_group_id` | string Erforderlich | Ab list_tags. |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |

### Beispielaufruf · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält datierte Mengen, Preise, Kosten, Wert und ausstehende Dividenden für einen offenen, geschlossenen oder gelöschten Vermögenswert.

Ergebnisfelder (sofern zutreffend) · `asset_id` · `days` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Von list_positions, list_closed_positions oder einem Schnappschuss. |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |
| `end_date` | string Optional | Letzter Tag, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optional | Standardmäßig ist 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Zu überspringende Zeilen für die nächste Seite. Standardmäßig ist 0. minimum = 0 |
| `start_date` | string Optional | Erster Tag, inklusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Beispielaufruf · tools/call

````
{
  "name": "get_asset_history",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 30
  }
}
````

## `get_cost_basis`

Lesen · Agent-Zugriff aktivieren und App entsperren

Listet die Kosten und den Marktwert von Positionen mit erfassten Anschaffungskosten, ihre realisierten und nicht realisierten Gewinne oder Verluste sowie Gewinne oder Verluste aus geschlossenen Positionen auf.

Ergebnisfelder (sofern zutreffend) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |

### Beispielaufruf · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält Kalenderperioden mit Einnahmen, Rendite und Endwert, optional inklusive Beiträgen.

Ergebnisfelder (sofern zutreffend) · `period` · `scope` · `periods` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- |
| `asset_id` | string Optional | Wird verwendet, wenn scope = asset. |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |
| `end_date` | string Optional | Nur Zeiträume, die an oder vor diesem Tag beginnen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Optional | Listen Sie außerdem auf, welchen Beitrag jeder Vermögenswert und jede Verbindlichkeit geleistet hat. Bis zu 400 Zeiträume pro Anruf. |
| `limit` | integer Optional | Standardmäßig ist 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Zu überspringende Zeilen für die nächste Seite. Standardmäßig ist 0. minimum = 0 |
| `period` | string Optional | Standardwert: day. day · week · month · year |
| `scope` | string Optional | Der Standardwert ist net_worth. Geben Sie für asset asset_id für eine offene oder geschlossene Position an. Geben Sie für tag tag_group_id an. Um ein einzelnes Tag in dieser Gruppe auszuwählen, geben Sie auch tag_id ein. net_worth · total_assets · asset · tag |
| `start_date` | string Optional | Nur Zeiträume, die an oder nach diesem Tag beginnen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optional | Wird verwendet, wenn scope = tag. Rufen Sie die ID mit list_tags ab. |
| `tag_id` | string Optional | Geben Sie bei scope = tag die ID eines Tags in der Gruppe an oder lassen Sie dieses Feld weg, um die gesamte Gruppe auszuwählen. |

### Beispielaufruf · tools/call

````
{
  "name": "get_daily_earnings",
  "arguments": {
    "period": "month",
    "include_contributions": true,
    "limit": 12
  }
}
````

## `get_data_status`

Lesen · Agent-Zugriff aktivieren und App entsperren

Zeigt den Status der Marktpreise, die aktivierten Marktdatenquellen, Lücken in historischen Daten und den Fortschritt beim Schließen dieser Lücken an.

Ergebnisfelder (sofern zutreffend) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Dieses Tool benötigt keine Eingabeparameter.

### Beispielaufruf · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Lesen · Agent-Zugriff aktivieren und App entsperren

Zeigt den aktuellen und maximalen Rückgang sowie die Daten des Höchst-, Tiefst- und Erholungszeitraums für jeden Rückgang an.

Ergebnisfelder (sofern zutreffend) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string Erforderlich | 1W, 1M, 3M, 6M und 1Y enden jetzt; MTD und YTD beginnen mit dem Monat oder dem Jahr; ALL deckt die gesamte Geschichte ab; CUSTOM benötigt start_date und end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Optional | Wird verwendet, wenn scope = asset. |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |
| `end_date` | string Optional | Letzter Tag eines CUSTOM-Bereichs. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Optional | Geben Sie außerdem den Drawdown jedes Tages zurück. Standardmäßig ist false. |
| `scope` | string Optional | Der Standardwert ist net_worth. Geben Sie für asset asset_id für eine offene oder geschlossene Position an. Geben Sie für tag tag_group_id an. Um ein einzelnes Tag in dieser Gruppe auszuwählen, geben Sie auch tag_id ein. net_worth · total_assets · asset · tag |
| `start_date` | string Optional | Erster Tag einer CUSTOM-Reihe. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optional | Wird verwendet, wenn scope = tag. Rufen Sie die ID mit list_tags ab. |
| `tag_id` | string Optional | Geben Sie bei scope = tag die ID eines Tags in der Gruppe an oder lassen Sie dieses Feld weg, um die gesamte Gruppe auszuwählen. |

### Beispielaufruf · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Lesen · Agent-Zugriff aktivieren und App entsperren

Zeigt Wechselkurse gegenüber dem US-Dollar und der Basiswährung und identifiziert deren Quelle. Geben Sie ein Datum an, um gespeicherte historische Wechselkurse abzurufen.

Ergebnisfelder (sofern zutreffend) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string Optional | Ein vergangener Tag; die Kurse seines Tagesrekords. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Beispielaufruf · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält FIRE Annahmen, Umfang, Ziel, passives Einkommen und Fortschrittsschätzungen.

Ergebnisfelder (sofern zutreffend) · `settings` · `counted_scope` · `counted` · `passive_income`

Dieses Tool benötigt keine Eingabeparameter.

### Beispielaufruf · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Lesen · Agent-Zugriff aktivieren und App entsperren

Zeigt Nettovermögen, Vermögenswerte, Verbindlichkeiten, die Anzahl der Positionen sowie das Ergebnis der Positionen mit erfassten Anschaffungskosten.

Ergebnisfelder (sofern zutreffend) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |

### Beispielaufruf · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Lesen · Agent-Zugriff aktivieren und App entsperren

Zeigt die Anfangs- und Endbewertungen, die Wertveränderung und die Anlagerendite. Wenn die historischen Daten nicht ausreichen, können einige Felder null sein. Geben Sie für CUSTOM beide Daten an.

Ergebnisfelder (sofern zutreffend) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- |
| `range` | string Erforderlich | 1W, 1M, 3M, 6M und 1Y enden jetzt; MTD und YTD beginnen mit dem Monat oder dem Jahr; ALL deckt die gesamte Geschichte ab; CUSTOM benötigt start_date und end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Optional | Wird verwendet, wenn scope = asset. |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |
| `curve` | string Optional | Verwenden Sie value (Standard), um den Gesamtwert der ausgewählten Positionen darzustellen. Verwenden Sie earnings, um den kumulierten Gewinn oder Verlust seit dem ersten Tag darzustellen. value · earnings |
| `end_date` | string Optional | Letzter Tag eines CUSTOM-Bereichs. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Optional | Geben Sie außerdem jeden Diagrammpunkt zurück. Standardmäßig ist false. |
| `scope` | string Optional | Der Standardwert ist net_worth. Geben Sie für asset asset_id für eine offene oder geschlossene Position an. Geben Sie für tag tag_group_id an. Um ein einzelnes Tag in dieser Gruppe auszuwählen, geben Sie auch tag_id ein. net_worth · total_assets · asset · tag |
| `start_date` | string Optional | Erster Tag einer CUSTOM-Reihe. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optional | Wird verwendet, wenn scope = tag. Rufen Sie die ID mit list_tags ab. |
| `tag_id` | string Optional | Geben Sie bei scope = tag die ID eines Tags in der Gruppe an oder lassen Sie dieses Feld weg, um die gesamte Gruppe auszuwählen. |

### Beispielaufruf · tools/call

````
{
  "name": "get_performance",
  "arguments": {
    "range": "1M",
    "include_points": true
  }
}
````

## `get_snapshot_detail`

Lesen · Agent-Zugriff aktivieren und App entsperren

Zeigt die Positionen, ausstehenden Schulden und Wechselkurse im ausgewählten Snapshot, die Quellen seiner Preise und ob seine Daten vollständig sind.

Ergebnisfelder (sofern zutreffend) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |
| `date` | string Optional | Ein Tag; seine Tagesaufzeichnung wird verwendet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Optional | Eine Aufnahme von list_snapshot_records. |

### Beispielaufruf · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält datierte Nettovermögens-, Vermögens- und Verbindlichkeitswerte sowie die Anzahl der Quelltage. max_points steuert die Probenahme.

Ergebnisfelder (sofern zutreffend) · `currency` · `day_count` · `points`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |
| `end_date` | string Optional | Letzter Tag, inklusive. Der Standardwert ist heute. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Optional | Standardmäßig ist 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Optional | Erster Tag, inklusive. Standardmäßig wird der früheste Datensatz verwendet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Beispielaufruf · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält den gesamten Verbindlichkeitssaldo in der Berichtswährung und einzelne Verbindlichkeitsdatensätze.

Ergebnisfelder (sofern zutreffend) · `currency` · `total` · `liabilities`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |

### Beispielaufruf · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Lesen · Agent-Zugriff aktivieren und App entsperren

Listet offene Anlagepositionen und Geldkonten mit ihren IDs, Originalwährungen, Mengen, Bewertungen, Kosten, Portfoliogewichten und Tags auf. Verwenden Sie currency, um die Währung für die Berichtsbeträge auszuwählen.

Ergebnisfelder (sofern zutreffend) · `currency` · `as_of` · `positions`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- |
| `category` | string Optional | Nur Positionen dieser Kategorie. `custom` umfasst Bargeld, Einlagen und manuell bewertete Vermögenswerte. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |

### Beispielaufruf · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält datierte Datensatzkennungen und Quellen für Snapshot-Details oder Löschungen.

Ergebnisfelder (sofern zutreffend) · `currency` · `records`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `end_date` | string Optional | Letzter Tag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optional | Standardmäßig ist 100. maximum = 500 / minimum = 1 |
| `start_date` | string Optional | Erster Tag, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Beispielaufruf · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: die Umstellung der Berichtswährung des Portfolios.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Erforderlich | ISO-Währungscode 4217, z. B. USD oder CNY. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: eine Änderung an FIRE Annahmen. Verwenden Sie die jährlichen Ausgaben in der Basiswährung und die Zinssätze als Brüche.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `annual_contribution` | number | null Optional | Wird jedes Jahr in der Basiswährung hinzugefügt; null ist automatisch (was in den letzten zwölf Monaten von außen hereinkam). minimum = 0 |
| `annual_spending` | number Optional | Jährliche Ausgaben in der Basiswährung. exclusiveMinimum = 0 |
| `birth_year` | integer | null Optional | Planen Sie mit plan_to_age bis zu diesem Alter; beide null um allein anhand der Auszahlungsrate zu planen. |
| `expected_return` | number Optional | Jährliche Rendite als Bruchteil, nur für die Prognose. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Optional | Zählen Sie die Dividenden der nächsten zwölf Monate als passives Einkommen. |
| `include_interest` | boolean Optional | Zählen Sie die Festgeldzinsen der nächsten zwölf Monate als passives Einkommen. |
| `plan_to_age` | integer | null Optional | Zielalter für die Finanzprognose. Es muss über dem aktuellen Alter liegen. |
| `withdrawal_rate` | number Optional | Entnahmerate als Dezimalzahl. 0.04 entspricht der 4-Prozent-Regel. Verfügbar sind 0.03, 0.035, 0.04 und frei wählbare Raten. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Weiterführende Anleitungen

- [MCP-Werkzeugreferenz](https://worthtrail.app/de/mcp/tools/)
- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Versionsverlauf für Portfolio und MCP](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
