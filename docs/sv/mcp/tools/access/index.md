[HTML](https://worthtrail.app/sv/mcp/tools/access/)

# Agentändringar och säkerhetskopior

Agentändringar och säkerhetskopior: behörigheter, parametrar, resultat och exempelanrop. Verifierad mot v1.4.69. Läs de [gemensamma reglerna för behörigheter, svar, fel och omförsök](https://worthtrail.app/sv/mcp/tools/#protocol).

## Verktyg på den här sidan

- [`get_backup_status`](https://worthtrail.app/sv/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/sv/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/sv/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/sv/mcp/tools/access/#upload_backup)

## `get_backup_status`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar iCloud-tillgänglighet, säkerhetskopietidpunkter och lokal ändringsstatus för manuell säkerhetskopiering.

Resultatfält (i förekommande fall) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Inga indataparametrar.

### Exempelanrop · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Läsning · Agentåtkomst aktiverad och appen upplåst

Listar senaste lokala agentändringar och om de kan ångras.

Resultatfält (i förekommande fall) · `changes`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `limit` | integer Valfri | Standard är 20. maximum = 200 / minimum = 1 |

### Exempelanrop · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar att ångra en behörig ändring. Ångra skapar ingen ny ångringsbar loggpost.

Resultatfält (i förekommande fall) · `status` · `preview`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `change_id` | string Obligatorisk | Från list_agent_changes. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar uppladdning av en säkerhetskopia till den privata iCloud-databasen. En nyare molnkopia kan hindra uppladdningen.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Relaterade guider

- [WorthTrail MCP-verktygsreferens](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
