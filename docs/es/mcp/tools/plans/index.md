[HTML](https://worthtrail.app/es/mcp/tools/plans/)

# Pasivos, depósitos a plazo fijo y planes periódicos

Pasivos, depósitos a plazo fijo y planes periódicos: permisos, parámetros, resultados y ejemplos de llamada. Verificado para v1.4.69. Consulta las [reglas compartidas sobre permisos, respuestas, errores y reintentos](https://worthtrail.app/es/mcp/tools/#protocol).

## Herramientas en esta página

- [`add_liability`](https://worthtrail.app/es/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/es/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/es/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/es/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/es/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/es/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/es/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/es/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/es/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/es/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/es/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/es/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/es/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/es/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/es/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/es/mcp/tools/plans/#update_liability)

## `add_liability`

Escritura · activar registro y confirmar la vista previa

Previsualiza la creación de un pasivo con su saldo inicial y divisa.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `balance` | number Obligatorio | Monto adeudado (se permite 0 para una tarjeta de crédito o línea de crédito cancelada). minimum = 0 |
| `currency` | string Obligatorio | Código de moneda ISO. |
| `name` | string Obligatorio | Nombre del pasivo. maxLength = 100 / minLength = 1 |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "add_liability",
  "arguments": {
    "name": "Loan",
    "currency": "USD",
    "balance": 10000
  }
}
````

## `delete_liability`

Escritura · activar registro y confirmar la vista previa

Previsualiza la eliminación permanente de un pasivo, su historial y su plan de amortización automática.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `liability_id` | string Obligatorio | Desde list_liabilities. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve el saldo del pasivo junto con amortizaciones, incrementos y correcciones.

Campos devueltos (según corresponda) · `liability` · `balance` · `state` · `transactions`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `liability_id` | string Obligatorio | Desde list_liabilities. |
| `limit` | integer Opcional | El valor predeterminado es 50. maximum = 500 / minimum = 1 |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve ejecuciones paginadas de planes de inversión y amortización.

Campos devueltos (según corresponda) · `runs` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `end_date` | string Opcional | Vencimiento en o antes de este día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Opcional | El valor predeterminado es 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Filas para saltar, para la página siguiente. El valor predeterminado es 0. minimum = 0 |
| `plan_id` | string Opcional | Solo se ejecuta este plan, desde list_recurring_plans. |
| `plan_kind` | string Opcional |  investment · repayment |
| `start_date` | string Opcional | Vencimiento a partir de este día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Lectura · activar Acceso de agentes y desbloquear la app

Lista planes periódicos de inversión y amortización, incluyendo opcionalmente los finalizados.

Campos devueltos (según corresponda) · `plans`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `include_ended` | boolean Opcional | También enumere los planes finalizados. El valor predeterminado es false. |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve eventos paginados del ciclo de vida de un depósito a plazo, incluidos intereses y liquidación.

Campos devueltos (según corresponda) · `events` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Opcional | Sólo los eventos de este depósito. |
| `limit` | integer Opcional | El valor predeterminado es 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Filas para saltar, para la página siguiente. El valor predeterminado es 0. minimum = 0 |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Lectura · activar Acceso de agentes y desbloquear la app

Lista depósitos a plazo fijo con capital, tipo de interés, vencimiento y detalles de liquidación.

Campos devueltos (según corresponda) · `term_deposits`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `include_closed` | boolean Opcional | También enumere los depósitos vencidos, retirados y renovados. El valor predeterminado es false. |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Escritura · activar registro y confirmar la vista previa

Previsualiza la apertura de un depósito a plazo fijo. Indica plazo o fecha de vencimiento y el tipo anual como decimal.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `annual_rate` | number Obligatorio | Tasa nominal anual como fracción: 0.0215 es 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Obligatorio | Código de moneda ISO. |
| `name` | string Obligatorio | Nombre del producto. maxLength = 100 / minLength = 1 |
| `principal` | number Obligatorio |  exclusiveMinimum = 0 |
| `at_maturity` | string Opcional | El valor predeterminado es confirm_manually: WorthTrail le pide al usuario que confirme el monto. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Opcional | Cuenta de efectivo opcional de la que proviene el capital. |
| `institution` | string Opcional | Banco o proveedor opcional. maxLength = 100 |
| `interest_destination` | string Opcional | Elija dónde se acredita el pago de intereses. Para cash_account, especifique payout_cash_account_id. El valor predeterminado es add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Opcional | El valor predeterminado es at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Opcional |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Opcional | Cuenta de efectivo que recibe intereses y el pago al vencimiento. |
| `start_date` | string Opcional | YYYY-MM-DD; por defecto es hoy. No puede ser en el futuro. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Opcional |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Opcional |  maximum = 600 / minimum = 1 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "open_term_deposit",
  "arguments": {
    "name": "Six-month deposit",
    "currency": "USD",
    "principal": 1000,
    "annual_rate": 0.02,
    "term_months": 6
  }
}
````

## `record_liability_increase`

Escritura · activar registro y confirmar la vista previa

Previsualiza el incremento de un pasivo existente en un importe positivo.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `amount` | number Obligatorio | Importe añadido a la deuda. exclusiveMinimum = 0 |
| `liability_id` | string Obligatorio | Un pasivo activo, desde list_liabilities. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_liability_increase",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 250
  }
}
````

## `record_liability_repayment`

Escritura · activar registro y confirmar la vista previa

Previsualiza una amortización, opcionalmente pagada desde una cuenta de efectivo.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `amount` | number Obligatorio | Monto reembolsado; no más de lo que se debe. exclusiveMinimum = 0 |
| `liability_id` | string Obligatorio | Un pasivo activo, desde list_liabilities. |
| `cash_account_id` | string Opcional | Cuenta de efectivo opcional de donde sale el reembolso. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_liability_repayment",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200
  }
}
````

## `save_investment_plan`

Escritura · activar registro y confirmar la vista previa

Previsualiza un plan de inversión nuevo o modificado. Un plan nuevo requiere posición e importe o cantidad.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `amount` | number Opcional | Dinero por compra, o unidades con fixed_quantity. Requerido para un nuevo plan. exclusiveMinimum = 0 |
| `amount_mode` | string Opcional | Invierte una cantidad fija de dinero (por defecto) o compra una cantidad fija de unidades. fixed_amount · fixed_quantity |
| `asset_id` | string Opcional | La posición para comprar, desde list_positions. Requerido para un nuevo plan. |
| `cash_account_id` | string Opcional | Opcional cuenta de efectivo en la misma moneda que paga; null lo elimina al editar. |
| `day_of_month` | integer Opcional | Para mensual; un mes más corto utiliza su último día. El valor predeterminado es el día de la fecha de inicio. maximum = 31 / minimum = 1 |
| `end_date` | string | null Opcional | Opcional último día, YYYY-MM-DD; null lo elimina al editar. |
| `fixed_price` | number Opcional | Compre siempre a este precio en lugar del precio de mercado. Requerido para activos valorados manualmente. exclusiveMinimum = 0 |
| `frequency` | string Opcional | Requerido para un nuevo plan. daily · weekly · biweekly · monthly |
| `plan_id` | string Opcional | Plan opcional para editar, desde list_recurring_plans. |
| `start_date` | string Opcional | Primer día, YYYY-MM-DD; hoy o más tarde. El valor predeterminado es hoy para un nuevo plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Opcional | Hora local HH:mm. El valor predeterminado es 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Opcional | 1 es domingo… 7 es sábado, para semanal y quincenal. El valor predeterminado es el día laborable de la fecha de inicio. maximum = 7 / minimum = 1 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "save_investment_plan",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "amount": 100,
    "frequency": "monthly"
  }
}
````

## `save_repayment_plan`

Escritura · activar registro y confirmar la vista previa

Previsualiza un plan de amortización nuevo o modificado. Un plan nuevo requiere pasivo e importe.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `allows_negative_cash` | boolean Opcional | Siga pagando cuando la cuenta de efectivo baje de cero. El valor predeterminado es false. |
| `amount` | number Opcional | Cantidad reembolsada cada vez. Requerido para un nuevo plan. exclusiveMinimum = 0 |
| `cash_account_id` | string Opcional | Opcional cuenta de efectivo en la misma moneda que paga; null lo elimina al editar. |
| `day_of_month` | integer Opcional | Para mensual; un mes más corto utiliza su último día. El valor predeterminado es el día de la fecha de inicio. maximum = 31 / minimum = 1 |
| `end_date` | string | null Opcional | Opcional último día, YYYY-MM-DD; null lo elimina al editar. |
| `frequency` | string Opcional | Requerido para un nuevo plan. daily · weekly · biweekly · monthly |
| `liability_id` | string Opcional | Desde list_liabilities. Requerido para un nuevo plan. |
| `plan_id` | string Opcional | Plan opcional para editar, desde list_recurring_plans. |
| `start_date` | string Opcional | Primer día, YYYY-MM-DD; hoy o más tarde. El valor predeterminado es hoy para un nuevo plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Opcional | Hora local HH:mm. El valor predeterminado es 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Opcional | 1 es domingo… 7 es sábado, para semanal y quincenal. El valor predeterminado es el día laborable de la fecha de inicio. maximum = 7 / minimum = 1 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "save_repayment_plan",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200,
    "frequency": "monthly"
  }
}
````

## `set_liability_balance`

Escritura · activar registro y confirmar la vista previa

Previsualiza una corrección del saldo realmente adeudado.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `balance` | number Obligatorio | El monto adeudado en esa fecha. minimum = 0 |
| `liability_id` | string Obligatorio | Desde list_liabilities. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "set_liability_balance",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "balance": 8500
  }
}
````

## `set_plan_state`

Escritura · activar registro y confirmar la vista previa

Previsualiza pausar, reanudar o finalizar un plan periódico.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `plan_id` | string Obligatorio | Desde list_recurring_plans. |
| `state` | string Obligatorio |  paused · active · ended |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "set_plan_state",
  "arguments": {
    "plan_id": "00000000-0000-4000-8000-000000000007",
    "state": "paused"
  }
}
````

## `settle_term_deposit`

Escritura · activar registro y confirmar la vista previa

Previsualiza el vencimiento o la cancelación anticipada de un depósito a plazo. Una retirada parcial requiere indicar el capital.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | El depósito es de asset_id, a partir de list_term_deposits. |
| `kind` | string Obligatorio |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Opcional | Opcional cuenta de efectivo en la misma moneda que recibe el dinero. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `fee` | number Opcional |  minimum = 0 |
| `interest` | number Opcional | Monto de intereses pagados cuando se liquida el depósito a plazo. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `penalty` | number Opcional | Penalización por retiro anticipado, en su caso. minimum = 0 |
| `principal` | number Opcional | Director eliminado; por defecto es todo. Requerido para partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "settle_term_deposit",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "kind": "partial_withdrawal",
    "principal": 100
  }
}
````

## `update_liability`

Escritura · activar registro y confirmar la vista previa

Previsualiza la edición del nombre, fecha de inicio, notas o etiquetas de un pasivo.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `liability_id` | string Obligatorio | Desde list_liabilities. |
| `name` | string Opcional | Nuevo nombre. maxLength = 100 / minLength = 1 |
| `notes` | string Opcional | Notas opcionales que se muestran en WorthTrail. maxLength = 500 |
| `start_date` | string Opcional | Hora de inicio del saldo de apertura: ISO 8601 (hora local sin desplazamiento horario), o YYYY-MM-DD para el mediodía. Omitir para mantener el inicio actual. No puede ser más tarde que ahora, el primer ingreso posterior ni el inicio de cualquier plan de amortización automática. |
| `tags` | object Opcional | Etiquetas opcionales como {"tag group": "tag"}, por nombre o identificación de list_tags; null borra un grupo y los grupos que quedan fuera conservan su etiqueta. Un grupo o etiqueta que aún no existe se crea primero con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Guías relacionadas

- [Referencia de herramientas MCP de WorthTrail](https://worthtrail.app/es/mcp/tools/)
- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Historial de versiones](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
