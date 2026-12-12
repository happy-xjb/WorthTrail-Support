[HTML](https://worthtrail.app/no/mcp/tools/access/)

# Agentendringer og sikkerhetskopier

Agentendringer og sikkerhetskopier: tillatelser, parametere, resultater og eksempelkall. Verifisert mot v1.4.69. Les de [felles reglene for tillatelser, svar, feil og nye forsøk](https://worthtrail.app/no/mcp/tools/#protocol).

## Verktøy på denne siden

- [`get_backup_status`](https://worthtrail.app/no/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/no/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/no/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/no/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lesing · Agenttilgang aktivert og appen låst opp

Returnerer iCloud-tilgjengelighet, sikkerhetskopitidspunkter og lokal endringsstatus for manuell sikkerhetskopiering.

Resultatfelt (der det er aktuelt) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Ingen inndataparametere.

### Eksempelkall · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lesing · Agenttilgang aktivert og appen låst opp

Lister nylige lokale agentendringer og om de kan angres.

Resultatfelt (der det er aktuelt) · `changes`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `limit` | integer Valgfritt | Standard er 20. maximum = 200 / minimum = 1 |

### Eksempelkall · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av å angre en kvalifisert endring. Angring oppretter ikke en ny angrbar loggoppføring.

Resultatfelt (der det er aktuelt) · `status` · `preview`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `change_id` | string Påkrevd | Fra list_agent_changes. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av opplasting av en sikkerhetskopi til den private iCloud-databasen. En nyere skysikkerhetskopi kan hindre opplasting.

Resultatfelt (der det er aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardverdier og begrensninger |
| --- | --- | --- |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempelkall · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Relaterte guider

- [WorthTrail MCP-verktøyreferanse](https://worthtrail.app/no/mcp/tools/)
- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Versjonshistorikk](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
