[HTML](https://worthtrail.app/de/mcp/tools/access/)

# Änderungsprotokoll und Backups

Änderungsprotokoll und Backups – Berechtigungen, Parameter, Ergebnisse und Beispielaufrufe. Geprüft für v1.4.69. Beachten Sie die [Regeln zu Berechtigungen, Antworten, Fehlern und erneuten Aufrufen](https://worthtrail.app/de/mcp/tools/#protocol).

## Werkzeuge auf dieser Seite

- [`get_backup_status`](https://worthtrail.app/de/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/de/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/de/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/de/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält iCloud Verfügbarkeit, Backup-Zeitstempel und lokalen Änderungsstatus für die explizite Backup-Aktion.

Ergebnisfelder (sofern zutreffend) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Dieses Tool benötigt keine Eingabeparameter.

### Beispielaufruf · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lesen · Agent-Zugriff aktivieren und App entsperren

Die Antwort enthält aktuelle lokale Agentenänderungen und deren Rückgängigmachungsberechtigung.

Ergebnisfelder (sofern zutreffend) · `changes`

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Rückgängigmachen einer berechtigten Änderung. Durch das Rückgängigmachen selbst wird kein neuer umkehrbarer Protokolleintrag erstellt.

Ergebnisfelder (sofern zutreffend) · `status` · `preview`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- |
| `change_id` | string Erforderlich | Ab list_agent_changes. |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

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

Schreiben · Erfassung erlauben und Vorschau bestätigen

Dieses Tool zeigt eine Vorschau an, bevor es die folgende Änderung aufzeichnet: Senden eines Backups an die private iCloud-Datenbank. Ein neueres Cloud-Backup kann den Upload verhindern.

Ergebnisfelder (sofern zutreffend) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ und Pflichtangabe | Bedeutung, Vorgaben und Einschränkungen |
| --- | --- | --- | --- | --- |
| `confirmation` | string Optional | Der Code aus der Vorschau dieses Tools. Lassen Sie es weg, um die Vorschau zu erhalten. |

### Beispielaufruf · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Weiterführende Anleitungen

- [MCP-Werkzeugreferenz](https://worthtrail.app/de/mcp/tools/)
- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Versionsverlauf für Portfolio und MCP](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
