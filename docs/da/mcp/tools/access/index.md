[HTML](https://worthtrail.app/da/mcp/tools/access/)

# Agentændringer og sikkerhedskopier

Agentændringer og sikkerhedskopier: tilladelser, parametre, resultater og eksempelkald. Verificeret mod v1.4.69. Læs de [fælles regler for tilladelser, svar, fejl og genforsøg](https://worthtrail.app/da/mcp/tools/#protocol).

## Værktøjer på denne side

- [`get_backup_status`](https://worthtrail.app/da/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/da/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/da/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/da/mcp/tools/access/#upload_backup)

## `get_backup_status`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer iCloud-tilgængelighed, sikkerhedskopitidspunkter og lokal ændringsstatus til manuel sikkerhedskopiering.

Resultatfelter (hvis relevant) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Ingen inputparametre.

### Eksempelkald · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Læsning · Agentadgang aktiveret, og appen låst op

Lister seneste lokale agentændringer, og om de kan fortrydes.

Resultatfelter (hvis relevant) · `changes`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `limit` | integer Valgfri | Standard er 20. maximum = 200 / minimum = 1 |

### Eksempelkald · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af at fortryde en berettiget ændring. Fortrydelse opretter ikke en ny fortrydelig logpost.

Resultatfelter (hvis relevant) · `status` · `preview`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `change_id` | string Påkrævet | Fra list_agent_changes. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af upload af en sikkerhedskopi til den private iCloud-database. En nyere skysikkerhedskopi kan blokere upload.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Relaterede guides

- [WorthTrail MCP-værktøjsreference](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
