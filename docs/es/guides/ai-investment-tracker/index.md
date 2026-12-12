[HTML](https://worthtrail.app/es/guides/ai-investment-tracker/)

# Registra operaciones de acciones y fondos con un asistente de IA

Cuéntale a un asistente conectado qué has comprado o vendido. WorthTrail calcula el efecto en tu diario de inversión y te devuelve una vista previa. Tú decides si se guarda. La posición resultante aparece junto a tu efectivo, depósitos a plazo fijo y deudas en tu patrimonio neto.

## Empieza por el justificante de la operación

Para una compra de acciones necesitas la posición, la fecha de operación y el número de títulos. Añade el precio de ejecución y la comisión para llevar el control del coste. En un fondo de inversión, utiliza las participaciones confirmadas y el valor liquidativo (VL) que figuren en la confirmación. Un cargo bancario por sí solo puede incluir comisiones o corresponder a una orden aún pendiente de liquidar.

## De una frase a una operación registrada

- Activa Acceso de agentes en WorthTrail y conecta tu cliente. Pídele que liste tus posiciones y comprueba el símbolo, la divisa y la etiqueta de cuenta. Si es una posición nueva, crea primero su posición inicial.
- Para una posición existente en USD, prueba con: «Registra mi compra del 2 de junio de 10 acciones a 125 $, con 1 $ de comisión. Muéstrame primero la vista previa». El agente usa `record_buy` con el ID de la posición, la cantidad, el precio, la comisión y la fecha. La cuenta de efectivo vinculada debe estar en USD.
- Comprueba el incremento de 10 acciones y la comisión. En acciones ordinarias con liquidación vinculada, la salida de efectivo es de 1.251 $. Aprueba la operación en la conversación y el cliente repetirá la llamada con el código de confirmación. Verifica el asiento con `list_transactions`.

## Suscripción y reembolso de un fondo

Para un fondo existente en CNY, «Suscribe 800 participaciones confirmadas a un VL de 1,25 con 2 ¥ de comisión» se traduce en `record_buy`. «Reembolsa 300 participaciones a un VL de 1,30, comisión de 1 ¥» corresponde a `record_sell`. Indica las fechas reales de ejecución. Puedes revisarlos por separado o pedir una única vista previa por lotes. Para vender es necesario disponer de participaciones suficientes en la fecha de operación.

## Preguntas frecuentes

### ¿Puede mi asistente leer una captura de pantalla?

Depende del cliente y del formato de archivo. Pídele que extraiga una tabla borrador y marque los campos poco legibles. WorthTrail MCP recibe parámetros estructurados; para crear posiciones directamente desde capturas, la app cuenta con su propio importador local en el dispositivo.

### ¿Lanza una orden real en bolsa?

No. El cambio solo actualiza tu registro personal. Las cotizaciones se refrescan de forma independiente. Ni el acceso a tu bróker ni el envío de órdenes forman parte de este flujo.

Los lotes nativos de transacciones llegaron a Mac en 1.4.64 y las sesiones en red local en iPhone y iPad en 1.4.65. Reglas verificadas con 1.4.69.

## Guías relacionadas

- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Registra un extracto de operaciones históricas en un solo lote revisado](https://worthtrail.app/es/guides/bulk-investment-transactions/)
- [Entiende qué ha cambiado en tus posiciones y en tu rentabilidad](https://worthtrail.app/es/guides/investment-performance/)
- [Operaciones de inversión y efectivo](https://worthtrail.app/es/mcp/tools/transactions/)
- [Historial de versiones](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
