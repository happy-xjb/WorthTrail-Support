[HTML](https://worthtrail.app/de/mcp/tools/portfolio/)

# Portfolio, Wertentwicklung und Snapshots

Portfolio, Wertentwicklung und Snapshots – Berechtigungen, Parameter, Rückgabewerte und Beispielaufrufe. Geprüft für v1.4.69. Beachten Sie die [gemeinsamen Regeln zu Berechtigungen, Antworten, Fehlern und Wiederholungen](https://worthtrail.app/de/mcp/tools/#protocol).

## Tools auf dieser Seite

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

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Speichern eines manuellen Snapshots für heute; ein früherer manueller Snapshot desselben Tages wird ersetzt.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Löschen von Snapshots anhand ihrer IDs. Dieser Vorgang kann nicht rückgängig gemacht werden; automatische Verläufe können neu befüllt werden.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `snapshot_ids` | array[string] Erforderlich | IDs aus list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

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

Liefert Vermögenswerte, Verbindlichkeiten, Nettowert und Gewichtung für jeden Tag einer Tag-Gruppe einschließlich ungetaggter Einträge.

Rückgabefelder (sofern zutreffend) · `tag_group` · `total_assets` · `groups`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `tag_group_id` | string Erforderlich | Aus list_tags. |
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

Liefert datierte Stückzahlen, Kurse, Einstandskosten, Marktwerte und ausstehende Dividenden für eine offene, geschlossene oder gelöschte Position.

Rückgabefelder (sofern zutreffend) · `asset_id` · `days` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Aus list_positions, list_closed_positions oder einem Snapshot. |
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

Listet alle Positionen mit erfassten Einstandskosten samt Kostenbasis, Marktwert, realisierten und nicht realisierten Ergebnissen sowie Ergebnissen aus geschlossenen Positionen auf.

Rückgabefelder (sofern zutreffend) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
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

Liefert Kalenderperioden mit Ergebnis, Rendite und Endwert, optional aufgeschlüsselt nach dem Beitrag einzelner Positionen und Verbindlichkeiten.

Rückgabefelder (sofern zutreffend) · `period` · `scope` · `periods` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Optional | Wird verwendet, wenn scope = asset. |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |
| `end_date` | string Optional | Nur Zeiträume, die an oder vor diesem Tag beginnen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Optional | Listet zusätzlich den Beitrag jeder Position und Verbindlichkeit auf. Bis zu 400 Perioden pro Aufruf. |
| `limit` | integer Optional | Standardmäßig ist 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Optional | Zu überspringende Zeilen für die nächste Seite. Standardmäßig ist 0. minimum = 0 |
| `period` | string Optional | Standardwert: day. day · week · month · year |
| `scope` | string Optional | Der Standardwert ist net_worth. Geben Sie für asset asset_id für eine offene oder geschlossene Position an. Geben Sie für tag tag_group_id an. Um ein einzelnes Tag in dieser Gruppe auszuwählen, geben Sie auch tag_id ein. net_worth · total_assets · asset · tag |
| `start_date` | string Optional | Nur Zeiträume, die an oder nach diesem Tag beginnen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optional | Bei scope = tag, aus list_tags. |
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

Liefert den Status der Kursaktualisierung, aktivierte Datenquellen, historische Lücken und den Fortschritt der Nachberechnung.

Rückgabefelder (sofern zutreffend) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Keine Eingabeparameter.

### Beispielaufruf · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Lesen · Agent-Zugriff aktivieren und App entsperren

Liefert den aktuellen und maximalen Drawdown sowie einzelne Rückgangsphasen mit Höchst-, Tiefst- und Erholungsdatum.

Rückgabefelder (sofern zutreffend) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `range` | string Erforderlich | 1W, 1M, 3M, 6M und 1Y enden jetzt; MTD und YTD beginnen mit dem Monat oder dem Jahr; ALL deckt die gesamte Geschichte ab; CUSTOM benötigt start_date und end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Optional | Wird verwendet, wenn scope = asset. |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |
| `end_date` | string Optional | Letzter Tag eines CUSTOM-Bereichs. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Optional | Gibt zusätzlich den täglichen Drawdown zurück. Standardwert: false. |
| `scope` | string Optional | Der Standardwert ist net_worth. Geben Sie für asset asset_id für eine offene oder geschlossene Position an. Geben Sie für tag tag_group_id an. Um ein einzelnes Tag in dieser Gruppe auszuwählen, geben Sie auch tag_id ein. net_worth · total_assets · asset · tag |
| `start_date` | string Optional | Erster Tag einer CUSTOM-Reihe. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optional | Bei scope = tag, aus list_tags. |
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

Liefert Wechselkurse je USD und in der Basiswährung samt Quellenangabe. Mit einem Datum werden historische Kurse dieses Tages abgerufen.

Rückgabefelder (sofern zutreffend) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `date` | string Optional | Ein vergangener Tag; es werden die Wechselkurse aus dem Tageseintrag dieses Datums verwendet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Beispielaufruf · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Lesen · Agent-Zugriff aktivieren und App entsperren

Liefert FIRE-Annahmen, Betrachtungsumfang, Zielvermögen, passives Einkommen und Fortschrittsschätzungen.

Rückgabefelder (sofern zutreffend) · `settings` · `counted_scope` · `counted` · `passive_income`

Keine Eingabeparameter.

### Beispielaufruf · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Lesen · Agent-Zugriff aktivieren und App entsperren

Liefert Nettovermögen, Vermögenswerte, Verbindlichkeiten, Positionsanzahl sowie Gewinne und Verluste der Positionen mit erfassten Einstandskosten.

Rückgabefelder (sofern zutreffend) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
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

Liefert Anfangs- und Endwert, Wertveränderung und Anlagerendite. Bei unzureichender Historie können einzelne Felder null sein. Für CUSTOM sind beide Daten erforderlich.

Rückgabefelder (sofern zutreffend) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `range` | string Erforderlich | 1W, 1M, 3M, 6M und 1Y enden jetzt; MTD und YTD beginnen mit dem Monat oder dem Jahr; ALL deckt die gesamte Geschichte ab; CUSTOM benötigt start_date und end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Optional | Wird verwendet, wenn scope = asset. |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |
| `curve` | string Optional | Verwenden Sie value (Standard), um den Gesamtwert der ausgewählten Positionen darzustellen. Verwenden Sie earnings, um den kumulierten Gewinn oder Verlust seit dem ersten Tag darzustellen. value · earnings |
| `end_date` | string Optional | Letzter Tag eines CUSTOM-Bereichs. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Optional | Geben Sie außerdem jeden Diagrammpunkt zurück. Standardmäßig ist false. |
| `scope` | string Optional | Der Standardwert ist net_worth. Geben Sie für asset asset_id für eine offene oder geschlossene Position an. Geben Sie für tag tag_group_id an. Um ein einzelnes Tag in dieser Gruppe auszuwählen, geben Sie auch tag_id ein. net_worth · total_assets · asset · tag |
| `start_date` | string Optional | Erster Tag einer CUSTOM-Reihe. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Optional | Bei scope = tag, aus list_tags. |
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

Liefert Positionen, Verbindlichkeiten, Wechselkurse, Kursquellen und Vollständigkeit eines einzelnen Snapshots.

Rückgabefelder (sofern zutreffend) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `currency` | string Optional | ISO-Währungscode zum Melden von Beträgen. Standardmäßig ist die Basiswährung des Benutzers. |
| `date` | string Optional | Ein Datum; es wird der Tageseintrag dieses Datums verwendet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Optional | Ein Eintrag aus list_snapshot_records. |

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

Liefert datierte Nettovermögens-, Vermögens- und Verbindlichkeitswerte sowie die Anzahl der zugrunde liegenden Tage. max_points begrenzt die Anzahl der zurückgegebenen Datenpunkte.

Rückgabefelder (sofern zutreffend) · `currency` · `day_count` · `points`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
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

Liefert die gesamten Verbindlichkeiten in der Berichtswährung sowie alle einzelnen Verbindlichkeitseinträge.

Rückgabefelder (sofern zutreffend) · `currency` · `total` · `liabilities`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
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

Listet offene Positionen und Verrechnungskonten mit IDs, Originalwährung, Stückzahl, Marktwert, Einstandskosten, Gewichtung und Tags auf. Mit currency legen Sie die Berichtswährung fest.

Rückgabefelder (sofern zutreffend) · `currency` · `as_of` · `positions`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `category` | string Optional | Nur Positionen dieser Kategorie. `custom` umfasst Verrechnungskonten, Festgelder und manuell bewertete Vermögenswerte. stock · bond · option · future · fund · crypto · custom |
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

Listet datierte Snapshot-IDs und Quellen für Detailabfragen oder das Löschen von Snapshots auf.

Rückgabefelder (sofern zutreffend) · `currency` · `records`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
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

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Ändern der Berichtswährung des Portfolios.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `currency` | string Erforderlich | ISO-Währungscode 4217, z. B. USD oder CNY. |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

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

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau für Änderungen an den FIRE-Annahmen. Geben Sie jährliche Ausgaben in der Basiswährung und Prozentsätze als Dezimalbrüche an.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `annual_contribution` | number | null Optional | Wird jedes Jahr in der Basiswährung hinzugefügt; null ist automatisch (was in den letzten zwölf Monaten von außen hereinkam). minimum = 0 |
| `annual_spending` | number Optional | Jährliche Ausgaben in der Basiswährung. exclusiveMinimum = 0 |
| `birth_year` | integer | null Optional | Planen Sie mit plan_to_age bis zu diesem Alter; beide null um allein anhand der Auszahlungsrate zu planen. |
| `expected_return` | number Optional | Jährliche Rendite als Bruchteil, nur für die Prognose. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Optional | Zählen Sie die Dividenden der nächsten zwölf Monate als passives Einkommen. |
| `include_interest` | boolean Optional | Zählen Sie die Festgeldzinsen der nächsten zwölf Monate als passives Einkommen. |
| `plan_to_age` | integer | null Optional | Zielalter für die Finanzprognose. Es muss über dem aktuellen Alter liegen. |
| `withdrawal_rate` | number Optional | Entnahmerate als Dezimalzahl. 0.04 entspricht der 4-Prozent-Regel. Verfügbar sind 0.03, 0.035, 0.04 und frei wählbare Raten. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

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

- [WorthTrail MCP-Tool-Referenz](https://worthtrail.app/de/mcp/tools/)
- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Versionsverlauf](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
