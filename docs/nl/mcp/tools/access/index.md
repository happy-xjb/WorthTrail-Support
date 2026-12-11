[HTML](https://worthtrail.app/nl/mcp/tools/access/)

# Wijzigingen door de agent en back-ups

Wijzigingen door de agent en back-ups. Machtigingen, invoerparameters, resultaten en voorbeeldaanroepen. Gecontroleerd voor v1.4.69. Lees de [regels voor machtigingen, antwoorden, fouten en herhaalde verzoeken](https://worthtrail.app/nl/mcp/tools/#protocol).

## Tools op deze pagina

- [`get_backup_status`](https://worthtrail.app/nl/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/nl/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/nl/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/nl/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat iCloud beschikbaarheid, back-uptijdstempels en lokale wijzigingsstatus voor de expliciete back-upactie.

Resultaatvelden (indien van toepassing) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Deze tool gebruikt geen invoerparameters.

### Voorbeeldaanroep · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat recente wijzigingen in de lokale agent en de ongedaanmaking ervan.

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: een in aanmerking komende wijziging ongedaan maken. Het ongedaan maken zelf creëert geen nieuwe omkeerbare logboekinvoer.

Resultaatvelden (indien van toepassing) · `status` · `preview`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- |
| `change_id` | string Vereist | Vanaf list_agent_changes. |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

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

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het indienen van een back-up naar de privé iCloud database. Een nieuwere cloudback-up kan het uploaden voorkomen.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Gerelateerde handleidingen

- [Overzicht van MCP-tools](https://worthtrail.app/nl/mcp/tools/)
- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Versiegeschiedenis van de portefeuille en MCP](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
