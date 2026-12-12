[HTML](https://worthtrail.app/es/guides/investment-performance/)

# Entiende qué ha cambiado en tus posiciones y en tu rentabilidad

WorthTrail te muestra qué tienes hoy y cómo ha evolucionado con el tiempo. El coste inicial y las operaciones con precio alimentan el informe de costes; los registros diarios y los flujos de capital respaldan el Calendario PyG y la curva de rendimiento.

## Cómo se refleja una venta frente a la posición restante

Imagina que empiezas con 10 acciones a un coste registrado de 100 $ cada una y vendes cuatro a 110 $ cada una con 2 $ de comisión de venta. Sin otros ajustes, la plusvalía realizada es de 38 $. Quedan seis acciones: a una cotización de 110 $, su ganancia latente es de 60 $. Las variaciones posteriores del precio solo afectarán a esas seis acciones abiertas.

## Dónde consultar las cifras

- Introduce las unidades y el coste inicial, y registra compras y ventas con sus precios y comisiones reales. Una venta sin precio, solo con cantidad, no permite calcular la plusvalía realizada.
- Abre Rendimiento para consultar el desglose de costes, el calendario o la curva del periodo. Comprueba que el rango de fechas y el ámbito coincidan con tu consulta.
- Mediante MCP, solicita `get_cost_basis` para las posiciones con coste y resultados cerrados, o `get_daily_earnings` para el PyG del calendario. Usa `get_performance` con `range: 1M` para la vista mensual.

## Separa la rentabilidad de inversión de tus aportaciones

Un ingreso aumenta el saldo de la cuenta, pero el cálculo de ganancias ajusta los flujos de capital. Además, una variación del patrimonio neto puede reflejar deudas y cambios de divisa. Revisa siempre la divisa base, el historial de precios y el periodo al cuadrar cifras.

## Preguntas frecuentes

### ¿Por qué falta una ganancia?

Las posiciones sin coste registrado pueden tener valor de mercado, pero el informe de costes solo incluye las que tienen coste anotado. Además, una variación de periodo puede no estar disponible si aún no hay historial suficiente.

Verificado con WorthTrail 1.4.69 para iOS/iPadOS 17+ y macOS 14+.

## Guías relacionadas

- [Consulta tus posiciones en distintos brókeres junto al efectivo y las deudas](https://worthtrail.app/es/guides/multi-account-portfolio/)
- [Registra operaciones de acciones y fondos con un asistente de IA](https://worthtrail.app/es/guides/ai-investment-tracker/)
- [Cartera, rendimiento e instantáneas](https://worthtrail.app/es/mcp/tools/portfolio/)
- [Historial de versiones](https://worthtrail.app/es/changelog/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
