[HTML](https://worthtrail.app/es/mcp/tools/income/)

# Dividendos y conciliación de extractos

Dividendos y conciliación de extractos. Permisos, parámetros, resultados y ejemplos de llamadas. Verificado para v1.4.69. Consulta las [reglas de permisos, respuestas, errores y reintentos](https://worthtrail.app/es/mcp/tools/#protocol).

## Herramientas de esta página

- [`get_dividend_forecast`](https://worthtrail.app/es/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/es/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/es/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/es/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/es/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/es/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/es/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/es/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/es/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/es/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/es/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/es/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene dividendos anunciados y estimados para los próximos doce meses por mes, pago y tenencia.

Campos de resultados (según corresponda) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Esta herramienta no acepta parámetros de entrada.

### Ejemplo de llamada · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene configuraciones de reserva de dividendos predeterminadas por etiqueta y nivel de tenencia.

Campos de resultados (según corresponda) · `basis_tag_group` · `defaults` · `holdings`

Esta herramienta no acepta parámetros de entrada.

### Ejemplo de llamada · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene cantidades y efectivo al cierre del estado de cuenta y diferencias con respecto a las expectativas proporcionadas.

Campos de resultados (según corresponda) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `date` | string Requerido | Día de cierre de declaraciones, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Opcional | Limite el efectivo a esta cuenta; sin etiqueta, incluyen los valores liquidados a través de ella. |
| `expected_cash` | object Opcional | ID de cuenta para el saldo final esperado. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Opcional | ID de activo para las unidades finales esperadas. Las posiciones omitidas no se comparan. additionalProperties = {"type": "number"} |
| `limit` | integer Opcional | El valor predeterminado es 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Opcional | Filas para saltar, para la página siguiente. El valor predeterminado es 0. minimum = 0 |
| `start_date` | string Opcional | Primer día de apoyo a los asientos del libro mayor, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Opcional | Etiqueta de list_tags. |
| `time_zone` | string Opcional | IANA zona horaria, como America/New_York. El valor predeterminado es la zona horaria de informes de cartera. |

### Ejemplo de llamada · tools/call

````
{
  "name": "get_reconciliation",
  "arguments": {
    "date": "2026-06-30",
    "time_zone": "America/New_York",
    "expected_cash": {
      "00000000-0000-4000-8000-000000000002": 500
    }
  }
}
````

## `list_dividend_events`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene eventos de dividendos de proveedores y montos por unidad de tenencias.

Campos de resultados (según corresponda) · `holdings`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Opcional | Sólo los eventos de este activo. |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene registros de dividendos paginados por fecha ex, incluidos los montos y el estado de la reserva.

Campos de resultados (según corresponda) · `records` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- |
| `asset_id` | string Opcional | Sólo los dividendos de este activo. |
| `end_date` | string Opcional | Ex-dividendo en o antes de este día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Opcional | El valor predeterminado es 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Filas para saltar, para la página siguiente. El valor predeterminado es 0. minimum = 0 |
| `start_date` | string Opcional | Ex dividendo a partir de este día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Opcional |  pending · paid · ignored |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_dividends",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 20
  }
}
````

## `record_reconciliation`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: correcciones de declaraciones juntas. Un batch_id estable permite un reintento coincidente. Reutilizarlo con diferentes argumentos falla.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `batch_id` | string Requerido | Declaración única y estable o ID de corrección. |
| `cash_entries` | array[object] Opcional | — |
| `cash_entries[].amount` | number Requerido | — |
| `cash_entries[].date` | string Requerido | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `cash_entries[].cash_account_id` | string Opcional | Cuenta de caja para un nuevo ajuste. |
| `cash_entries[].cash_entry_id` | string Opcional | Ajuste de efectivo manual existente para editar. |
| `cash_entries[].note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Opcional | ID única y estable para un nuevo ajuste. |
| `date` | string Opcional | Día de cierre del estado de cuenta para la vista previa de efectivo. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Opcional |  Argumentos de dividendos en efectivo de update_dividend_record, sin confirmación o accept_provider_revision. |
| `dividends` | array[object] Opcional | — |
| `dividends[].asset_id` | string Requerido | Explotación abierta o cerrada. |
| `dividends[].ex_dividend_date` | string Requerido | Fecha ex dividendo como se muestra en el estado de cuenta. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Requerido |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Requerido | Fecha de pago como se muestra en el estado de cuenta. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Requerido | ID de dividendo único y estable. |
| `dividends[].withholding_amount` | number Requerido |  minimum = 0 |
| `dividends[].cash_account_id` | string Opcional | Cuenta de recibo de efectivo. Omitir solo para ingresos. |
| `dividends[].currency` | string Opcional | Divisa del dividendo. Por defecto se utiliza la de la posición. |
| `dividends[].eligible_quantity` | number Opcional |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Opcional | Ajustes manuales existentes por importe bruto, retenciones y comisiones, en ese orden. Omitir cero piernas. |
| `dividends[].fees` | number Opcional |  minimum = 0 |
| `dividends[].kind` | string Opcional |  regular · special |
| `dividends[].record_id` | string Opcional | Registro de proveedor existente para reemplazar si es necesario. |
| `expected_cash` | object Opcional | ID de la cuenta de efectivo hasta el saldo final esperado. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Opcional | Ignore los registros de proveedores no editados cuyo día ex sea posterior al cierre. Se aplica a todas las participaciones a menos que se indique tag_id. |
| `tag_id` | string Opcional | Restrinja los activos y cuentas afectados a esta etiqueta desde list_tags. |
| `time_zone` | string Opcional | Declaración IANA zona horaria, como America/New_York. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_reconciliation",
  "arguments": {
    "batch_id": "example-june-cash",
    "cash_entries": [
      {
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 5,
        "date": "2026-06-02",
        "reference": "example-cash-01"
      }
    ]
  }
}
````

## `record_statement_dividend`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: un estado de cuenta exacto de dividendos con el monto bruto, retenciones y tarifas, reemplazando opcionalmente un registro de proveedor coincidente.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Explotación abierta o cerrada. |
| `ex_dividend_date` | string Requerido | Fecha ex dividendo como se muestra en el estado de cuenta. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Requerido |  exclusiveMinimum = 0 |
| `payment_date` | string Requerido | Fecha de pago como se muestra en el estado de cuenta. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Requerido | ID de dividendo único y estable. |
| `withholding_amount` | number Requerido |  minimum = 0 |
| `cash_account_id` | string Opcional | Cuenta de recibo de efectivo. Omitir solo para ingresos. |
| `currency` | string Opcional | Divisa del dividendo. Por defecto se utiliza la de la posición. |
| `eligible_quantity` | number Opcional |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Opcional | Ajustes manuales existentes por importe bruto, retenciones y comisiones, en ese orden. Omitir cero piernas. |
| `fees` | number Opcional |  minimum = 0 |
| `kind` | string Opcional |  regular · special |
| `record_id` | string Opcional | Registro de proveedor existente para reemplazar si es necesario. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_statement_dividend",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "reference": "example-dividend-01",
    "ex_dividend_date": "2026-05-15",
    "payment_date": "2026-06-02",
    "gross_amount": 20,
    "withholding_amount": 3,
    "cash_account_id": "00000000-0000-4000-8000-000000000002"
  }
}
````

## `set_dividend_basis_tag_group`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: seleccionar el grupo de etiquetas que determina los valores predeterminados de dividendos.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tag_group_id` | string | null Requerido | Desde list_tags; null para ninguno. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: ignorar o restaurar un registro de dividendos.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `ignored` | boolean Requerido | — |
| `record_id` | string Requerido | Desde list_dividends. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "set_dividend_ignored",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "ignored": true
  }
}
````

## `update_dividend_default`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: cambiar la configuración de dividendos predeterminada para una etiqueta o tenencias sin etiquetar.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- |
| `default_id` | string Requerido | Utilice una ID de etiqueta del grupo que determina la configuración de dividendos, o el literal untagged. Ver get_dividend_settings. |
| `cash_accounts` | object Opcional | Código de moneda → ID de cuenta de efectivo en esa moneda, o null para borrarlo. Las monedas que quedan fuera conservan las suyas. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Opcional |  cash · reinvested |
| `update_existing_records` | boolean Opcional | También vuelva a calcular los registros existentes al ritmo anterior. El valor predeterminado es false. |
| `withholding_rate` | number | null Opcional | Tasa de retención en origen en decimal. Utilice null para no retener impuestos. maximum = 1 / minimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "update_dividend_default",
  "arguments": {
    "default_id": "untagged",
    "withholding_rate": 0.15
  }
}
````

## `update_dividend_record`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: editar las fechas, la contabilización o los montos de un dividendo. Los registros de estados de cuenta también aceptan tarifas brutas, retenciones y tarifas exactas.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `record_id` | string Requerido | Desde list_dividends. |
| `accept_provider_revision` | boolean Opcional | En su lugar, tome los valores más nuevos de la fuente de datos; pasar nada más. |
| `amount_per_unit` | number Opcional | Dividendo por unidad antes de impuestos, en la moneda del registro. minimum = 0 |
| `cash_account_id` | string | null Opcional | Con efectivo: la cuenta de efectivo en la que se paga, en la moneda del registro; null lo registra solo como ingreso. Un recibo que difiere de la configuración de la posición de inversión se aplica únicamente a este registro. |
| `eligible_quantity` | number Opcional | Unidades que calificaron el día ex dividendo. minimum = 0 |
| `fees` | number Opcional | Tarifas exactas sobre un dividendo en el estado de cuenta. minimum = 0 |
| `gross_amount` | number Opcional | Dividendo bruto total antes de deducciones, exactamente como se muestra en el estado de cuenta de corretaje. exclusiveMinimum = 0 |
| `payment_date` | string Opcional | El día del pago. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Opcional |  cash · reinvested |
| `reinvested_quantity` | number | null Opcional | Para reinvested, especifique cuántas unidades se compraron con el dividendo. Utilice null para calcular la cantidad a partir del precio de cierre en la fecha de pago. exclusiveMinimum = 0 |
| `withholding_amount` | number Opcional | Monto exacto de impuesto retenido sobre el dividendo, como se muestra en la declaración de corretaje. minimum = 0 |
| `withholding_rate` | number Opcional | Tasa de retención de impuestos en forma decimal, p. 0.1 por 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "update_dividend_record",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "payment_date": "2026-06-03"
  }
}
````

## `update_dividend_setting`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: cambiar el tratamiento de dividendos o la retención para una posición de inversión.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Una participación con dividendos, desde get_dividend_settings. |
| `cash_account_id` | string | null Opcional | Con efectivo: la cuenta en la moneda de la posición de inversión; null registra los dividendos solo como ingresos. |
| `receipt_method` | string Opcional |  cash · reinvested |
| `update_existing_records` | boolean Opcional | También vuelva a calcular los registros existentes al ritmo anterior. El valor predeterminado es false (solo dividendos futuros). |
| `withholding_rate` | number | null Opcional | Tasa de retención en origen en decimal. Utilice null para no retener impuestos. maximum = 1 / minimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Guías relacionadas

- [Referencia de herramientas MCP](https://worthtrail.app/es/mcp/tools/)
- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Historial de versiones de cartera y MCP](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
