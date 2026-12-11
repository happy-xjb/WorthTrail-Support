[HTML](https://worthtrail.app/da/mcp/tools/access/)

# Agentens ændringer og sikkerhedskopier

Agentens ændringer og sikkerhedskopier. Tilladelser, parametre, resultater og eksempler på kald. Kontrolleret for v1.4.69. Læs [reglerne for tilladelser, svar, fejl og nye forsøg](https://worthtrail.app/da/mcp/tools/#protocol).

## Værktøjer på denne side

- [`get_backup_status`](https://worthtrail.app/da/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/da/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/da/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/da/mcp/tools/access/#upload_backup)

## `get_backup_status`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder iCloud tilgængelighed, backup-tidsstempler og lokal ændringsstatus for den eksplicitte backuphandling.

Resultatfelter (hvis relevant) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Dette værktøj tager ingen inputparametre.

### Eksempel på kald · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder seneste lokale agentændringer og deres fortrydelsesberettigelse.

Resultatfelter (hvis relevant) · `changes`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- |
| `limit` | integer Valgfrit | Standard er 20. maximum = 200 / minimum = 1 |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: fortryder en kvalificeret ændring. Selve fortrydelsen opretter ikke en ny reversibel logpost.

Resultatfelter (hvis relevant) · `status` · `preview`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- |
| `change_id` | string Påkrævet | Fra list_agent_changes. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: indsendelse af en sikkerhedskopi til den private iCloud-database. En nyere cloud backup kan forhindre upload.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Relaterede vejledninger

- [Oversigt over MCP-værktøjer](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik for porteføljen og MCP](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
