[HTML](https://worthtrail.app/de/mcp/tools/assets/)

# Positionen, Konten und Tags

Positionen, Konten und Tags – Berechtigungen, Parameter, Rückgabewerte und Beispielaufrufe. Geprüft für v1.4.69. Beachten Sie die [gemeinsamen Regeln zu Berechtigungen, Antworten, Fehlern und Wiederholungen](https://worthtrail.app/de/mcp/tools/#protocol).

## Tools auf dieser Seite

- [`add_cash_account`](https://worthtrail.app/de/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/de/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/de/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/de/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/de/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/de/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/de/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/de/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/de/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/de/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/de/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/de/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/de/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/de/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/de/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/de/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/de/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Anlegen eines Verrechnungskontos mit Anfangssaldo und Währung. Liefert bei Bestätigung asset_id.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `balance` | number Erforderlich | Guthaben in dieser Währung. |
| `currency` | string Erforderlich | ISO-Währungscode, z. B. CNY oder USD. |
| `name` | string Erforderlich | Kontoname. maxLength = 100 / minLength = 1 |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `notes` | string Optional | Optionale Notizen, die in WorthTrail angezeigt werden. maxLength = 500 |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "add_cash_account",
  "arguments": {
    "name": "Broker A cash",
    "currency": "USD",
    "balance": 2500
  }
}
````

## `add_manual_asset`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Anlegen eines manuell bewerteten Vermögenswerts. Liefert bei Bestätigung asset_id.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `currency` | string Erforderlich | ISO-Währungscode. |
| `name` | string Erforderlich | Asset-Name. maxLength = 100 / minLength = 1 |
| `price` | number Erforderlich | Aktueller Wert pro Einheit. exclusiveMinimum = 0 |
| `quantity` | number Erforderlich | Gehaltene Einheiten; 1 für einen einzelnen Vermögenswert. exclusiveMinimum = 0 |
| `average_cost` | number Optional | Optionale Kosten pro Einheit. minimum = 0 |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `notes` | string Optional | Optionale Notizen, die in WorthTrail angezeigt werden. maxLength = 500 |
| `symbol` | string Optional | Optionaler Kurzcode; standardmäßig wird der Name verwendet. maxLength = 20 |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "add_manual_asset",
  "arguments": {
    "name": "Property",
    "currency": "USD",
    "quantity": 1,
    "price": 200000
  }
}
````

## `add_market_asset`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Anlegen einer börsengehandelten Position aus einem Suchergebnis, einschließlich Hinweisen auf bereits vorhandene Symbole. Liefert bei Bestätigung asset_id.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `quantity` | number Erforderlich | Einheiten gehalten. exclusiveMinimum = 0 |
| `result_id` | string Erforderlich | Von search_assets, z. B. yahooFinance-ETN. |
| `allow_duplicate` | boolean Optional | Der Standardwert ist false, wodurch ein bereits vorhandener Eintrag abgelehnt wird. true fügt eine separate Position desselben Eintrags hinzu, beispielsweise eine in einem anderen Konto. |
| `average_cost` | number Optional | Optionale durchschnittliche Kosten pro Einheit in der Währung des Vermögenswerts. Ohne sie werden weder Kosten noch Gewinn erfasst. Erforderlich bei cash_account_id, wobei es sich um den Kaufpreis handelt. minimum = 0 |
| `cash_account_id` | string Optional | Optionales Verrechnungskonto in derselben Währung, über das der Kauf bezahlt wurde. |
| `date` | string Optional | Als Sie begonnen haben, den Vermögenswert zu halten: ISO 8601 oder YYYY-MM-DD für Mittag Ortszeit. Der Standardwert ist „jetzt“. |
| `fee` | number Optional | Optionale Eröffnungstransaktionsgebühr in der Währung des Vermögenswerts. Erhöht die anfänglichen Kosten und den Mittelabfluss. Erfordert average_cost. minimum = 0 |
| `name` | string Optional | Optionaler Name, der anstelle des Marktnamens angezeigt wird. maxLength = 100 |
| `notes` | string Optional | Optionale Notizen, die in WorthTrail angezeigt werden. maxLength = 500 |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "add_market_asset",
  "arguments": {
    "result_id": "yahooFinance-ETN",
    "quantity": 5,
    "average_cost": 80
  }
}
````

## `add_market_assets`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Prüft bis zu 50 börsengehandelte Eröffnungspositionen. Bei Bestätigung werden asset_ids zurückgegeben; eine abgelehnte Vorschau liefert status rejected mit Positionsdetails ohne Code.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `items` | array[object] Erforderlich |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Erforderlich | Einheiten gehalten. exclusiveMinimum = 0 |
| `items[].result_id` | string Erforderlich | Von search_assets, z. B. yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Optional | Der Standardwert ist false, wodurch ein bereits vorhandener Eintrag abgelehnt wird. true fügt eine separate Position desselben Eintrags hinzu, beispielsweise eine in einem anderen Konto. |
| `items[].average_cost` | number Optional | Optionale durchschnittliche Kosten pro Einheit in der Währung des Vermögenswerts. Ohne sie werden weder Kosten noch Gewinn erfasst. Erforderlich bei cash_account_id, wobei es sich um den Kaufpreis handelt. minimum = 0 |
| `items[].cash_account_id` | string Optional | Optionales Verrechnungskonto in derselben Währung, über das der Kauf bezahlt wurde. |
| `items[].date` | string Optional | Als Sie begonnen haben, den Vermögenswert zu halten: ISO 8601 oder YYYY-MM-DD für Mittag Ortszeit. Der Standardwert ist „jetzt“. |
| `items[].fee` | number Optional | Optionale Eröffnungstransaktionsgebühr in der Währung des Vermögenswerts. Erhöht die anfänglichen Kosten und den Mittelabfluss. Erfordert average_cost. minimum = 0 |
| `items[].name` | string Optional | Optionaler Name, der anstelle des Marktnamens angezeigt wird. maxLength = 100 |
| `items[].notes` | string Optional | Optionale Notizen, die in WorthTrail angezeigt werden. maxLength = 500 |
| `items[].tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "add_market_assets",
  "arguments": {
    "items": [
      {
        "result_id": "yahooFinance-ETN",
        "quantity": 5,
        "average_cost": 80
      }
    ]
  }
}
````

## `close_position`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum vollständigen Schließen einer Position, optional mit Gutschrift auf einem Verrechnungskonto. Das Schlussdatum muss nach allen bisherigen Transaktionen liegen.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Eine offene Position (kein Verrechnungskonto und kein Festgeld), aus list_positions. |
| `cash_account_id` | string Optional | Optionales Verrechnungskonto in derselben Währung, auf dem der Erlös eingeht. |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `fee` | number Optional | Optionale Transaktionsgebühr für die Schließung der Position in der Währung dieser Position. minimum = 0 |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `price` | number Optional | Preis pro Einheit; Standardmäßig wird der aktuelle Preis verwendet. minimum = 0 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "close_position",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 130
  }
}
````

## `delete_asset`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum dauerhaften Löschen einer Position, eines Verrechnungskontos oder eines Festgelds samt gesamter Historie.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Aus list_positions. |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Löschen eines manuellen Kurses anhand von Positions- und Datensatz-ID.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Der manuell bewertete Vermögenswert. |
| `record_id` | string Erforderlich | Aus list_asset_prices. |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "delete_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "record_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `delete_tag_group`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Löschen einer Tag-Gruppe und zum Entfernen ihrer Tags aus allen Positionen und Verbindlichkeiten. Kann nicht rückgängig gemacht werden.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `group_id` | string Erforderlich | Aus list_tags. |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Lesen · Agent-Zugriff aktivieren und App entsperren

Liefert den Kursverlauf und die Datensatz-IDs eines manuell bewerteten Vermögenswerts.

Rückgabefelder (sofern zutreffend) · `asset` · `currency` · `current_price` · `prices`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Ein manuell bewerteter Vermögenswert aus list_positions. |

### Beispielaufruf · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Lesen · Agent-Zugriff aktivieren und App entsperren

Listet geschlossene Positionen und abgerechnete Festgelder mit Schlussdatum und verfügbarem realisiertem Ergebnis auf.

Rückgabefelder (sofern zutreffend) · `positions` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `end_date` | string Optional | An oder vor diesem Tag geschlossen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Optional | Standardmäßig ist 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Optional | Zu überspringende Zeilen für die nächste Seite. Standardmäßig ist 0. minimum = 0 |
| `start_date` | string Optional | An oder nach diesem Tag geschlossen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Beispielaufruf · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Lesen · Agent-Zugriff aktivieren und App entsperren

Liefert eine paginierte Übersicht gelöschter Vermögenswerte, Verbindlichkeiten und zugehöriger Einträge.

Rückgabefelder (sofern zutreffend) · `records` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `limit` | integer Optional | Standardmäßig ist 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Optional | Zu überspringende Zeilen für die nächste Seite. Standardmäßig ist 0. minimum = 0 |

### Beispielaufruf · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Lesen · Agent-Zugriff aktivieren und App entsperren

Liefert Tag-Gruppen, Tag-Namen und IDs zur Gruppierung nach Depot, Konto oder anderen Kriterien.

Rückgabefelder (sofern zutreffend) · `groups`

Keine Eingabeparameter.

### Beispielaufruf · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau für einen manuellen Stückpreis an einem bestimmten Datum. Die neueste Bewertung kann als aktueller Kurs übernommen werden.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Ein manuell bewerteter Vermögenswert aus list_positions. |
| `price` | number Erforderlich | Wert pro Einheit in der Währung des Vermögenswerts. exclusiveMinimum = 0 |
| `date` | string Optional | Der Tag, YYYY-MM-DD. Standardmäßig ist heute; darf nicht in der Zukunft oder vor dem Hinzufügen des Vermögenswerts liegen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "record_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 205000
  }
}
````

## `save_tag_group`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Anlegen oder Bearbeiten einer Tag-Gruppe und der Reihenfolge ihrer Tags.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `name` | string Erforderlich | Gruppenname, z. B. Konto oder Risiko. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Erforderlich | Die Tags der Gruppe in der Reihenfolge. maxItems = 50 / minItems = 1 |
| `group_id` | string Optional | Optionale zu bearbeitende Tag-Gruppe aus list_tags. |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "save_tag_group",
  "arguments": {
    "name": "Broker",
    "tags": [
      "Broker A",
      "Broker B"
    ]
  }
}
````

## `search_assets`

Lesen · Agent-Zugriff aktivieren und App entsperren

Liefert passende Marktinstrumente und Ergebnis-IDs. Datenquelle und Währung grenzen die Suche ein.

Rückgabefelder (sofern zutreffend) · `results`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `query` | string Erforderlich | Ein Symbol oder Name, z. B. AAPL, D oder 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Optional | Optionaler Währungsfilter für Suchergebnisse. |
| `source` | string Optional | Optionaler Datenquellenfilter, um nur diese Quelle zu durchsuchen. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Beispielaufruf · tools/call

````
{
  "name": "search_assets",
  "arguments": {
    "query": "AAPL",
    "currency": "USD"
  }
}
````

## `update_asset`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Ändern von Name, Tags, Notiz oder Eröffnungsdatum einer Position.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Aus list_positions. |
| `added_date` | string Optional | Als Sie begonnen haben, den Vermögenswert zu halten (der Saldobeginn eines Verrechnungskontos), ISO 8601 oder YYYY-MM-DD (Mittag Ortszeit). Es kann sich früher oder später bewegen, nur bis zu seinem ersten Handel oder Geldeintrag. Durch das Verschieben wird nicht der Trade verschoben, der die Position eröffnet hat; ändere das mit update_transaction. |
| `name` | string Optional | Neuer Name. Bei einem Marktwert geht eine leere Zeichenfolge auf den Marktnamen zurück. maxLength = 100 |
| `notes` | string Optional | Optionale Notizen, die in WorthTrail angezeigt werden. maxLength = 500 |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "update_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "name": "Broker A holding"
  }
}
````

## `update_closing_record`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Bearbeiten einer geschlossenen Position samt Neuberechnung des realisierten Ergebnisses und der verknüpften Kontobuchung.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `asset_id` | string Erforderlich | Eine geschlossene Position aus list_closed_positions. |
| `date` | string Optional | Zeitpunkt: ISO 8601 (Ortszeit ohne Zeitzonenversatz) oder YYYY-MM-DD für 12:00 Uhr mittags an diesem Tag. Standardmäßig der aktuelle Zeitpunkt. Darf nicht in der Zukunft liegen. |
| `fee` | number | null Optional | Aktualisierte Abschlusstransaktionsgebühr in der Währung der Position; Übergeben Sie null zum Löschen. Gilt nur, wenn ein Abschlussgeschäft vorliegt. minimum = 0 |
| `note` | string Optional | Optionale Notiz, die in WorthTrail angezeigt wird. maxLength = 500 |
| `price` | number Optional | Aktualisierter Schlusspreis pro Einheit in der Währung der Position. minimum = 0 |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Weiterführende Anleitungen

- [WorthTrail MCP-Tool-Referenz](https://worthtrail.app/de/mcp/tools/)
- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Versionsverlauf](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
