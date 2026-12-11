[HTML](https://worthtrail.app/es/guides/ai-investment-tracker/)

# Registrar operaciones con acciones y fondos con un asistente de IA

Cuéntale a un asistente conectado lo que compraste o vendiste. WorthTrail encuentra el efecto en su diario de inversiones y devuelve una vista previa. Tú decides si grabarlo. La participación resultante se sitúa junto a su efectivo, depósitos y deudas en el patrimonio neto.

## Comience con la confirmación comercial

Para comprar acciones necesita la posición de inversión, la fecha de negociación y el número de acciones. Incluya el precio de ejecución y la comisión para realizar un seguimiento del costo. Para un fondo mutuo, utilice las unidades confirmadas y negocie NAV en la confirmación. Un importe debitado únicamente de su banco puede incluir una tarifa o cubrir un pedido aún pendiente de asignación.

## De una frase a un oficio registrado

- Habilite Acceso de agentes en WorthTrail y conecte su cliente. Pídale que enumere las posiciones. Haga coincidir el símbolo, la moneda y la etiqueta de cuenta. Si se trata de una participación nueva, establezca primero su posición de apertura.
- Para un puesto USD existente, intente "Registrar mi compra del 2 de junio de 10 acciones a $125, con una comisión de $1. Muéstreme la vista previa primero". El agente utiliza `record_buy` con su ID de explotación, cantidad, precio, tarifa y fecha. Una cuenta de efectivo vinculada debe estar en USD.
- Consulta el aumento de 10 acción y la tarifa. Con acciones ordinarias y liquidación vinculada, la salida de efectivo es de $1,251. Aprobar en la conversación. La aplicación cliente repite la llamada con el código de confirmación. Verifique la entrada con `list_transactions`.

## Compra de participaciones del fondo y reembolso

Para un fondo CNY existente, “Suscríbase a 800 unidades confirmadas en NAV 1.25, con una tarifa de ¥2” se asigna a `record_buy`. “Canjee 300 unidades a NAV 1.30, tarifa ¥1” se asigna a `record_sell`. Proporcione las fechas reales de ejecución. Revíselos por separado o solicite una vista previa de un lote. La venta requiere suficientes unidades en la fecha de negociación.

## Preguntas frecuentes

### ¿Puede mi asistente leer una captura de pantalla?

Eso depende de la aplicación cliente y del formato de archivo. Pídale que extraiga un borrador de tabla y marque los campos ilegibles. WorthTrail MCP recibe argumentos estructurados. El importador de capturas de pantalla independiente en el dispositivo de la aplicación crea existencias.

### ¿Hace un pedido en vivo?

No. El cambio actualiza su libro de contabilidad personal. Las cotizaciones se pueden actualizar de forma independiente. El inicio de sesión de un corredor y la conexión de enrutamiento de pedidos están fuera de este flujo de trabajo.

Los lotes de transacciones nativas llegaron a Mac en 1.4.64. Las sesiones LAN iPhone y iPad llegaron en 1.4.65. Reglas comparadas con 1.4.69.

## Guías relacionadas

- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Registrar por lotes las operaciones de un extracto del bróker](https://worthtrail.app/es/guides/bulk-investment-transactions/)
- [Entender la evolución de las posiciones y su rentabilidad](https://worthtrail.app/es/guides/investment-performance/)
- [Operaciones de inversión y movimientos de efectivo](https://worthtrail.app/es/mcp/tools/transactions/)
- [Historial de versiones de cartera y MCP](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
