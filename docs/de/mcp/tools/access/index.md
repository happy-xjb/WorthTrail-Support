[HTML](https://worthtrail.app/de/mcp/tools/access/)

# Änderungsprotokoll und Backups

Änderungsprotokoll und Backups – Berechtigungen, Parameter, Rückgabewerte und Beispielaufrufe. Geprüft für v1.4.69. Beachten Sie die [gemeinsamen Regeln zu Berechtigungen, Antworten, Fehlern und Wiederholungen](https://worthtrail.app/de/mcp/tools/#protocol).

## Tools auf dieser Seite

- [`get_backup_status`](https://worthtrail.app/de/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/de/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/de/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/de/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lesen · Agent-Zugriff aktivieren und App entsperren

Liefert iCloud-Verfügbarkeit, Zeitstempel vorhandener Backups und den lokalen Änderungsstatus für ein manuelles Backup.

Rückgabefelder (sofern zutreffend) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Keine Eingabeparameter.

### Beispielaufruf · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lesen · Agent-Zugriff aktivieren und App entsperren

Listet aktuelle lokale Agentenänderungen und deren Möglichkeit zum Rückgängigmachen auf.

Rückgabefelder (sofern zutreffend) · `changes`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `limit` | integer Optional | Standardmäßig ist 20. maximum = 200 / minimum = 1 |

### Beispielaufruf · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Rückgängigmachen einer berechtigten Änderung. Das Rückgängigmachen erzeugt keinen neuen Protokolleintrag.

Rückgabefelder (sofern zutreffend) · `status` · `preview`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `change_id` | string Erforderlich | Aus list_agent_changes. |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Schreiben · Schreibfreigabe und bestätigte Vorschau erforderlich

Zeigt eine Vorschau zum Hochladen eines Backups in die private iCloud-Datenbank. Ein neueres Cloud-Backup kann das Hochladen verhindern.

Rückgabefelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- |
| `confirmation` | string Optional | Bestätigungscode aus der Vorschau dieses Tools. Weglassen, um zuerst die Vorschau anzufordern. |

### Beispielaufruf · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Weiterführende Anleitungen

- [WorthTrail MCP-Tool-Referenz](https://worthtrail.app/de/mcp/tools/)
- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Versionsverlauf](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
