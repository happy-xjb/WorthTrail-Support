[HTML](https://worthtrail.app/es/mcp/tools/options/)

# Contratos de opciones y liquidación

Contratos de opciones y liquidación. Permisos, parámetros, resultados y ejemplos de llamadas. Verificado para v1.4.69. Consulta las [reglas de permisos, respuestas, errores y reintentos](https://worthtrail.app/es/mcp/tools/#protocol).

## Herramientas de esta página

- [`add_option_position`](https://worthtrail.app/es/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/es/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/es/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/es/mcp/tools/options/#search_option_chain)

## `add_option_position`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: una posición larga o corta de un resultado de búsqueda o términos de contrato proporcionados. La respuesta contiene asset_id.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `premium` | number Requerido | Prima de ejecución por acción en la moneda del contrato. minimum = 0 |
| `quantity` | integer Requerido | Número entero de contratos distinto de cero. Positivo = largo (comprar para abrir), negativo = corto (vender para abrir). |
| `cash_account_id` | string Opcional | Cuenta de efectivo en la misma moneda opcional. Pagos largos (cantidad × prima × multiplicador + tarifa); recepciones cortas (|cantidad| × prima × multiplicador − tarifa). |
| `currency` | string Opcional | Código ISO de moneda del contrato al ingresar manualmente. El valor predeterminado es USD. |
| `current_price` | number Opcional | Prima opcional de opción vigente por acción para contratos celebrados de forma manual o retroactiva. De forma predeterminada, la herramienta utiliza el valor de premium. minimum = 0 |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `expiration` | string Opcional | Fecha de vencimiento YYYY-MM-DD (obligatoria cuando se omite result_id). Se permiten fechas pasadas para el reabastecimiento histórico. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Opcional | Comisión/tarifa de apertura opcional en la moneda del contrato. minimum = 0 |
| `multiplier` | number Opcional | Multiplicador de contrato (acciones por contrato) al ingresar manualmente. El valor predeterminado es 100. exclusiveMinimum = 0 |
| `name` | string Opcional | Anulación de nombre para mostrar opcional. maxLength = 100 |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `result_id` | string Opcional | Desde search_option_chain para contratos con seguimiento del mercado en vivo. Omitir al ingresar campos de contrato manualmente. |
| `side` | string Opcional | Utilice call para una opción de compra o put para una opción de venta. Obligatorio si omite result_id. call · put |
| `strike` | number Opcional | Precio de ejercicio por acción (obligatorio cuando se omite result_id). exclusiveMinimum = 0 |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Opcional | Símbolo subyacente (obligatorio cuando se omite result_id), p. AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "add_option_position",
  "arguments": {
    "underlying": "AAPL",
    "expiration": "2027-01-15",
    "side": "put",
    "strike": 100,
    "currency": "USD",
    "quantity": -1,
    "premium": 2
  }
}
````

## `record_option_assignment`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: cesión o ejercicio, entrega subyacente y liquidación en efectivo opcional. Haga coincidir la dirección subyacente y del contrato.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | La posición de opción abierta, desde list_positions. |
| `adjust_stock_cost_by_premium` | boolean Opcional | Al comprar acciones, transfiera la prima neta de la opción a la base de costo de la acción (convención de IBKR) y establezca las pérdidas y ganancias realizadas de la opción en 0. El valor predeterminado es true. |
| `cash_account_id` | string Opcional | Cuenta de efectivo opcional en la misma moneda que paga las acciones adquiridas o recibe el producto de la venta. |
| `create_manual_underlying` | boolean Opcional | Establezca en true para crear una participación de acciones valorada manualmente (sin fuente de datos de mercado) al comprar acciones sin underlying_asset_id o underlying_result_id. El valor predeterminado es false. |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `kind` | string Opcional | El valor predeterminado es assignment para posiciones de opciones cortas y exercise para posiciones de opciones largas. assignment · exercise |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `stock_fee` | number Opcional | Comisión opcional sobre el tramo de entrega de acciones. minimum = 0 |
| `underlying_asset_id` | string Opcional | Tenencia abierta existente de las acciones subyacentes para agregar o vender acciones. Requerido al vender acciones; al comprar acciones, pase uno de underlying_asset_id, underlying_result_id o create_manual_underlying: true. |
| `underlying_result_id` | string Opcional | Desde search_assets, utilizado al comprar acciones, se crea una nueva posición de acciones rastreada por el mercado (intercambio exacto y fuente de datos). |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_option_assignment",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "kind": "assignment",
    "underlying_asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_option_expiration`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: cerrar una opción vencida sin valor, opcionalmente con una tarifa.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | La posición de opción abierta, desde list_positions. |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `fee` | number Opcional | Tarifa de vencimiento/liquidación opcional en la moneda del contrato. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_option_expiration",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "fee": 1
  }
}
````

## `search_option_chain`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene vencimientos de opciones y contratos coincidentes para un subyacente, con ID de resultados de búsqueda.

Campos de resultados (según corresponda) · `underlying` · `expirations` · `contracts`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `underlying` | string Requerido | Símbolo de cotización subyacente, como AMD, KO, META o AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Opcional | Fecha de vencimiento opcional (YYYY-MM-DD). Omita enumerar los vencimientos disponibles y la cadena más cercana. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Opcional | Filtro de precio de ejercicio máximo opcional. minimum = 0 |
| `min_strike` | number Opcional | Filtro de precio de ejercicio mínimo opcional. minimum = 0 |
| `side` | string Opcional | Para filtrar contratos de opciones, utilice call o put. call · put |
| `source` | string Opcional | Fuente de datos de opciones. El valor predeterminado es yahooFinance. yahooFinance · webull |

### Ejemplo de llamada · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## Guías relacionadas

- [Referencia de herramientas MCP](https://worthtrail.app/es/mcp/tools/)
- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Historial de versiones de cartera y MCP](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
