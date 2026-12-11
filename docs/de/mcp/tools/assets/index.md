[HTML](https://worthtrail.app/de/mcp/tools/assets/)

# Positionen, Konten und Tags

Positionen, Konten und Tags – Berechtigungen, Parameter, Ergebnisse und Beispielaufrufe. Geprüft für v1.4.69. Beachten Sie die [Regeln zu Berechtigungen, Antworten, Fehlern und erneuten Aufrufen](https://worthtrail.app/de/mcp/tools/#protocol).

## Werkzeuge auf dieser Seite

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung erfasst: ein Geldkonto mit einem Startsaldo und einer Währung. Ein Commit gibt asset_id zurück.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `balance` | number Erforderlich | Guthaben in dieser Währung. |
| `currency` | string Erforderlich | ISO-Währungscode, z. B. CNY oder USD. |
| `name` | string Erforderlich | Kontoname. maxLength = 100 / minLength = 1 |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `notes` | string Optional | Optionale Hinweise siehe WorthTrail. maxLength = 500 |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Erstellen eines manuell bewerteten Vermögenswerts. Die Antwort enthält asset_id beim Festschreiben.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Erforderlich | ISO-Währungscode. |
| `name` | string Erforderlich | Asset-Name. maxLength = 100 / minLength = 1 |
| `price` | number Erforderlich | Aktueller Wert pro Einheit. exclusiveMinimum = 0 |
| `quantity` | number Erforderlich | gehaltene Einheiten; 1 für einen einzelnen Artikel. exclusiveMinimum = 0 |
| `average_cost` | number Optional | Optionale Kosten pro Einheit. minimum = 0 |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `notes` | string Optional | Optionale Hinweise siehe WorthTrail. maxLength = 500 |
| `symbol` | string Optional | Optionaler Funktionscode; Standardmäßig wird der Name verwendet. maxLength = 20 |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Öffnen einer zitierten Position aus einem Suchergebnis, einschließlich vorhandener Symbolübereinstimmungen. Die Antwort enthält asset_id beim Festschreiben.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number Erforderlich | Einheiten gehalten. exclusiveMinimum = 0 |
| `result_id` | string Erforderlich | Von search_assets, z. B. yahooFinance-ETN. |
| `allow_duplicate` | boolean Optional | Der Standardwert ist false, wodurch ein bereits vorhandener Eintrag abgelehnt wird. true fügt eine separate Position desselben Eintrags hinzu, beispielsweise eine in einem anderen Konto. |
| `average_cost` | number Optional | Optionale durchschnittliche Kosten pro Einheit in der Währung des Vermögenswerts. Ohne sie werden weder Kosten noch Gewinn erfasst. Erforderlich bei cash_account_id, wobei es sich um den Kaufpreis handelt. minimum = 0 |
| `cash_account_id` | string Optional | Optionales Geldkonto in derselben Währung, in der es bezahlt wurde. |
| `date` | string Optional | Als Sie begonnen haben, den Vermögenswert zu halten: ISO 8601 oder YYYY-MM-DD für Mittag Ortszeit. Der Standardwert ist „jetzt“. |
| `fee` | number Optional | Optionale Eröffnungstransaktionsgebühr in der Währung des Vermögenswerts. Erhöht die anfänglichen Kosten und den Mittelabfluss. Erfordert average_cost. minimum = 0 |
| `name` | string Optional | Optionaler Name, der anstelle des Marktnamens angezeigt wird. maxLength = 100 |
| `notes` | string Optional | Optionale Hinweise siehe WorthTrail. maxLength = 500 |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Prüfungen vor der Erfassung von bis zu 50 notierten Eröffnungspositionen. Ein erfolgreicher Commit gibt asset_ids zurück. Eine abgelehnte Vorschau gibt den Status „Abgelehnt“ mit Artikeldetails und ohne Code zurück.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] Erforderlich |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Erforderlich | Einheiten gehalten. exclusiveMinimum = 0 |
| `items[].result_id` | string Erforderlich | Von search_assets, z. B. yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Optional | Der Standardwert ist false, wodurch ein bereits vorhandener Eintrag abgelehnt wird. true fügt eine separate Position desselben Eintrags hinzu, beispielsweise eine in einem anderen Konto. |
| `items[].average_cost` | number Optional | Optionale durchschnittliche Kosten pro Einheit in der Währung des Vermögenswerts. Ohne sie werden weder Kosten noch Gewinn erfasst. Erforderlich bei cash_account_id, wobei es sich um den Kaufpreis handelt. minimum = 0 |
| `items[].cash_account_id` | string Optional | Optionales Geldkonto in derselben Währung, in der es bezahlt wurde. |
| `items[].date` | string Optional | Als Sie begonnen haben, den Vermögenswert zu halten: ISO 8601 oder YYYY-MM-DD für Mittag Ortszeit. Der Standardwert ist „jetzt“. |
| `items[].fee` | number Optional | Optionale Eröffnungstransaktionsgebühr in der Währung des Vermögenswerts. Erhöht die anfänglichen Kosten und den Mittelabfluss. Erfordert average_cost. minimum = 0 |
| `items[].name` | string Optional | Optionaler Name, der anstelle des Marktnamens angezeigt wird. maxLength = 100 |
| `items[].notes` | string Optional | Optionale Hinweise siehe WorthTrail. maxLength = 500 |
| `items[].tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Schließung der gesamten Position, optionale Abwicklung in bar. Der Abschlusstermin muss frühere Geschäfte berücksichtigen.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Eine offene Position (kein Bargeld oder Festgeld), ab list_positions. |
| `cash_account_id` | string Optional | Optionales Geldkonto in der gleichen Währung, auf die der Erlös eingeht. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `fee` | number Optional | Optionale Transaktionsgebühr für die Schließung der Position in der Währung dieser Position. minimum = 0 |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `price` | number Optional | Preis pro Einheit; Standardmäßig wird der aktuelle Preis verwendet. minimum = 0 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: dauerhafte Löschung einer Anlageposition, eines Geldkontos oder einer Einlage und ihrer Historie.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Ab list_positions. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Löschen eines manuellen Preises, der durch seine Asset- und Datensatz-ID identifiziert wird.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Der manuell bewertete Vermögenswert. |
| `record_id` | string Erforderlich | Ab list_asset_prices. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Löschen einer Gruppe und Entfernen ihrer Tags aus Beständen und Verbindlichkeiten. Dies kann nicht rückgängig gemacht werden.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string Erforderlich | Ab list_tags. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Die Antwort enthält den Preisverlauf und Datensatz-IDs für einen manuell bewerteten Vermögenswert.

Ergebnisfelder (sofern zutreffend) · `asset` · `currency` · `current_price` · `prices`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Ein manuell bewerteter Vermögenswert, ab list_positions. |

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

Die Antwort enthält geschlossene Positionen und abgewickelte Einlagen mit Abschlussdaten und verfügbaren realisierten Ergebnissen.

Ergebnisfelder (sofern zutreffend) · `positions` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- |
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

Die Antwort enthält einen Seitenverlauf gelöschter Vermögenswerte und Verbindlichkeiten sowie zugehöriger Datensätze.

Ergebnisfelder (sofern zutreffend) · `records` · `next_offset`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- |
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

Die Antwort enthält Tag-Gruppen, Tag-Namen und IDs für Konten oder andere Gruppierungen.

Ergebnisfelder (sofern zutreffend) · `groups`

Dieses Tool benötigt keine Eingabeparameter.

### Beispielaufruf · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: einen manuellen Stückpreis an einem Datum. Die aktuelle Bewertung kann den aktuellen Preis festlegen.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Ein manuell bewerteter Vermögenswert, ab list_positions. |
| `price` | number Erforderlich | Wert pro Einheit in der Währung des Vermögenswerts. exclusiveMinimum = 0 |
| `date` | string Optional | Der Tag, YYYY-MM-DD. Standardmäßig ist heute; darf nicht in der Zukunft oder vor dem Hinzufügen des Vermögenswerts liegen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Erstellen oder Ändern einer Tag-Gruppe und ihrer geordneten Tags.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string Erforderlich | Gruppenname, z. B. Konto oder Risiko. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Erforderlich | Die Tags der Gruppe in der Reihenfolge. maxItems = 50 / minItems = 1 |
| `group_id` | string Optional | Optionale Gruppe zum Bearbeiten, ab list_tags. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Die Antwort enthält übereinstimmende Marktinstrumente und Ergebnis-IDs. Quelle und Währung grenzen die Suche ein.

Ergebnisfelder (sofern zutreffend) · `results`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- |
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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Änderung des Namens, der Tags, der Notiz oder des Hinzufügungsdatums einer Anlageposition.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Ab list_positions. |
| `added_date` | string Optional | Als Sie begonnen haben, den Vermögenswert zu halten (der Saldobeginn eines Geldkontos), ISO 8601 oder YYYY-MM-DD (Mittag Ortszeit). Es kann sich früher oder später bewegen, nur bis zu seinem ersten Handel oder Geldeintrag. Durch das Verschieben wird nicht der Trade verschoben, der die Position eröffnet hat; ändere das mit update_transaction. |
| `name` | string Optional | Neuer Name. Bei einem Marktwert geht eine leere Zeichenfolge auf den Marktnamen zurück. maxLength = 100 |
| `notes` | string Optional | Optionale Hinweise siehe WorthTrail. maxLength = 500 |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Bearbeiten einer geschlossenen Position und Neuberechnung des realisierten Gewinns und der damit verbundenen Barmittel.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Eine geschlossene Position, ab list_closed_positions. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `fee` | number | null Optional | Aktualisierte Abschlusstransaktionsgebühr in der Währung der Position; Übergeben Sie null zum Löschen. Gilt nur, wenn ein Abschlussgeschäft vorliegt. minimum = 0 |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `price` | number Optional | Aktualisierter Schlusspreis pro Einheit in der Währung der Position. minimum = 0 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

- [MCP-Werkzeugreferenz](https://worthtrail.app/de/mcp/tools/)
- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Versionsverlauf für Portfolio und MCP](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
