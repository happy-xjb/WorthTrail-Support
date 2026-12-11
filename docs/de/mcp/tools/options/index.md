[HTML](https://worthtrail.app/de/mcp/tools/options/)

# Optionskontrakte und Abwicklung

Optionskontrakte und Abwicklung – Berechtigungen, Parameter, Ergebnisse und Beispielaufrufe. Geprüft für v1.4.69. Beachten Sie die [Regeln zu Berechtigungen, Antworten, Fehlern und erneuten Aufrufen](https://worthtrail.app/de/mcp/tools/#protocol).

## Werkzeuge auf dieser Seite

- [`add_option_position`](https://worthtrail.app/de/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/de/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/de/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/de/mcp/tools/options/#search_option_chain)

## `add_option_position`

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: eine Long- oder Short-Position aus einem Suchergebnis oder bereitgestellten Vertragsbedingungen. Die Antwort enthält asset_id.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `premium` | number Erforderlich | Ausführungsprämie pro Aktie in der Vertragswährung. minimum = 0 |
| `quantity` | integer Erforderlich | Eine ganze Anzahl von Verträgen ungleich Null. Positiv = Long (Kauf zur Eröffnung), negativ = Short (Verkauf zur Eröffnung). |
| `cash_account_id` | string Optional | Optionales Geldkonto in der gleichen Währung. Lange Auszahlung (Menge × Prämie × Multiplikator + Gebühr); Short erhält (|Menge| × Prämie × Multiplikator − Gebühr). |
| `currency` | string Optional | ISO-Code der Vertragswährung bei manueller Eingabe. Standardmäßig ist USD. |
| `current_price` | number Optional | Optionale aktuelle Optionsprämie pro Aktie für manuell oder nachträglich eingegebene Verträge. Standardmäßig verwendet das Tool den Wert premium. minimum = 0 |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `expiration` | string Optional | Ablaufdatum YYYY-MM-DD (erforderlich, wenn result_id weggelassen wird). Für die historische Verfüllung sind vergangene Daten zulässig. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Optional | Optionale Eröffnungsprovision/-gebühr in der Vertragswährung. minimum = 0 |
| `multiplier` | number Optional | Vertragsmultiplikator (Anteile pro Vertrag) bei manueller Eingabe. Standardmäßig ist 100. exclusiveMinimum = 0 |
| `name` | string Optional | Optionale Überschreibung des Anzeigenamens. maxLength = 100 |
| `notes` | string Optional | Optionale Hinweise siehe WorthTrail. maxLength = 500 |
| `result_id` | string Optional | Ab search_option_chain für Verträge mit Live-Marktverfolgung. Bei manueller Eingabe von Vertragsfeldern weglassen. |
| `side` | string Optional | Verwenden Sie call für eine Call-Option oder put für eine Put-Option. Erforderlich, wenn Sie result_id weglassen. call · put |
| `strike` | number Optional | Ausübungspreis pro Aktie (erforderlich, wenn result_id weggelassen wird). exclusiveMinimum = 0 |
| `tags` | object Optional | Optionale Tags wie {"tag group": "tag"}, nach Name oder ID von list_tags; null löscht eine Gruppe und ausgelassene Gruppen behalten ihre Markierung. Mit save_tag_group wird zunächst eine Gruppe oder ein Tag erstellt, die/der noch nicht existiert. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Optional | Basissymbol (erforderlich, wenn result_id weggelassen wird), z. B. AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "add_option_position",
  "arguments": {
    "underlying": "AAPL",
    "expiration": "2027-01-15",
    "side": "put",
    "strike": 100,
    "currency": "USD",
    "quantity": -1,
    "premium": 2
  }
}
````

## `record_option_assignment`

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung erfasst: Zuteilung oder Ausübung, zugrunde liegende Lieferung und optionaler Barausgleich. Passen Sie den Basiswert und die Kontraktrichtung an.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Die offene Optionsposition, ab list_positions. |
| `adjust_stock_cost_by_premium` | boolean Optional | Beim Kauf von Aktien wird die Nettoprämie der Option in die Kostenbasis der Aktie einbezogen (IBKR-Konvention) und der realisierte Gewinn und Verlust der Option auf 0 gesetzt. Standardmäßig ist true. |
| `cash_account_id` | string Optional | Optionales Geldkonto in derselben Währung, das erworbene Aktien bezahlt oder Verkaufserlöse erhält. |
| `create_manual_underlying` | boolean Optional | Auf true setzen, um beim Kauf von Aktien ohne underlying_asset_id oder underlying_result_id einen manuell bewerteten Aktienbestand (keine Marktdatenquelle) zu erstellen. Standardmäßig ist false. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `kind` | string Optional | Der Standardwert ist assignment für Short-Optionspositionen und exercise für Long-Optionspositionen. assignment · exercise |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `stock_fee` | number Optional | Optionale Provision für die Lagerlieferungsstrecke. minimum = 0 |
| `underlying_asset_id` | string Optional | Bestehender offener Bestand der zugrunde liegenden Aktie, um Aktien hinzuzufügen oder Aktien zu verkaufen. Erforderlich beim Verkauf von Aktien; Übergeben Sie beim Kauf von Aktien eines von underlying_asset_id, underlying_result_id oder create_manual_underlying: true. |
| `underlying_result_id` | string Optional | Ab search_assets wird beim Kauf von Aktien eine neue, vom Markt verfolgte Aktienposition erstellt (genaue Börse und Datenquelle). |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "record_option_assignment",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "kind": "assignment",
    "underlying_asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_option_expiration`

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Schließung einer abgelaufenen Option wertlos, optional gegen Gebühr.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Erforderlich | Die offene Optionsposition, ab list_positions. |
| `date` | string Optional | Als es passierte: ISO 8601 (Ortszeit, wenn kein Versatz) oder YYYY-MM-DD für Mittag an diesem Tag. Der Standardwert ist „jetzt“. Kann nicht in der Zukunft liegen. |
| `fee` | number Optional | Optionale Ablauf-/Abwicklungsgebühr in der Vertragswährung. minimum = 0 |
| `note` | string Optional | Optionaler Hinweis in WorthTrail. maxLength = 500 |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "record_option_expiration",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "fee": 1
  }
}
````

## `search_option_chain`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält Optionsabläufe und passende Verträge für einen Basiswert mit Suchergebnis-IDs.

Ergebnisfelder (sofern zutreffend) · `underlying` · `expirations` · `contracts`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `underlying` | string Erforderlich | Basiswert-Tickersymbol, z. B. AMD, KO, META oder AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Optional | Optionales Ablaufdatum (YYYY-MM-DD). Lassen Sie es weg, die verfügbaren Abläufe und die nächste Kette aufzulisten. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Optional | Optionaler Filter für den maximalen Ausübungspreis. minimum = 0 |
| `min_strike` | number Optional | Optionaler Filter für den Mindestausübungspreis. minimum = 0 |
| `side` | string Optional | Um Optionsverträge zu filtern, verwenden Sie call oder put. call · put |
| `source` | string Optional | Optionsdatenquelle. Standardmäßig ist yahooFinance. yahooFinance · webull |

### Beispielaufruf · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## Weiterführende Anleitungen

- [MCP-Werkzeugreferenz](https://worthtrail.app/de/mcp/tools/)
- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Versionsverlauf für Portfolio und MCP](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
