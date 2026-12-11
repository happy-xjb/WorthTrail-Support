[HTML](https://worthtrail.app/es/guides/multi-account-portfolio/)

# Consultar posiciones, efectivo y deudas de varias cuentas

Puede realizar un seguimiento de varios corredores, una plataforma de fondos, depósitos y una hipoteca juntos sin conectar ninguna de esas cuentas. Las etiquetas de cuenta conservan el lugar al que pertenece cada posición. Las cotizaciones de mercado y las tasas FX valoran las posiciones de inversión que registre.

## Configurar una vista de cuenta

- Cree un grupo de etiquetas para cuentas y una etiqueta para cada corretaje, banco o plataforma de fondos. Registre cada saldo de tenencia y liquidación una vez. Agregue los pasivos por separado.
- Etiquetar posiciones y efectivo con la cuenta correspondiente. Si el mismo ETF se mantiene en dos corredores con costos diferentes, mantenga dos posiciones etiquetadas. En MCP, verifique las coincidencias existentes antes de elegir permitir un símbolo duplicado.
- Elija la moneda de sus informes. Revise los activos y pasivos en la descripción general y luego compare los grupos de cuentas. Las transferencias entre sus cuentas de efectivo rastreadas se pueden registrar como una transferencia vinculada.

## Ejemplo con dos corredores

Coloque un USD ETF y su saldo USD en el Agente A. Etiquete un fondo CNY y su efectivo en el Agente B. La cartera valora ambos en su moneda base. Agregue su depósito y préstamo pendiente para ver el patrimonio neto del hogar. Utilice `list_tags` y `get_allocation` con el grupo de etiquetas de cuenta para leer los activos, pasivos y valor neto de cada grupo.

## Preguntas frecuentes

### ¿Las nuevas operaciones de mi corredor aparecerán automáticamente?

Usted registra o importa las operaciones. Las actualizaciones automáticas de precios cambian las valoraciones. La sincronización privada iCloud opcional transporta sus datos WorthTrail a través de sus dispositivos.

### ¿Existe una herramienta de conexión de cuenta de corretaje independiente?

Utilice etiquetas de cuenta y los ID de tenencias y cuentas de efectivo. MCP puede enumerarlos y su asignación. No inicia sesión en los corredores.

Verificado con WorthTrail 1.4.69 para iOS/iPadOS 17+ y macOS 14+.

## Guías relacionadas

- [Entender la evolución de las posiciones y su rentabilidad](https://worthtrail.app/es/guides/investment-performance/)
- [Llevar un registro de inversiones sin conectar el banco](https://worthtrail.app/es/guides/no-bank-login-net-worth-tracker/)
- [Registrar operaciones con acciones y fondos con un asistente de IA](https://worthtrail.app/es/guides/ai-investment-tracker/)
- [Cartera, rendimiento y capturas](https://worthtrail.app/es/mcp/tools/portfolio/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-12
