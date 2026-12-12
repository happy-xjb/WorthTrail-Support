[HTML](https://worthtrail.app/es/mcp/tools/access/)

# Cambios de agentes y copias de seguridad

Cambios de agentes y copias de seguridad: permisos, parámetros, resultados y ejemplos de llamada. Verificado para v1.4.69. Consulta las [reglas compartidas sobre permisos, respuestas, errores y reintentos](https://worthtrail.app/es/mcp/tools/#protocol).

## Herramientas en esta página

- [`get_backup_status`](https://worthtrail.app/es/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/es/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/es/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/es/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve la disponibilidad de iCloud, fechas de copias de seguridad y cambios locales pendientes para la copia manual.

Campos devueltos (según corresponda) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Sin parámetros de entrada.

### Ejemplo de llamada · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lectura · activar Acceso de agentes y desbloquear la app

Lista los cambios locales recientes de agentes y si pueden deshacerse.

Campos devueltos (según corresponda) · `changes`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `limit` | integer Opcional | El valor predeterminado es 20. maximum = 200 / minimum = 1 |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Escritura · activar registro y confirmar la vista previa

Previsualiza deshacer un cambio elegible. Deshacer no crea una nueva entrada reversible en el registro.

Campos devueltos (según corresponda) · `status` · `preview`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `change_id` | string Obligatorio | Desde list_agent_changes. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Escritura · activar registro y confirmar la vista previa

Previsualiza el envío de una copia de seguridad a tu base privada de iCloud. Una copia más reciente en la nube puede impedir la subida.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Guías relacionadas

- [Referencia de herramientas MCP de WorthTrail](https://worthtrail.app/es/mcp/tools/)
- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Historial de versiones](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
