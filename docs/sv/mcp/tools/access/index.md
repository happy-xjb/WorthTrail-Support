[HTML](https://worthtrail.app/sv/mcp/tools/access/)

# Agentens ändringar och säkerhetskopior

Agentens ändringar och säkerhetskopior. Behörigheter, parametrar, resultat och exempel på anrop. Kontrollerat för v1.4.69. Läs om [behörigheter, svar, fel och nya försök](https://worthtrail.app/sv/mcp/tools/#protocol).

## Verktyg på den här sidan

- [`get_backup_status`](https://worthtrail.app/sv/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/sv/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/sv/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/sv/mcp/tools/access/#upload_backup)

## `get_backup_status`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller iCloud tillgänglighet, säkerhetskopieringstidsstämplar och lokal ändringsstatus för den explicita säkerhetskopieringsåtgärden.

Resultatfält (i tillämpliga fall) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Detta verktyg tar inga indataparametrar.

### Anropsexempel · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller de senaste ändringarna av lokala agenter och deras rätt att ångra dem.

Resultatfält (i tillämpliga fall) · `changes`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- |
| `limit` | integer Valfritt | Standard är 20. maximum = 200 / minimum = 1 |

### Anropsexempel · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: ångra en kvalificerad ändring. Ångra i sig skapar inte en ny reversibel loggpost.

Resultatfält (i tillämpliga fall) · `status` · `preview`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- |
| `change_id` | string Obligatoriskt | Från list_agent_changes. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: att skicka en säkerhetskopia till den privata iCloud-databasen. En nyare molnsäkerhetskopiering kan förhindra uppladdning.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Relaterade guider

- [Referens för MCP-verktyg](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik för portföljen och MCP](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
