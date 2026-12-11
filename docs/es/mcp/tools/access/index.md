[HTML](https://worthtrail.app/es/mcp/tools/access/)

# Cambios del agente y copias de seguridad

Cambios del agente y copias de seguridad. Permisos, parámetros, resultados y ejemplos de llamadas. Verificado para v1.4.69. Consulta las [reglas de permisos, respuestas, errores y reintentos](https://worthtrail.app/es/mcp/tools/#protocol).

## Herramientas de esta página

- [`get_backup_status`](https://worthtrail.app/es/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/es/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/es/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/es/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene iCloud disponibilidad, marcas de tiempo de respaldo y estado de cambio local para la acción de respaldo explícita.

Campos de resultados (según corresponda) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Esta herramienta no acepta parámetros de entrada.

### Ejemplo de llamada · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene cambios recientes de agentes locales y su elegibilidad para deshacer.

Campos de resultados (según corresponda) · `changes`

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

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: deshacer un cambio elegible. La operación de deshacer en sí no crea una nueva entrada de registro reversible.

Campos de resultados (según corresponda) · `status` · `preview`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- |
| `change_id` | string Requerido | Desde list_agent_changes. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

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

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: enviar una copia de seguridad a la base de datos privada iCloud. Una copia de seguridad en la nube más nueva puede impedir la carga.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Guías relacionadas

- [Referencia de herramientas MCP](https://worthtrail.app/es/mcp/tools/)
- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Historial de versiones de cartera y MCP](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
