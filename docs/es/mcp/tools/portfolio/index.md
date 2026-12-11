[HTML](https://worthtrail.app/es/mcp/tools/portfolio/)

# Cartera, rendimiento y capturas

Cartera, rendimiento y capturas. Permisos, parámetros, resultados y ejemplos de llamadas. Verificado para v1.4.69. Consulta las [reglas de permisos, respuestas, errores y reintentos](https://worthtrail.app/es/mcp/tools/#protocol).

## Herramientas de esta página

- [`create_snapshot`](https://worthtrail.app/es/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/es/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/es/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/es/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/es/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/es/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/es/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/es/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/es/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/es/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/es/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/es/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/es/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/es/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/es/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/es/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/es/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/es/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/es/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: guardar la instantánea manual de hoy y reemplazar un registro manual anterior para hoy.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: eliminación por ID de instantánea. No se puede deshacer. El historial automático se puede recargar.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- |
| `snapshot_ids` | array[string] Requerido | Identificadores de list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "delete_snapshots",
  "arguments": {
    "snapshot_ids": [
      "00000000-0000-4000-8000-000000000004"
    ]
  }
}
````

## `get_allocation`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene activos y pasivos de los miembros, valor neto y pesos para cada etiqueta en un grupo, incluidos los elementos sin etiquetar.

Campos de resultados (según corresponda) · `tag_group` · `total_assets` · `groups`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `tag_group_id` | string Requerido | Desde list_tags. |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene cantidades fechadas, precios, costos, valores y dividendos pendientes para un activo abierto, cerrado o eliminado.

Campos de resultados (según corresponda) · `asset_id` · `days` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Desde list_positions, list_closed_positions o una instantánea. |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |
| `end_date` | string Opcional | Último día, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Opcional | El valor predeterminado es 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Filas para saltar, para la página siguiente. El valor predeterminado es 0. minimum = 0 |
| `start_date` | string Opcional | Primer día, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_asset_history",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 30
  }
}
````

## `get_cost_basis`

Lectura · requiere acceso de agentes y la app desbloqueada

Enumera el costo y el valor de mercado de las posiciones con un costo de compra registrado, sus ganancias o pérdidas realizadas y no realizadas, y las ganancias o pérdidas de posiciones cerradas.

Campos de resultados (según corresponda) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene períodos calendario con ganancias, retorno y valor final, incluyendo opcionalmente contribuciones.

Campos de resultados (según corresponda) · `period` · `scope` · `periods` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- |
| `asset_id` | string Opcional | Se utiliza cuando scope = asset. |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |
| `end_date` | string Opcional | Sólo períodos que comiencen en o antes de este día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Opcional | También enumere lo que aportó cada activo y pasivo. Hasta 400 periodos por llamada. |
| `limit` | integer Opcional | El valor predeterminado es 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Filas para saltar, para la página siguiente. El valor predeterminado es 0. minimum = 0 |
| `period` | string Opcional | Valor predeterminado: day. day · week · month · year |
| `scope` | string Opcional | El valor predeterminado es net_worth. Para asset, proporcione asset_id para una posición abierta o cerrada. Para tag, proporcione tag_group_id. Para seleccionar una sola etiqueta en ese grupo, proporcione también tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Opcional | Sólo períodos que comiencen a partir de este día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Opcional | Se utiliza cuando scope = tag. Recupera la identificación con list_tags. |
| `tag_id` | string Opcional | Cuando scope = tag, especifique el ID de una etiqueta en el grupo u omita este campo para seleccionar todo el grupo. |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_daily_earnings",
  "arguments": {
    "period": "month",
    "include_contributions": true,
    "limit": 12
  }
}
````

## `get_data_status`

Lectura · requiere acceso de agentes y la app desbloqueada

Muestra el estado de los precios de mercado, las fuentes de datos de mercado habilitadas, las lagunas en los datos históricos y el progreso para llenar esas lagunas.

Campos de resultados (según corresponda) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Esta herramienta no acepta parámetros de entrada.

### Ejemplo de llamada · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Lectura · requiere acceso de agentes y la app desbloqueada

Muestra la reducción actual y máxima y las fechas del pico, el mínimo y la recuperación de cada caída.

Campos de resultados (según corresponda) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string Requerido | 1W, 1M, 3M, 6M y 1Y terminan ahora; MTD y YTD comienzan en el mes o año; ALL cubre toda la historia; CUSTOM necesita start_date y end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Opcional | Se utiliza cuando scope = asset. |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |
| `end_date` | string Opcional | Último día de un rango CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Opcional | También devuelve la reducción de cada día. El valor predeterminado es false. |
| `scope` | string Opcional | El valor predeterminado es net_worth. Para asset, proporcione asset_id para una posición abierta o cerrada. Para tag, proporcione tag_group_id. Para seleccionar una sola etiqueta en ese grupo, proporcione también tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Opcional | Primer día de un rango CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Opcional | Se utiliza cuando scope = tag. Recupera la identificación con list_tags. |
| `tag_id` | string Opcional | Cuando scope = tag, especifique el ID de una etiqueta en el grupo u omita este campo para seleccionar todo el grupo. |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Lectura · requiere acceso de agentes y la app desbloqueada

Muestra los tipos de cambio frente al dólar estadounidense y la moneda base e identifica su fuente. Especifique una fecha para recuperar los tipos de cambio históricos almacenados.

Campos de resultados (según corresponda) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string Opcional | Un día pasado; las tarifas de su récord diario. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene FIRE supuestos, alcance, objetivo, ingresos pasivos y estimaciones de progreso.

Campos de resultados (según corresponda) · `settings` · `counted_scope` · `counted` · `passive_income`

Esta herramienta no acepta parámetros de entrada.

### Ejemplo de llamada · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Lectura · requiere acceso de agentes y la app desbloqueada

Muestra el patrimonio neto, los activos, las deudas, el número de posiciones y el resultado de las posiciones con coste de adquisición registrado.

Campos de resultados (según corresponda) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Lectura · requiere acceso de agentes y la app desbloqueada

Muestra las valoraciones inicial y final, el cambio de valor y el retorno de la inversión. Si los datos históricos son insuficientes, algunos campos pueden ser null. Para CUSTOM, especifique ambas fechas.

Campos de resultados (según corresponda) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- |
| `range` | string Requerido | 1W, 1M, 3M, 6M y 1Y terminan ahora; MTD y YTD comienzan en el mes o año; ALL cubre toda la historia; CUSTOM necesita start_date y end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Opcional | Se utiliza cuando scope = asset. |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |
| `curve` | string Opcional | Utilice value (predeterminado) para trazar el valor total de las posiciones seleccionadas. Utilice earnings para trazar las ganancias o pérdidas acumuladas desde el primer día. value · earnings |
| `end_date` | string Opcional | Último día de un rango CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Opcional | También devuelve cada punto del gráfico. El valor predeterminado es false. |
| `scope` | string Opcional | El valor predeterminado es net_worth. Para asset, proporcione asset_id para una posición abierta o cerrada. Para tag, proporcione tag_group_id. Para seleccionar una sola etiqueta en ese grupo, proporcione también tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Opcional | Primer día de un rango CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Opcional | Se utiliza cuando scope = tag. Recupera la identificación con list_tags. |
| `tag_id` | string Opcional | Cuando scope = tag, especifique el ID de una etiqueta en el grupo u omita este campo para seleccionar todo el grupo. |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_performance",
  "arguments": {
    "range": "1M",
    "include_points": true
  }
}
````

## `get_snapshot_detail`

Lectura · requiere acceso de agentes y la app desbloqueada

Muestra las posiciones, deudas pendientes y tipos de cambio en la instantánea seleccionada, las fuentes de sus precios y si sus datos están completos.

Campos de resultados (según corresponda) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |
| `date` | string Opcional | Un día; se utiliza su registro diario. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Opcional | Un registro de list_snapshot_records. |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene valores de patrimonio neto, activos y pasivos fechados y el recuento de días de origen. max_points controla el muestreo.

Campos de resultados (según corresponda) · `currency` · `day_count` · `points`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |
| `end_date` | string Opcional | Último día, inclusive. Los valores predeterminados son hoy. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Opcional | El valor predeterminado es 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Opcional | Primer día, inclusive. El valor predeterminado es el registro más antiguo. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene el saldo total del pasivo en la moneda de informe y los registros de pasivo individuales.

Campos de resultados (según corresponda) · `currency` · `total` · `liabilities`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Lectura · requiere acceso de agentes y la app desbloqueada

Enumera posiciones de inversión abiertas y cuentas de efectivo con sus identificaciones, monedas originales, cantidades, valoraciones, costos, pesos de cartera y etiquetas. Utilice currency para seleccionar la moneda para informar los montos.

Campos de resultados (según corresponda) · `currency` · `as_of` · `positions`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- |
| `category` | string Opcional | Sólo posiciones de esta categoría. `custom` cubre efectivo, depósitos y activos valorados manualmente. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene identificadores de registros fechados y fuentes para detalles o eliminación de instantáneas.

Campos de resultados (según corresponda) · `currency` · `records`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `end_date` | string Opcional | Último día, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Opcional | El valor predeterminado es 100. maximum = 500 / minimum = 1 |
| `start_date` | string Opcional | Primer día, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: cambiar la moneda de informe de la cartera.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Requerido | Código de moneda ISO 4217, como USD o CNY. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: un cambio en los supuestos FIRE. Utilice el gasto anual en moneda base y las tasas como fracciones.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `annual_contribution` | number | null Opcional | Agregado cada año, en la moneda base; null es automático (lo que entró desde fuera durante los últimos doce meses). minimum = 0 |
| `annual_spending` | number Opcional | Gasto anual en la moneda base. exclusiveMinimum = 0 |
| `birth_year` | integer | null Opcional | Con plan_to_age, planifica hasta esa edad; ambos null para planificar solo por la tasa de retiro. |
| `expected_return` | number Opcional | Rentabilidad anual como fracción, solo para la proyección. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Opcional | Cuente los dividendos de los próximos doce meses como ingresos pasivos. |
| `include_interest` | boolean Opcional | Cuente los intereses de los depósitos a plazo de los próximos doce meses como ingresos pasivos. |
| `plan_to_age` | integer | null Opcional | Edad objetivo para la proyección financiera. Debe superar la edad actual. |
| `withdrawal_rate` | number Opcional | Tasa de retirada en formato decimal. La regla del 4 % corresponde a 0.04. Se puede elegir 0.03, 0.035, 0.04 u otra tasa. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Guías relacionadas

- [Referencia de herramientas MCP](https://worthtrail.app/es/mcp/tools/)
- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Historial de versiones de cartera y MCP](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
