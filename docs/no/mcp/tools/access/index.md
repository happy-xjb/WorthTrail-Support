[HTML](https://worthtrail.app/no/mcp/tools/access/)

# Agentens endringer og sikkerhetskopier

Agentens endringer og sikkerhetskopier. Tillatelser, parametere, resultater og eksempler på kall. Kontrollert for v1.4.69. Les [reglene for tillatelser, svar, feil og nye forsøk](https://worthtrail.app/no/mcp/tools/#protocol).

## Verktøy på denne siden

- [`get_backup_status`](https://worthtrail.app/no/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/no/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/no/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/no/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder iCloud tilgjengelighet, sikkerhetskopieringstidsstempler og lokal endringsstatus for den eksplisitte sikkerhetskopieringshandlingen.

Resultatfelt (som aktuelt) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Dette verktøyet tar ingen inndataparametere.

### Eksempel på kall · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder nylige endringer i lokale agenter og deres berettigelse til å angre.

Resultatfelt (som aktuelt) · `changes`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- |
| `limit` | integer Valgfritt | Standard er 20. maximum = 200 / minimum = 1 |

### Eksempel på kall · tools/call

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: angre en kvalifisert endring. Selve angringen oppretter ikke en ny reversibel loggoppføring.

Resultatfelt (som aktuelt) · `status` · `preview`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- |
| `change_id` | string Obligatorisk | Fra list_agent_changes. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: sende inn en sikkerhetskopi til den private iCloud-databasen. En nyere skysikkerhetskopiering kan forhindre opplasting.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Relaterte veiledninger

- [Oversikt over MCP-verktøy](https://worthtrail.app/no/mcp/tools/)
- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Versjonshistorikk for porteføljen og MCP](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
