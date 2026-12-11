[HTML](https://worthtrail.app/es/guides/bulk-investment-transactions/)

# Registrar por lotes las operaciones de un extracto del bróker

Un asistente puede leer una declaración que usted comparte, preparar filas y llamar a la herramienta por lotes nativa de WorthTrail. Una aprobación cubre 1–100 filas. Utilice el CSV y los importadores de capturas de pantalla en el dispositivo cuando tenga una lista de las existencias actuales.

## Elija el punto de partida correcto

Una existencia CSV o una captura de pantalla le brinda posiciones, cantidades y costos en un momento dado. Utilice Importación por lotes para asignar columnas o revisar las existencias reconocidas localmente. Una confirmación comercial o una declaración del corredor ha ejecutado operaciones con fechas y movimientos de efectivo. Entregue ese archivo a una aplicación cliente que pueda leerlo y solicite una tabla con fecha. WorthTrail MCP acepta objetos de transacción. No tiene ningún argumento de carga del archivo de declaración.

## Reconstruir el libro mayor en orden de fecha

- Comience con las tenencias iniciales y el efectivo que realmente se tenía antes de la primera fila. Haga coincidir monedas y etiquetas de cuenta. Verifique el historial existente para ver las filas ya ingresadas. Una instantánea de las tenencias actuales más las mismas compras históricas contarían dos veces las unidades.
- Haga que la aplicación del cliente ordene por tiempo de operación y muestre unidades, precio de ejecución, tarifas, moneda y cuenta de liquidación. Mantenga a un lado las líneas no reconocidas. Omita una fila de comisión separada si ya existe la misma tarifa en una operación.
- Envíe hasta 100 filas a `record_batch_transactions`. Entiende `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` y `cash_transfer`. Los dividendos utilizan herramientas separadas de conciliación o dividendos.
- Compare la vista previa con el estado de cuenta, apruebe todo el lote y verifique las tenencias y el efectivo de cierre. Más de 100 filas necesitan múltiples aprobaciones. Utilice lotes sucesivos más pequeños si una fila depende de un cambio anterior que aún no se ha registrado.

## Ejemplo resuelto

Un estado de cuenta enumera una compra de cinco ETF unidades a $80, un cargo de custodia separado de $2 y $4 de intereses en efectivo. En una cuenta de efectivo existente y de contrapartida, estas se convierten en una compra liquidada por $400, una tarifa en efectivo e intereses en efectivo. El cambio de efectivo esperado es −$398. La aplicación cliente envía las filas en el orden que usted marcó.

## Errores y reintentos seguros

Una vista previa rechazada identifica los índices de filas y no devuelve ningún código. Corrija las filas y obtenga una vista previa nuevamente. En caso de error de confirmación, el controlador de lotes restaura el estado anterior de la cartera. Un lote aceptado tiene un ID de cambio para deshacer. Un tiempo de espera puede ocultar una confirmación exitosa. Verifique los cambios del agente y el historial de transacciones antes de volver a enviar. Esta herramienta no tiene una clave duplicada general ni una garantía de durabilidad contra fallas en lotes separados.

## Preguntas frecuentes

### ¿Puedo ingresar operaciones de hace varios años?

Sí, dentro de las reglas de fechas del libro mayor. Una operación no puede preceder a la fecha de apertura de la posición de inversión. Reconstruya la posición de apertura, verifique las fechas y concilie cada período del estado de cuenta antes de continuar.

### ¿Una confirmación cubre todo el expediente?

Cubre exactamente un lote presentado con los mismos argumentos. Un archivo puede requerir varios lotes u otras herramientas, cada uno con su propia vista previa.

Los lotes de transacciones nativas llegaron a Mac en 1.4.64. Las sesiones LAN iPhone y iPad llegaron en 1.4.65. Reglas comparadas con 1.4.69.

## Guías relacionadas

- [Registrar operaciones con acciones y fondos con un asistente de IA](https://worthtrail.app/es/guides/ai-investment-tracker/)
- [Operaciones de inversión y movimientos de efectivo](https://worthtrail.app/es/mcp/tools/transactions/)
- [Dividendos y conciliación de extractos](https://worthtrail.app/es/mcp/tools/income/)
- [Consultar la cartera y registrar operaciones con Claude Code](https://worthtrail.app/es/guides/claude-mcp-net-worth-tracker/)
- [Registrar operaciones con acciones y fondos con Codex](https://worthtrail.app/es/guides/codex-investment-tracking/)
- [Historial de versiones de cartera y MCP](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
