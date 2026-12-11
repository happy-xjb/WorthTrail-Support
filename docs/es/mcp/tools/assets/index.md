[HTML](https://worthtrail.app/es/mcp/tools/assets/)

# Posiciones, cuentas y etiquetas

Posiciones, cuentas y etiquetas. Permisos, parámetros, resultados y ejemplos de llamadas. Verificado para v1.4.69. Consulta las [reglas de permisos, respuestas, errores y reintentos](https://worthtrail.app/es/mcp/tools/#protocol).

## Herramientas de esta página

- [`add_cash_account`](https://worthtrail.app/es/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/es/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/es/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/es/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/es/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/es/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/es/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/es/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/es/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/es/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/es/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/es/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/es/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/es/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/es/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/es/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/es/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: una cuenta de efectivo con un saldo inicial y una moneda. Una confirmación devuelve asset_id.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `balance` | number Requerido | Saldo en esa moneda. |
| `currency` | string Requerido | Código de moneda ISO, como CNY o USD. |
| `name` | string Requerido | Nombre de la cuenta. maxLength = 100 / minLength = 1 |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "add_cash_account",
  "arguments": {
    "name": "Broker A cash",
    "currency": "USD",
    "balance": 2500
  }
}
````

## `add_manual_asset`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: crear un activo valorado manualmente. La respuesta contiene asset_id al confirmar.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Requerido | Código de moneda ISO. |
| `name` | string Requerido | Nombre del activo. maxLength = 100 / minLength = 1 |
| `price` | number Requerido | Valor actual por unidad. exclusiveMinimum = 0 |
| `quantity` | number Requerido | Unidades retenidas; 1 para un solo artículo. exclusiveMinimum = 0 |
| `average_cost` | number Opcional | Costo opcional por unidad. minimum = 0 |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `symbol` | string Opcional | Código corto opcional; El valor predeterminado es el nombre. maxLength = 20 |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "add_manual_asset",
  "arguments": {
    "name": "Property",
    "currency": "USD",
    "quantity": 1,
    "price": 200000
  }
}
````

## `add_market_asset`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: abrir una posición cotizada desde un resultado de búsqueda, incluidas las coincidencias de símbolos existentes. La respuesta contiene asset_id al confirmar.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number Requerido | Unidades retenidas. exclusiveMinimum = 0 |
| `result_id` | string Requerido | Desde search_assets, como yahooFinance-ETN. |
| `allow_duplicate` | boolean Opcional | El valor predeterminado es false, que rechaza una lista que ya se tiene. true agrega una posición separada del mismo listado, como una en otra cuenta. |
| `average_cost` | number Opcional | Costo promedio opcional por unidad en la moneda del activo. Sin él, no se rastrea ningún costo ni ganancia. Requerido con cash_account_id, donde es el precio de compra. minimum = 0 |
| `cash_account_id` | string Opcional | Opcional cuenta de efectivo en la misma moneda con la que se pagó. |
| `date` | string Opcional | Cuándo empezó a mantener el activo: ISO 8601 o YYYY-MM-DD para el mediodía, hora local. El valor predeterminado es ahora. |
| `fee` | number Opcional | Tarifa de transacción de apertura opcional en la moneda del activo. Se suma a la base de costos iniciales y a la salida de efectivo. Requiere average_cost. minimum = 0 |
| `name` | string Opcional | Nombre opcional para mostrar en lugar del nombre del mercado. maxLength = 100 |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "add_market_asset",
  "arguments": {
    "result_id": "yahooFinance-ETN",
    "quantity": 5,
    "average_cost": 80
  }
}
````

## `add_market_assets`

Escritura · requiere permiso de registro y confirmación de la vista previa

Verificaciones antes de registrar hasta 50 posiciones de apertura cotizadas. Una confirmación exitosa devuelve asset_ids. Una vista previa rechazada devuelve el estado rechazado con detalles del artículo y sin código.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] Requerido |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Requerido | Unidades retenidas. exclusiveMinimum = 0 |
| `items[].result_id` | string Requerido | Desde search_assets, como yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Opcional | El valor predeterminado es false, que rechaza una lista que ya se tiene. true agrega una posición separada del mismo listado, como una en otra cuenta. |
| `items[].average_cost` | number Opcional | Costo promedio opcional por unidad en la moneda del activo. Sin él, no se rastrea ningún costo ni ganancia. Requerido con cash_account_id, donde es el precio de compra. minimum = 0 |
| `items[].cash_account_id` | string Opcional | Opcional cuenta de efectivo en la misma moneda con la que se pagó. |
| `items[].date` | string Opcional | Cuándo empezó a mantener el activo: ISO 8601 o YYYY-MM-DD para el mediodía, hora local. El valor predeterminado es ahora. |
| `items[].fee` | number Opcional | Tarifa de transacción de apertura opcional en la moneda del activo. Se suma a la base de costos iniciales y a la salida de efectivo. Requiere average_cost. minimum = 0 |
| `items[].name` | string Opcional | Nombre opcional para mostrar en lugar del nombre del mercado. maxLength = 100 |
| `items[].notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `items[].tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "add_market_assets",
  "arguments": {
    "items": [
      {
        "result_id": "yahooFinance-ETN",
        "quantity": 5,
        "average_cost": 80
      }
    ]
  }
}
````

## `close_position`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: cerrar toda la posición y, opcionalmente, liquidar efectivo. Su fecha de cierre debe adaptarse a las operaciones anteriores.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Una posición abierta (ni efectivo ni depósito a plazo), desde list_positions. |
| `cash_account_id` | string Opcional | Cuenta de efectivo opcional en la misma moneda que recibe los ingresos. |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `fee` | number Opcional | Tarifa de transacción opcional para cerrar la posición, en la moneda de esa posición. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `price` | number Opcional | Precio por unidad; por defecto es el precio actual. minimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "close_position",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 130
  }
}
````

## `delete_asset`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: eliminación permanente de una posición de inversión, cuenta de efectivo o depósito y su historial.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Desde list_positions. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: eliminar un precio manual identificado por su activo y su ID de registro.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | El activo valorado manualmente. |
| `record_id` | string Requerido | Desde list_asset_prices. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "delete_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "record_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `delete_tag_group`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: eliminar un grupo y eliminar sus etiquetas de tenencias y pasivos. Esto no se puede deshacer.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string Requerido | Desde list_tags. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene el historial de precios y los ID de registro de un activo valorado manualmente.

Campos de resultados (según corresponda) · `asset` · `currency` · `current_price` · `prices`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Un activo valorado manualmente, desde list_positions. |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene posiciones cerradas y depósitos liquidados con fechas de cierre y resultados realizados disponibles.

Campos de resultados (según corresponda) · `positions` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- |
| `end_date` | string Opcional | Cerrado en o antes de este día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Opcional | El valor predeterminado es 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Opcional | Filas para saltar, para la página siguiente. El valor predeterminado es 0. minimum = 0 |
| `start_date` | string Opcional | Cerrado a partir de este día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene un historial paginado de activos y pasivos eliminados y registros asociados.

Campos de resultados (según corresponda) · `records` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- |
| `limit` | integer Opcional | El valor predeterminado es 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Opcional | Filas para saltar, para la página siguiente. El valor predeterminado es 0. minimum = 0 |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene grupos de etiquetas, nombres de etiquetas e ID de cuenta u otra agrupación.

Campos de resultados (según corresponda) · `groups`

Esta herramienta no acepta parámetros de entrada.

### Ejemplo de llamada · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: un precio unitario manual en una fecha. La última valoración puede fijar el precio actual.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Un activo valorado manualmente, desde list_positions. |
| `price` | number Requerido | Valor por unidad en la moneda del activo. exclusiveMinimum = 0 |
| `date` | string Opcional | El día, YYYY-MM-DD. Los valores predeterminados son hoy; no puede ser en el futuro o antes de que se agregara el activo. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 205000
  }
}
````

## `save_tag_group`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: crear o cambiar un grupo de etiquetas y sus etiquetas ordenadas.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string Requerido | Nombre del grupo, como Cuenta o Riesgo. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Requerido | Las etiquetas del grupo, en orden. maxItems = 50 / minItems = 1 |
| `group_id` | string Opcional | Grupo opcional para editar, desde list_tags. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "save_tag_group",
  "arguments": {
    "name": "Broker",
    "tags": [
      "Broker A",
      "Broker B"
    ]
  }
}
````

## `search_assets`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene instrumentos de mercado coincidentes e ID de resultados. La fuente y la moneda limitan la búsqueda.

Campos de resultados (según corresponda) · `results`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- |
| `query` | string Requerido | Un símbolo o nombre, como AAPL, D o 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Opcional | Filtro de moneda opcional en los resultados de búsqueda. |
| `source` | string Opcional | Filtro de fuente de datos opcional para buscar solo esa fuente. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Ejemplo de llamada · tools/call

````
{
  "name": "search_assets",
  "arguments": {
    "query": "AAPL",
    "currency": "USD"
  }
}
````

## `update_asset`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: cambiar el nombre, las etiquetas, la nota o la fecha de adición de una posición de inversión.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Desde list_positions. |
| `added_date` | string Opcional | Cuándo comenzó a mantener el activo (inicio del saldo de una cuenta de efectivo), ISO 8601 o YYYY-MM-DD (mediodía, hora local). Puede moverse antes o después sólo hasta su primera operación o entrada de efectivo. Moverlo no mueve la operación que abrió la posición; cambia eso con update_transaction. |
| `name` | string Opcional | Nuevo nombre. Para un activo de mercado, una cadena vacía vuelve al nombre del mercado. maxLength = 100 |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "update_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "name": "Broker A holding"
  }
}
````

## `update_closing_record`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: editar una posición cerrada y volver a calcular la ganancia realizada y el efectivo vinculado.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Una posición cerrada, desde list_closed_positions. |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `fee` | number | null Opcional | Tarifa de transacción de cierre actualizada en la moneda de la posición; pase null para borrar. Sólo se aplica cuando existe una operación de cierre. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `price` | number Opcional | Precio de cierre actualizado por unidad en la moneda de la posición. minimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Guías relacionadas

- [Referencia de herramientas MCP](https://worthtrail.app/es/mcp/tools/)
- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Historial de versiones de cartera y MCP](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
