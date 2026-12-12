[HTML](https://worthtrail.app/nl/mcp/tools/access/)

# Agentwijzigingen en back-ups

Agentwijzigingen en back-ups – rechten, parameters, resultaten en voorbeeldaanroepen. Gecontroleerd voor v1.4.69. Lees de [gedeelde regels voor rechten, antwoorden, fouten en opnieuw proberen](https://worthtrail.app/nl/mcp/tools/#protocol).

## Tools op deze pagina

- [`get_backup_status`](https://worthtrail.app/nl/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/nl/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/nl/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/nl/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft iCloud-beschikbaarheid, back-uptijdstempels en lokale wijzigingsstatus voor handmatige back-ups terug.

Resultaatvelden (indien van toepassing) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Geen invoerparameters.

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lezen · Agenttoegang inschakelen en app ontgrendelen

Geeft recente lokale agentwijzigingen en hun mogelijkheid tot ongedaan maken terug.

Resultaatvelden (indien van toepassing) · `changes`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `limit` | integer Optioneel | Standaard ingesteld op 20. maximum = 200 / minimum = 1 |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het ongedaan maken van een geschikte wijziging. Ongedaan maken maakt zelf geen nieuwe logboekvermelding aan.

Resultaatvelden (indien van toepassing) · `status` · `preview`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `change_id` | string Verplicht | Vanaf list_agent_changes. |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Schrijven · vastleggen toestaan en voorvertoning bevestigen

Toont een voorvertoning voor het uploaden van een back-up naar de privé-iCloud-database. Een nieuwere cloudback-up kan het uploaden blokkeren.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `confirmation` | string Optioneel | De bevestigingscode uit de voorvertoning van deze tool. Laat weg om eerst de voorvertoning op te vragen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Gerelateerde gidsen

- [WorthTrail MCP-toolreferentie](https://worthtrail.app/nl/mcp/tools/)
- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Versiegeschiedenis](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
