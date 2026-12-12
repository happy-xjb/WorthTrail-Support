[HTML](https://worthtrail.app/es/guides/bulk-investment-transactions/)

# Registra un extracto de operaciones históricas en un solo lote revisado

Un asistente puede leer un extracto que le compartas, preparar las filas y llamar a la herramienta nativa por lotes de WorthTrail. Una única aprobación cubre de 1 a 100 filas. Utiliza la importación CSV o la captura de pantalla en el dispositivo cuando solo tengas un listado de posiciones actuales.

## Elige el punto de partida adecuado

Un CSV o una captura de pantalla de cartera recoge posiciones, cantidades y costes en una fecha concreta. Usa la Importación por lotes para asignar columnas o revisar las posiciones detectadas en local. En cambio, un justificante o extracto de bróker contiene ejecuciones fechadas y movimientos de efectivo. Entrega ese archivo a un cliente que pueda leerlo y pídele una tabla ordenada por fecha. WorthTrail MCP recibe objetos de transacción y no admite la subida directa de archivos de extracto.

## Reconstruye el historial en orden cronológico

- Empieza con las posiciones iniciales y el efectivo real que tenías antes de la primera fila. Comprueba divisas y etiquetas de cuenta, y revisa el historial existente para no duplicar asientos ya registrados. Sumar una foto actual de posiciones más esas mismas compras históricas duplicaría los títulos.
- Pide al cliente que ordene por fecha y hora de operación y muestre títulos, precio de ejecución, comisiones, divisa y cuenta de efectivo de liquidación. Aparta las líneas no reconocidas y omite una fila independiente de comisión si ese mismo coste ya figura en la operación.
- Envía hasta 100 filas a `record_batch_transactions`, que admite `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` y `cash_transfer`. Los dividendos se registran con las herramientas específicas de dividendos o conciliación.
- Compara la vista previa con el extracto, aprueba el lote completo y comprueba posiciones y saldo final de efectivo. Más de 100 filas requieren varias aprobaciones. Usa lotes sucesivos más pequeños si una fila depende de un cambio anterior aún no guardado.

## Ejemplo práctico

Un extracto incluye la compra de cinco participaciones de un ETF a 80 $, una comisión de custodia aparte de 2 $ y 4 $ de intereses en efectivo. Sobre una posición existente y su cuenta de efectivo correspondiente, se convierten en una compra liquidada por 400 $, una comisión en efectivo y un ingreso por intereses. La variación esperada del efectivo es de −398 $. El cliente envía las filas en el orden que has verificado.

## Errores y reintentos seguros

Una vista previa rechazada señala los índices de las filas con error y no devuelve código de confirmación. Corrige esas filas y vuelve a solicitar la vista previa. Si se produce un error al confirmar, el gestor de lotes restaura el estado previo de la cartera. Un lote aceptado recibe un único ID de cambio para deshacerlo en bloque. Como un tiempo de espera agotado puede ocultar un registro completado, revisa siempre los cambios del agente y el historial de transacciones antes de reenviar. Esta herramienta no ofrece una clave general de deduplicación ni garantía de durabilidad ante cierres inesperados entre lotes distintos.

## Preguntas frecuentes

### ¿Puedo introducir operaciones de hace varios años?

Sí, dentro de las reglas de fechas del diario. Una operación no puede ser anterior a la fecha de apertura de la posición. Reconstruye la posición inicial, comprueba las fechas y concilia cada periodo del extracto antes de continuar.

### ¿Una sola confirmación cubre todo el archivo?

Cubre exactamente un lote enviado con los mismos parámetros. Un archivo largo puede requerir varios lotes u otras herramientas, cada uno con su propia vista previa.

Los lotes nativos de transacciones llegaron a Mac en 1.4.64 y las sesiones en red local en iPhone y iPad en 1.4.65. Reglas verificadas con 1.4.69.

## Guías relacionadas

- [Registra operaciones de acciones y fondos con un asistente de IA](https://worthtrail.app/es/guides/ai-investment-tracker/)
- [Operaciones de inversión y efectivo](https://worthtrail.app/es/mcp/tools/transactions/)
- [Dividendos y conciliación de extractos](https://worthtrail.app/es/mcp/tools/income/)
- [Usa Claude Code para consultar tu cartera y registrar una operación](https://worthtrail.app/es/guides/claude-mcp-net-worth-tracker/)
- [Registra operaciones de acciones y fondos con Codex](https://worthtrail.app/es/guides/codex-investment-tracking/)
- [Historial de versiones](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
