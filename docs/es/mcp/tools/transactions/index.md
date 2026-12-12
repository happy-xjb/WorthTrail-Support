[HTML](https://worthtrail.app/es/mcp/tools/transactions/)

# Operaciones de inversión y efectivo

Operaciones de inversión y efectivo: permisos, parámetros, resultados y ejemplos de llamada. Verificado para v1.4.69. Consulta las [reglas compartidas sobre permisos, respuestas, errores y reintentos](https://worthtrail.app/es/mcp/tools/#protocol).

## Herramientas en esta página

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

Escritura · activar registro y confirmar la vista previa

Previsualiza una corrección fechada de la cantidad real en cartera o del coste comunicado por el bróker.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | Una participación, de list_positions. |
| `average_cost` | number Opcional | Coste promedio por unidad en la moneda del activo. minimum = 0 |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `diluted_cost` | number Opcional | Coste diluido por unidad en la moneda del activo, en lugar de average_cost. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `quantity` | number Opcional | Número total de unidades realmente retenidas en la fecha especificada. Si se omite, la cantidad permanece sin cambios y solo se corrige el coste. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza la eliminación de un registro de posición, efectivo o pasivo y el recálculo de su saldo. No se puede deshacer.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `transaction_id` | string Obligatorio | Desde list_transactions o list_liability_transactions. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve una línea temporal paginada de toda la cartera, filtrable por fecha, posición, pasivo, categoría o tipo.

Campos devueltos (según corresponda) · `records` · `next_offset`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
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

Lectura · activar Acceso de agentes y desbloquear la app

Devuelve operaciones y correcciones de una posición o movimientos de una cuenta de efectivo, con sus ID de registro.

Campos devueltos (según corresponda) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | Una cuenta de haberes o de efectivo abierta o cerrada, desde list_positions o list_closed_positions. |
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

Escritura · activar registro y confirmar la vista previa

Valida de 1 a 100 filas en el orden indicado y devuelve vistas previas por fila o validation_failed. Una confirmación y una entrada de registro cubren todo el lote.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `items` | array[object] Obligatorio | Listado de transacciones en orden de ejecución. Cada fila requiere type (cash_change, cash_interest, cash_fee, cash_transfer, buy o sell) y los parámetros de la herramienta individual correspondiente. Omite confirmation dentro de cada fila. maxItems = 100 / minItems = 1 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza una compra o suscripción confirmada de fondo en una posición existente. El precio es obligatorio si hay comisiones o liquidación en una cuenta de efectivo de la misma divisa.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | La explotación, desde list_positions. |
| `quantity` | number Obligatorio | Unidades negociadas. exclusiveMinimum = 0 |
| `cash_account_id` | string Opcional | Cuenta de efectivo opcional en la misma moneda que paga una compra o recibe una venta. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `fee` | number Opcional | Comisión de transacción opcional (comisión/impuesto) en la moneda de la posición de inversión. Se suma a la base de costes de compra y a la salida de efectivo; resta de la ganancia realizada por la venta y de los ingresos en efectivo. Requiere precio. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `price` | number Opcional | Precio opcional por unidad en la moneda de la posición de inversión. Sin él, la posición de inversión cambia, pero su coste promedio no, y una venta no registra ninguna ganancia realizada. Requerido con cash_account_id. minimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza un ingreso o retirada en la divisa de la cuenta de efectivo. Usa un importe con signo.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `amount` | number Obligatorio | Monto firmado en la moneda de la cuenta. |
| `cash_account_id` | string Obligatorio | ID de la cuenta de efectivo. Usa list_positions y seleccione un registro con kind = cash. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza un gasto de inversión independiente descontado de la cuenta de efectivo. Indica un importe positivo.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `amount` | number Obligatorio | Monto de la comisión positiva en la moneda de la cuenta. exclusiveMinimum = 0 |
| `cash_account_id` | string Obligatorio | ID de la cuenta de la que se deduce la comisión. Usa list_positions y seleccione un registro con kind = cash. |
| `asset_id` | string Opcional | Esta comisión se refiere a la tenencia opcional (por ejemplo, una comisión de custodia de ADR). |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza intereses positivos abonados en efectivo e incluidos en los ingresos por inversión.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `amount` | number Obligatorio | Monto de interés positivo en la moneda de la cuenta. exclusiveMinimum = 0 |
| `cash_account_id` | string Obligatorio | ID de la cuenta a la que se le acreditan los intereses. Usa list_positions y seleccione un registro con kind = cash. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza una transferencia vinculada o cambio de divisa con su comisión. Indica el importe recibido en destino en cambios de divisa.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `amount` | number Obligatorio | Monto que sale de la cuenta de origen en la moneda de origen. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Obligatorio | La cuenta que sale el dinero. |
| `to_cash_account_id` | string Obligatorio | La cuenta a la que llega el dinero. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `fee` | number Opcional | Transferencia opcional o comisión FX pagada en la moneda de la cuenta de la comisión. Cuenta como un gasto de inversión y se deshace atómicamente con la transferencia. minimum = 0 |
| `fee_account` | string Opcional | La cuenta cobró la comisión. Para la conversión de moneda, el valor predeterminado es destination. Para transferencias en la misma moneda, el valor predeterminado es source. source · destination |
| `fee_cash_account_id` | string Opcional | Cuenta de efectivo opcional en una tercera divisa para pagar la comisión (p. ej., comisión en USD en un cambio HKD→CNY). Tiene prioridad sobre fee_account. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `received_amount` | number Opcional | Importe que llega a la cuenta de destino en su moneda. Requerido para intercambios de divisas; omitir (o igualar el monto) para transferencias en la misma moneda. exclusiveMinimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza un split, contrasplit o emisión de acciones liberadas en una posición apta usando fecha ex y proporción.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | Una participación cotizada, desde list_positions. |
| `denominator` | integer Obligatorio | Número de acciones antes de la acción corporativa: 1 para una división inversa de 3 por 1, 5 para una división inversa de 1 por 5, o 10 para 2 acciones de bonificación por 10 poseídas. Debe diferir de numerator. minimum = 1 |
| `ex_date` | string Obligatorio | La fecha ex (YYYY-MM-DD) en la que entra en vigor la emisión dividida o de bonificación. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Obligatorio | Acciones posteriores a la acción (por ejemplo, 3 para una división inversa de 3 por 1, 1 para una división inversa de 1 por 5, 12 para una bonificación de 10 por 2). minimum = 1 |
| `kind` | string Opcional | Tipo de acción corporativa opcional. El valor predeterminado es split si numerator > denominator; en caso contrario, reverse_split. split · reverse_split · bonus_issue |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza una venta o reembolso de fondo dentro de las unidades disponibles. Una venta con precio calcula la plusvalía realizada si se conoce el coste.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | La explotación, desde list_positions. |
| `quantity` | number Obligatorio | Unidades negociadas. exclusiveMinimum = 0 |
| `cash_account_id` | string Opcional | Cuenta de efectivo opcional en la misma moneda que paga una compra o recibe una venta. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `fee` | number Opcional | Comisión de transacción opcional (comisión/impuesto) en la moneda de la posición de inversión. Se suma a la base de costes de compra y a la salida de efectivo; resta de la ganancia realizada por la venta y de los ingresos en efectivo. Requiere precio. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `price` | number Opcional | Precio opcional por unidad en la moneda de la posición de inversión. Sin él, la posición de inversión cambia, pero su coste promedio no, y una venta no registra ninguna ganancia realizada. Requerido con cash_account_id. minimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza rendimientos recibidos como unidades adicionales en la posición.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `asset_id` | string Obligatorio | Una participación, de list_positions. |
| `quantity` | number Obligatorio | Unidades recibidas. exclusiveMinimum = 0 |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza la edición de un movimiento de efectivo admitido o transferencia con cambio de divisa vinculada. Los campos válidos dependen del tipo.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `transaction_id` | string Obligatorio | Una identificación de entrada de efectivo de list_transactions. |
| `amount` | number Opcional | Nuevo importe en la moneda de la entrada. Para manualAdjustment, use una cantidad firmada. Para openingBalance, use cero o una cantidad positiva. Las transferencias y cambios de moneda requieren un importe positivo. |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `fee` | number | null Opcional | Para transferencias o cambios FX únicamente: nuevo monto de la comisión en la moneda de la cuenta de la comisión; null o 0 elimina la comisión adjunta. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `received_amount` | number Opcional | Solo para cambios entre divisas FX: nuevo monto recibido en la moneda de destino. exclusiveMinimum = 0 |
| `sent_amount` | number Opcional | Solo para cambios entre divisas FX: nueva cantidad enviada en la moneda de origen. exclusiveMinimum = 0 |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

Escritura · activar registro y confirmar la vista previa

Previsualiza la edición de una operación, corrección de posición o rendimiento en unidades. Los campos editables dependen del tipo de registro.

Campos devueltos (según corresponda) · `status` · `preview` · `change_id` · `can_undo`

| Parámetro | Tipo y obligatoriedad | Significado, valores predeterminados y restricciones |
| --- | --- | --- |
| `transaction_id` | string Obligatorio | Una corrección de compra, venta o retención, desde list_transactions. |
| `action` | string Opcional | Si se omite, se mantiene la dirección comercial existente. Omita este campo para una corrección de posición. buy · sell |
| `average_cost` | number | null Opcional | El coste promedio por unidad de una corrección de tenencia; null deja que se resuelva al precio de mercado. Sólo para una corrección de la posición de inversión. minimum = 0 |
| `date` | string Opcional | Fecha y hora: ISO 8601 (hora local sin desplazamiento horario) o YYYY-MM-DD para las 12:00 de ese día. Por defecto ahora. No puede ser futura. |
| `fee` | number | null Opcional | Comisión de transacción en la moneda del activo; null o 0 lo borra. Por defecto se aplica la comisión actual. No para una corrección de la posición de inversión. minimum = 0 |
| `note` | string Opcional | Nota opcional que se muestra en WorthTrail. maxLength = 500 |
| `price` | number | null Opcional | Precio por unidad en la moneda del activo; null lo borra. Por defecto el precio actual. No para una corrección de la posición de inversión. minimum = 0 |
| `quantity` | number Opcional | Las unidades de una operación (por encima de cero), o la posición de inversión que establece una corrección. El valor predeterminado es el actual. |
| `confirmation` | string Opcional | El código de la vista previa de esta herramienta. Omítelo para obtener primero la vista previa. |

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

- [Referencia de herramientas MCP de WorthTrail](https://worthtrail.app/es/mcp/tools/)
- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Historial de versiones](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
