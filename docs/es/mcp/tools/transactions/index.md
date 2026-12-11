[HTML](https://worthtrail.app/es/mcp/tools/transactions/)

# Operaciones de inversión y movimientos de efectivo

Operaciones de inversión y movimientos de efectivo. Permisos, parámetros, resultados y ejemplos de llamadas. Verificado para v1.4.69. Consulta las [reglas de permisos, respuestas, errores y reintentos](https://worthtrail.app/es/mcp/tools/#protocol).

## Herramientas de esta página

- [`correct_holding`](https://worthtrail.app/es/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/es/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/es/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/es/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/es/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/es/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/es/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/es/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/es/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/es/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/es/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/es/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/es/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/es/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/es/mcp/tools/transactions/#update_transaction)

## `correct_holding`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: una corrección fechada de la cantidad de tenencia real o su costo informado por el corredor.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Requerido | Una participación, de list_positions. |
| `average_cost` | number Opcional | Costo promedio por unidad en la moneda del activo. minimum = 0 |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `diluted_cost` | number Opcional | Costo diluido por unidad en la moneda del activo, en lugar de average_cost. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `quantity` | number Opcional | Número total de unidades realmente retenidas en la fecha especificada. Si se omite, la cantidad permanece sin cambios y solo se corrige el costo. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "correct_holding",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 20,
    "average_cost": 125
  }
}
````

## `delete_transaction`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: eliminación de un registro de tenencia, efectivo o pasivo elegible y nuevo cálculo de su saldo. Esta eliminación no se puede deshacer.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Requerido | Desde list_transactions o list_liability_transactions. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene una cronología paginada de toda la cartera filtrada por fecha, participación, pasivo, categoría o tipo.

Campos de resultados (según corresponda) · `records` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `asset_id` | string Opcional | Sólo registros que involucren este activo, abiertos o cerrados. |
| `category` | string Opcional |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Opcional | En o antes de este día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Opcional |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Opcional | Sólo registros que involucren esta responsabilidad. |
| `limit` | integer Opcional | El valor predeterminado es 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Filas para saltar, para la página siguiente. El valor predeterminado es 0. minimum = 0 |
| `start_date` | string Opcional | En o después de este día. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_history",
  "arguments": {
    "start_date": "2026-06-01",
    "end_date": "2026-06-30"
  }
}
````

## `list_transactions`

Lectura · requiere acceso de agentes y la app desbloqueada

La respuesta contiene transacciones y correcciones para una tenencia o entradas para una cuenta de efectivo, incluidos los ID de registro.

Campos de resultados (según corresponda) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Una cuenta de haberes o de efectivo abierta o cerrada, desde list_positions o list_closed_positions. |
| `limit` | integer Opcional | El valor predeterminado es 50. maximum = 500 / minimum = 1 |

### Ejemplo de llamada · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Escritura · requiere permiso de registro y confirmación de la vista previa

Comprueba las transacciones 1–100 en el orden proporcionado. El resultado contiene una vista previa de cada fila, o validation_failed. Todo el lote utiliza una confirmación y genera una entrada en el registro de cambios del agente.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `items` | array[object] Requerido | Listado de transacciones en orden de ejecución. Cada fila requiere type (cash_change, cash_interest, cash_fee, cash_transfer, buy o sell) y los parámetros de la herramienta individual correspondiente. Omite confirmation dentro de cada fila. maxItems = 100 / minItems = 1 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_batch_transactions",
  "arguments": {
    "items": [
      {
        "type": "buy",
        "asset_id": "00000000-0000-4000-8000-000000000001",
        "quantity": 5,
        "price": 80,
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "date": "2026-06-02"
      },
      {
        "type": "cash_fee",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 2,
        "date": "2026-06-03"
      },
      {
        "type": "cash_interest",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 4,
        "date": "2026-06-04"
      }
    ]
  }
}
````

## `record_buy`

Escritura · requiere permiso de registro y confirmación de la vista previa

Muestra una vista previa de una compra de acciones o una suscripción confirmada para unidades de fondos en una posición existente. Especifique el precio de ejecución al registrar tarifas o liquidar a través de una cuenta de efectivo en la misma moneda.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | La explotación, desde list_positions. |
| `quantity` | number Requerido | Unidades negociadas. exclusiveMinimum = 0 |
| `cash_account_id` | string Opcional | Cuenta de efectivo opcional en la misma moneda que paga una compra o recibe una venta. |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `fee` | number Opcional | Tarifa de transacción opcional (comisión/impuesto) en la moneda de la posición de inversión. Se suma a la base de costos de compra y a la salida de efectivo; resta de la ganancia realizada por la venta y de los ingresos en efectivo. Requiere precio. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `price` | number Opcional | Precio opcional por unidad en la moneda de la posición de inversión. Sin él, la posición de inversión cambia, pero su costo promedio no, y una venta no registra ninguna ganancia realizada. Requerido con cash_account_id. minimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_buy",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 10,
    "price": 125,
    "fee": 1,
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "date": "2026-06-02T10:30:00-04:00"
  }
}
````

## `record_cash_change`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: un depósito o retiro en efectivo en la moneda de la cuenta. Utilice una cantidad firmada.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Requerido | Monto firmado en la moneda de la cuenta. |
| `cash_account_id` | string Requerido | ID de la cuenta de efectivo. Utilice list_positions y seleccione un registro con kind = cash. |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_cash_change",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 500
  }
}
````

## `record_cash_fee`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: un gasto de inversión independiente deducido del efectivo. Proporcione un monto de tarifa positivo.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Requerido | Monto de la tarifa positiva en la moneda de la cuenta. exclusiveMinimum = 0 |
| `cash_account_id` | string Requerido | ID de la cuenta de la que se deduce la tarifa. Utilice list_positions y seleccione un registro con kind = cash. |
| `asset_id` | string Opcional | Esta comisión se refiere a la tenencia opcional (por ejemplo, una comisión de custodia de ADR). |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_cash_fee",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 2
  }
}
````

## `record_cash_interest`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: interés positivo acreditado en efectivo e incluido en los ingresos por inversiones.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Requerido | Monto de interés positivo en la moneda de la cuenta. exclusiveMinimum = 0 |
| `cash_account_id` | string Requerido | ID de la cuenta a la que se le acreditan los intereses. Utilice list_positions y seleccione un registro con kind = cash. |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_cash_interest",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 4
  }
}
````

## `record_cash_transfer`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: transferencia de efectivo vinculada o FX tramos y comisión. Ingresos del destino del suministro por FX.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Requerido | Monto que sale de la cuenta de origen en la moneda de origen. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Requerido | La cuenta que sale el dinero. |
| `to_cash_account_id` | string Requerido | La cuenta a la que llega el dinero. |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `fee` | number Opcional | Transferencia opcional o comisión FX pagada en la moneda de la cuenta de la tarifa. Cuenta como un gasto de inversión y se deshace atómicamente con la transferencia. minimum = 0 |
| `fee_account` | string Opcional | La cuenta cobró la tarifa. Para la conversión de moneda, el valor predeterminado es destination. Para transferencias en la misma moneda, el valor predeterminado es source. source · destination |
| `fee_cash_account_id` | string Opcional | Cuenta de efectivo de terceros opcional que paga la tarifa (por ejemplo, USD comisión en un intercambio de HKD→CNY). Anula fee_account. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `received_amount` | number Opcional | Importe que llega a la cuenta de destino en su moneda. Requerido para intercambios de divisas; omitir (o igualar el monto) para transferencias en la misma moneda. exclusiveMinimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_cash_transfer",
  "arguments": {
    "from_cash_account_id": "00000000-0000-4000-8000-000000000002",
    "to_cash_account_id": "00000000-0000-4000-8000-000000000003",
    "amount": 100,
    "received_amount": 720
  }
}
````

## `record_corporate_action`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: una división, una división inversa o una emisión de bonificación en una participación elegible utilizando la fecha ex y el índice.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Una participación cotizada, desde list_positions. |
| `denominator` | integer Requerido | Número de acciones antes de la acción corporativa: 1 para una división inversa de 3 por 1, 5 para una división inversa de 1 por 5, o 10 para 2 acciones de bonificación por 10 poseídas. Debe diferir de numerator. minimum = 1 |
| `ex_date` | string Requerido | La fecha ex (YYYY-MM-DD) en la que entra en vigor la emisión dividida o de bonificación. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Requerido | Acciones posteriores a la acción (por ejemplo, 3 para una división inversa de 3 por 1, 1 para una división inversa de 1 por 5, 12 para una bonificación de 10 por 2). minimum = 1 |
| `kind` | string Opcional | Tipo de acción corporativa opcional. El valor predeterminado es split si numerator > denominator; en caso contrario, reverse_split. split · reverse_split · bonus_issue |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_corporate_action",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "ex_date": "2026-06-02",
    "numerator": 3,
    "denominator": 1
  }
}
````

## `record_sell`

Escritura · requiere permiso de registro y confirmación de la vista previa

Muestra una vista previa de una venta de acciones o reembolso de participaciones del fondo. La cantidad no puede exceder las unidades retenidas. Si especifica el precio de ejecución y se conoce el costo, la herramienta calcula la ganancia o pérdida realizada.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | La explotación, desde list_positions. |
| `quantity` | number Requerido | Unidades negociadas. exclusiveMinimum = 0 |
| `cash_account_id` | string Opcional | Cuenta de efectivo opcional en la misma moneda que paga una compra o recibe una venta. |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `fee` | number Opcional | Tarifa de transacción opcional (comisión/impuesto) en la moneda de la posición de inversión. Se suma a la base de costos de compra y a la salida de efectivo; resta de la ganancia realizada por la venta y de los ingresos en efectivo. Requiere precio. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `price` | number Opcional | Precio opcional por unidad en la moneda de la posición de inversión. Sin él, la posición de inversión cambia, pero su costo promedio no, y una venta no registra ninguna ganancia realizada. Requerido con cash_account_id. minimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_sell",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 3,
    "price": 130,
    "fee": 1
  }
}
````

## `record_unit_yield`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: ingresos recibidos como unidades de tenencia adicionales.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Requerido | Una participación, de list_positions. |
| `quantity` | number Requerido | Unidades recibidas. exclusiveMinimum = 0 |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "record_unit_yield",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 0.5
  }
}
````

## `update_cash_transaction`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: editar una entrada de efectivo admitida o una transferencia FX vinculada. Los campos válidos dependen de su tipo.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Requerido | Una identificación de entrada de efectivo de list_transactions. |
| `amount` | number Opcional | Nuevo importe en la moneda de la entrada. Para manualAdjustment, use una cantidad firmada. Para openingBalance, use cero o una cantidad positiva. Las transferencias y cambios de moneda requieren un importe positivo. |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `fee` | number | null Opcional | Para transferencias o cambios FX únicamente: nuevo monto de la tarifa en la moneda de la cuenta de la tarifa; null o 0 elimina la tarifa adjunta. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `received_amount` | number Opcional | Solo para cambios entre divisas FX: nuevo monto recibido en la moneda de destino. exclusiveMinimum = 0 |
| `sent_amount` | number Opcional | Solo para cambios entre divisas FX: nueva cantidad enviada en la moneda de origen. exclusiveMinimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "update_cash_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "amount": 480
  }
}
````

## `update_transaction`

Escritura · requiere permiso de registro y confirmación de la vista previa

Esta herramienta muestra una vista previa antes de registrar el siguiente cambio: editar una operación, mantener la corrección o el rendimiento unitario. Los campos editables dependen del tipo de registro.

Campos de resultados (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Requerido | Una corrección de compra, venta o retención, desde list_transactions. |
| `action` | string Opcional | Si se omite, se mantiene la dirección comercial existente. Omita este campo para una corrección de posición. buy · sell |
| `average_cost` | number | null Opcional | El costo promedio por unidad de una corrección de tenencia; null deja que se resuelva al precio de mercado. Sólo para una corrección de la posición de inversión. minimum = 0 |
| `date` | string Opcional | Cuándo sucedió: ISO 8601 (hora local si no hay compensación), o YYYY-MM-DD para el mediodía de ese día. El valor predeterminado es ahora. No puede ser en el futuro. |
| `fee` | number | null Opcional | Tarifa de transacción en la moneda del activo; null o 0 lo borra. Por defecto se aplica la tarifa actual. No para una corrección de la posición de inversión. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `price` | number | null Opcional | Precio por unidad en la moneda del activo; null lo borra. Por defecto el precio actual. No para una corrección de la posición de inversión. minimum = 0 |
| `quantity` | number Opcional | Las unidades de una operación (por encima de cero), o la posición de inversión que establece una corrección. El valor predeterminado es el actual. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener la vista previa. |

### Ejemplo de llamada · tools/call

````
{
  "name": "update_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "quantity": 4,
    "price": 120
  }
}
````

## Guías relacionadas

- [Referencia de herramientas MCP](https://worthtrail.app/es/mcp/tools/)
- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Historial de versiones de cartera y MCP](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
