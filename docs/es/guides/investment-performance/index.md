[HTML](https://worthtrail.app/es/guides/investment-performance/)

# Entender la evolución de las posiciones y su rentabilidad

WorthTrail muestra lo que posee hoy y su desempeño a lo largo del tiempo. Los costos de apertura y las operaciones con precios respaldan los informes basados en costos. Los registros diarios y los flujos de efectivo respaldan el calendario de ganancias y la curva de desempeño.

## Leer una venta contra la participación restante

Comience con 10 acciones a un costo registrado de $100 cada una. Venda cuatro por $110 cada uno con una tarifa de venta de $2. Sin otros ajustes, la ganancia realizada es de $38. Quedan seis acciones. Con una cotización de $110, su ganancia no realizada es de $60. Los cambios de cotización posteriores afectan a las seis acciones abiertas.

## Encuentra las figuras

- Ingrese las unidades de apertura y el costo, luego registre las compras y ventas con los precios y tarifas reales. Una venta de cantidad únicamente no puede establecer una ganancia realizada.
- Abra Rendimiento para revisar el desglose de costos, el calendario o la curva del período. Verifique que el rango de fechas y el alcance coincidan con la pregunta.
- A través de MCP solicite `get_cost_basis` para tenencias valoradas y resultados cerrados, o `get_daily_earnings` para el calendario P&L. Utilice `get_performance` con `range: 1M` para obtener una vista mensual.

## Separar el retorno de la inversión del dinero agregado

Un depósito aumenta el saldo de la cuenta. El cálculo de las ganancias se ajusta a los flujos de capital. Un cambio en el patrimonio neto también puede incluir pasivos y movimientos del tipo de cambio. Verifique la moneda base, el historial de precios y el período del informe al conciliar cifras.

## Preguntas frecuentes

### ¿Por qué falta una ganancia?

Las participaciones sin un costo registrado aún pueden tener un valor de mercado. El informe de costos identifica posiciones con costo. Un cambio de período puede no estar disponible cuando no hay suficiente historial.

Verificado con WorthTrail 1.4.69 para iOS/iPadOS 17+ y macOS 14+.

## Guías relacionadas

- [Consultar posiciones, efectivo y deudas de varias cuentas](https://worthtrail.app/es/guides/multi-account-portfolio/)
- [Registrar operaciones con acciones y fondos con un asistente de IA](https://worthtrail.app/es/guides/ai-investment-tracker/)
- [Cartera, rendimiento y capturas](https://worthtrail.app/es/mcp/tools/portfolio/)
- [Historial de versiones de cartera y MCP](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
