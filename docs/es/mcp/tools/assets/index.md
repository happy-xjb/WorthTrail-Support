[HTML](https://worthtrail.app/es/mcp/tools/assets/)

# Posiciones, cuentas y etiquetas

Posiciones, cuentas y etiquetas: permisos, parámetros, resultados y ejemplos de llamada. Verificado para v1.4.69. Consulta las [reglas compartidas sobre permisos, respuestas, errores y reintentos](https://worthtrail.app/es/mcp/tools/#protocol).

## Herramientas en esta página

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

Escritura · activar registro y confirmar la vista previa

Previsualiza la creación de una cuenta de efectivo con saldo inicial y divisa. Devuelve asset_id al confirmar.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `balance` | number Obligatorio | Saldo en esa moneda. |
| `currency` | string Obligatorio | Código de moneda ISO, como CNY o USD. |
| `name` | string Obligatorio | Nombre de la cuenta. maxLength = 100 / minLength = 1 |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza la creación de un activo valorado manualmente. Devuelve asset_id al confirmar.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `currency` | string Obligatorio | Código de moneda ISO. |
| `name` | string Obligatorio | Nombre del activo. maxLength = 100 / minLength = 1 |
| `price` | number Obligatorio | Valor actual por unidad. exclusiveMinimum = 0 |
| `quantity` | number Obligatorio | Unidades retenidas; 1 para un solo artículo. exclusiveMinimum = 0 |
| `average_cost` | number Opcional | Coste opcional por unidad. minimum = 0 |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `symbol` | string Opcional | Código corto opcional; El valor predeterminado es el nombre. maxLength = 20 |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza la apertura de una posición cotizada desde un resultado de búsqueda, señalando coincidencias existentes. Devuelve asset_id al confirmar.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `quantity` | number Obligatorio | Unidades retenidas. exclusiveMinimum = 0 |
| `result_id` | string Obligatorio | Desde search_assets, como yahooFinance-ETN. |
| `allow_duplicate` | boolean Opcional | El valor predeterminado es false, que rechaza una lista que ya se tiene. true agrega una posición separada del mismo listado, como una en otra cuenta. |
| `average_cost` | number Opcional | Coste promedio opcional por unidad en la moneda del activo. Sin él, no se rastrea ningún coste ni ganancia. Requerido con cash_account_id, donde es el precio de compra. minimum = 0 |
| `cash_account_id` | string Opcional | Opcional cuenta de efectivo en la misma moneda con la que se pagó. |
| `date` | string Opcional | Cuándo empezaste a tener el activo: ISO 8601 o YYYY-MM-DD para las 12:00 hora local. Por defecto ahora. |
| `fee` | number Opcional | Comisión de transacción de apertura opcional en la moneda del activo. Se suma a la base de costes iniciales y a la salida de efectivo. Requiere average_cost. minimum = 0 |
| `name` | string Opcional | Nombre opcional para mostrar en lugar del nombre del mercado. maxLength = 100 |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Valida hasta 50 posiciones cotizadas de apertura. Al confirmar devuelve asset_ids; una vista previa rechazada devuelve status rejected con detalles y sin código.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `items` | array[object] Obligatorio |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Obligatorio | Unidades retenidas. exclusiveMinimum = 0 |
| `items[].result_id` | string Obligatorio | Desde search_assets, como yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Opcional | El valor predeterminado es false, que rechaza una lista que ya se tiene. true agrega una posición separada del mismo listado, como una en otra cuenta. |
| `items[].average_cost` | number Opcional | Coste promedio opcional por unidad en la moneda del activo. Sin él, no se rastrea ningún coste ni ganancia. Requerido con cash_account_id, donde es el precio de compra. minimum = 0 |
| `items[].cash_account_id` | string Opcional | Opcional cuenta de efectivo en la misma moneda con la que se pagó. |
| `items[].date` | string Opcional | Cuándo empezaste a tener el activo: ISO 8601 o YYYY-MM-DD para las 12:00 hora local. Por defecto ahora. |
| `items[].fee` | number Opcional | Comisión de transacción de apertura opcional en la moneda del activo. Se suma a la base de costes iniciales y a la salida de efectivo. Requiere average_cost. minimum = 0 |
| `items[].name` | string Opcional | Nombre opcional para mostrar en lugar del nombre del mercado. maxLength = 100 |
| `items[].notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `items[].tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza el cierre total de una posición, con liquidación opcional en efectivo. La fecha de cierre debe ser posterior a las operaciones previas.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | Una posición abierta (ni efectivo ni depósito a plazo), desde list_positions. |
| `cash_account_id` | string Opcional | Cuenta de efectivo opcional en la misma moneda que recibe los ingresos. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `fee` | number Opcional | Comisión de transacción opcional para cerrar la posición, en la moneda de esa posición. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `price` | number Opcional | Precio por unidad; por defecto es el precio actual. minimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza la eliminación permanente de una posición, cuenta de efectivo o depósito a plazo junto con todo su historial.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | Desde list_positions. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza la eliminación de un precio manual identificado por su activo y su ID de registro.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | El activo valorado manualmente. |
| `record_id` | string Obligatorio | Desde list_asset_prices. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza la eliminación de un grupo y la retirada de sus etiquetas en posiciones y pasivos. No se puede deshacer.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `group_id` | string Obligatorio | Desde list_tags. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve el historial de precios y los ID de registro de un activo valorado manualmente.

Campos devueltos (según corresponda) · `asset` · `currency` · `current_price` · `prices`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | Un activo valorado manualmente, desde list_positions. |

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

Lectura · activar Acceso de agentes y desbloquear la app

Lista posiciones cerradas y depósitos a plazo liquidados con fecha de cierre y resultado realizado disponible.

Campos devueltos (según corresponda) · `positions` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve el historial paginado de activos y pasivos eliminados y registros asociados.

Campos devueltos (según corresponda) · `records` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve grupos de etiquetas, nombres e ID para agrupar por cuenta u otros criterios.

Campos devueltos (según corresponda) · `groups`

Sin parámetros de entrada.

### Ejemplo de llamada · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Escritura · activar registro y confirmar la vista previa

Previsualiza el registro de un precio unitario manual en una fecha. La valoración más reciente puede fijar el precio actual.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | Un activo valorado manualmente, desde list_positions. |
| `price` | number Obligatorio | Valor por unidad en la moneda del activo. exclusiveMinimum = 0 |
| `date` | string Opcional | El día, YYYY-MM-DD. Los valores predeterminados son hoy; no puede ser en el futuro o antes de que se añadira el activo. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza la creación o modificación de un grupo de etiquetas y el orden de sus etiquetas.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `name` | string Obligatorio | Nombre del grupo, como Cuenta o Riesgo. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Obligatorio | Las etiquetas del grupo, en orden. maxItems = 50 / minItems = 1 |
| `group_id` | string Opcional | Grupo opcional para editar, desde list_tags. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve instrumentos de mercado coincidentes e ID de resultado. Fuente y divisa acotan la búsqueda.

Campos devueltos (según corresponda) · `results`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `query` | string Obligatorio | Un símbolo o nombre, como AAPL, D o 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Opcional | Filtro de divisa opcional para los resultados de búsqueda. |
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

Escritura · activar registro y confirmar la vista previa

Previsualiza cambios en el nombre, etiquetas, nota o fecha de alta de una posición.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | Desde list_positions. |
| `added_date` | string Opcional | Cuándo comenzó a mantener el activo (inicio del saldo de una cuenta de efectivo), ISO 8601 o YYYY-MM-DD (mediodía, hora local). Puede moverse antes o después sólo hasta su primera operación o entrada de efectivo. Moverlo no mueve la operación que abrió la posición; cambia eso con update_transaction. |
| `name` | string Opcional | Nuevo nombre. Para un activo de mercado, una cadena vacía vuelve al nombre del mercado. maxLength = 100 |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza la edición de una posición cerrada recalculando la plusvalía realizada y el movimiento de efectivo vinculado.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | Una posición cerrada, desde list_closed_positions. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `fee` | number | null Opcional | Comisión de transacción de cierre actualizada en la moneda de la posición; pase null para borrar. Sólo se aplica cuando existe una operación de cierre. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `price` | number Opcional | Precio de cierre actualizado por unidad en la moneda de la posición. minimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

- [Referencia de herramientas MCP de WorthTrail](https://worthtrail.app/es/mcp/tools/)
- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Historial de versiones](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
