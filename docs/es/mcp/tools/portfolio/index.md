[HTML](https://worthtrail.app/es/mcp/tools/portfolio/)

# Cartera, rendimiento e instantáneas

Cartera, rendimiento e instantáneas: permisos, parámetros, resultados y ejemplos de llamada. Verificado para v1.4.69. Consulta las [reglas compartidas sobre permisos, respuestas, errores y reintentos](https://worthtrail.app/es/mcp/tools/#protocol).

## Herramientas en esta página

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

Escritura · activar registro y confirmar la vista previa

Previsualiza el guardado de una instantánea manual de hoy, sustituyendo cualquier instantánea manual anterior del mismo día.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Escritura · activar registro y confirmar la vista previa

Previsualiza la eliminación de instantáneas por ID. No se puede deshacer; el historial automático puede regenerarse.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `snapshot_ids` | array[string] Obligatorio | Identificadores de list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve activos, pasivos, valor neto y pesos de cada etiqueta de un grupo, incluidos los elementos sin etiquetar.

Campos devueltos (según corresponda) · `tag_group` · `total_assets` · `groups`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `tag_group_id` | string Obligatorio | Desde list_tags. |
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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve cantidades, precios, coste, valor y dividendos pendientes por fecha para un activo abierto, cerrado o eliminado.

Campos devueltos (según corresponda) · `asset_id` · `days` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | Desde list_positions, list_closed_positions o una instantánea. |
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

Lectura · activar Acceso de agentes y desbloquear la app

Lista las posiciones con coste registrado, su coste, valor de mercado, resultados realizados y latentes, además de ganancias de posiciones cerradas.

Campos devueltos (según corresponda) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve periodos de calendario con ganancias, rentabilidad y valor final, incluyendo opcionalmente la aportación de cada activo y pasivo.

Campos devueltos (según corresponda) · `period` · `scope` · `periods` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve el estado de las cotizaciones, fuentes activas, huecos de historial y progreso de recálculo.

Campos devueltos (según corresponda) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Sin parámetros de entrada.

### Ejemplo de llamada · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve el drawdown actual y máximo y cada episodio de caída con sus fechas de pico, mínimo y recuperación.

Campos devueltos (según corresponda) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `range` | string Obligatorio | 1W, 1M, 3M, 6M y 1Y terminan ahora; MTD y YTD comienzan en el mes o año; ALL cubre toda la historia; CUSTOM necesita start_date y end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Opcional | Se utiliza cuando scope = asset. |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |
| `end_date` | string Opcional | Último día de un rango CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Opcional | Devuelve también el drawdown diario. Por defecto false. |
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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve los tipos de cambio respecto al USD y en la divisa base con su fuente. Indica una fecha para consultar tipos históricos.

Campos devueltos (según corresponda) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `date` | string Opcional | Una fecha pasada; utiliza los tipos de cambio del registro diario de ese día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve hipótesis FIRE, ámbito, objetivo, ingresos pasivos y estimaciones de avance.

Campos devueltos (según corresponda) · `settings` · `counted_scope` · `counted` · `passive_income`

Sin parámetros de entrada.

### Ejemplo de llamada · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve el patrimonio neto, activos, pasivos, recuentos y ganancias o pérdidas de las posiciones con coste registrado.

Campos devueltos (según corresponda) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve valores inicial y final, variación y rentabilidad de la inversión. Si falta historial, algunos campos pueden ser null. CUSTOM requiere ambas fechas.

Campos devueltos (según corresponda) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `range` | string Obligatorio | 1W, 1M, 3M, 6M y 1Y terminan ahora; MTD y YTD comienzan en el mes o año; ALL cubre toda la historia; CUSTOM necesita start_date y end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Opcional | Se utiliza cuando scope = asset. |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |
| `curve` | string Opcional | value (predeterminado) muestra el valor del ámbito; earnings muestra las ganancias y pérdidas acumuladas desde el primer día, como el gráfico de PyG. value · earnings |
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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve posiciones, deudas, tipos de cambio, fuentes de precios y nivel de completitud de una instantánea concreta.

Campos devueltos (según corresponda) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |
| `date` | string Opcional | Una fecha; se utiliza el registro diario de ese día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve valores fechados de patrimonio neto, activos y pasivos junto con el número de días fuente. max_points limita la cantidad de puntos devueltos.

Campos devueltos (según corresponda) · `currency` · `day_count` · `points`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve el saldo total de pasivos en la divisa de informe y cada registro individual de pasivo.

Campos devueltos (según corresponda) · `currency` · `total` · `liabilities`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `currency` | string Opcional | Código de moneda ISO para informar los montos. El valor predeterminado es la moneda base del usuario. |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Lectura · activar Acceso de agentes y desbloquear la app

Lista posiciones abiertas y cuentas de efectivo con sus ID, divisa original, unidades, valoraciones, costes, pesos y etiquetas. Usa currency para elegir la divisa de informe.

Campos devueltos (según corresponda) · `currency` · `as_of` · `positions`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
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

Lectura · activar Acceso de agentes y desbloquear la app

Lista identificadores y fuentes de instantáneas fechadas para consulta en detalle o eliminación.

Campos devueltos (según corresponda) · `currency` · `records`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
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

Escritura · activar registro y confirmar la vista previa

Previsualiza el cambio de la divisa de informe de la cartera.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `currency` | string Obligatorio | Código de moneda ISO 4217, como USD o CNY. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza cambios en las hipótesis FIRE. Indica el gasto anual en divisa base y las tasas como decimales.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `annual_contribution` | number | null Opcional | Agregado cada año, en la moneda base; null es automático (lo que entró desde fuera durante los últimos doce meses). minimum = 0 |
| `annual_spending` | number Opcional | Gasto anual en la moneda base. exclusiveMinimum = 0 |
| `birth_year` | integer | null Opcional | Con plan_to_age, planifica hasta esa edad; ambos null para planificar solo por la tasa de retiro. |
| `expected_return` | number Opcional | Rentabilidad anual como fracción, solo para la proyección. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Opcional | Cuente los dividendos de los próximos doce meses como ingresos pasivos. |
| `include_interest` | boolean Opcional | Cuente los intereses de los depósitos a plazo de los próximos doce meses como ingresos pasivos. |
| `plan_to_age` | integer | null Opcional | Edad objetivo para la proyección financiera. Debe superar la edad actual. |
| `withdrawal_rate` | number Opcional | Tasa de retirada en formato decimal. La regla del 4 % corresponde a 0.04. Se puede elegir 0.03, 0.035, 0.04 u otra tasa. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

- [Referencia de herramientas MCP de WorthTrail](https://worthtrail.app/es/mcp/tools/)
- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Historial de versiones](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
