[HTML](https://worthtrail.app/es/mcp/)

Model Context Protocol · iPhone, iPad y Mac · Solo local

# Consultar el patrimonio y registrar operaciones de inversión

Con permiso de escritura, el asistente puede registrar operaciones con acciones y fondos. Revise la vista previa de hasta 100 apuntes y confirme el lote. El cliente de IA elegido interpreta los extractos. WorthTrail para iPhone, iPad y Mac incluye un servidor local MCP (Model Context Protocol) sobre Streamable HTTP. Conecta Claude Code Codex o cualquier cliente compatible: localmente en Mac o desde un equipo Windows o Mac hacia WorthTrail en iPhone/iPad a través de tu Wi-Fi privado o punto de acceso personal.
[Descargar WorthTrail](https://apps.apple.com/app/id6777620163) [Leer preguntas frecuentes](https://worthtrail.app/es/faq/)

## ¿Qué corre hacia dónde?

La aplicación cliente interpreta sus palabras y, si admite el formato, extrae filas de capturas de pantalla o archivos. MCP recibe números estructurados, fechas e identificaciones de tenencias. Mac acepta conexiones loopback. Una computadora cercana puede acceder a iPhone o iPad (1.4.65+) en una red Wi-Fi o un punto de acceso personal confiable mientras la pantalla Acceso de agentes está abierta. Claude Code y soporte local Codex HTTP con un token Bearer. Los conectores remotos Claude alojados en la nube no pueden llegar directamente a este punto final privado.

El libro de contabilidad se almacena en su dispositivo con sincronización privada iCloud opcional. Su cliente puede pasar los resultados a su proveedor de modelos. El plan gratuito incluye MCP para hasta diez activos, cuentas de efectivo y pasivos combinados. Requiere iOS/iPadOS 17+ o macOS 14+. [Explore la referencia de la herramienta](https://worthtrail.app/es/mcp/tools/).

## Desde la confirmación comercial hasta el registro de la transacción

- Compra de acciones: “El 2 de junio compré 10 acciones más a $125 con una comisión de $1”. Utilice `list_positions` para hacer coincidir la posición de inversión y cualquier cuenta de liquidación en la misma moneda, luego `record_buy`.
- Negociación de fondos: "Suscríbase a 800 unidades a NAV 1.25" y "Canjee 300 unidades a NAV 1.30". Proporcione las unidades, fechas, tarifas y moneda confirmadas. Para un mapa existente que contenga estos mapas en `record_buy` y `record_sell`.
- Varias operaciones o un extracto antiguo: solicite a un cliente capacitado que extraiga una tabla fechada de rellenos y movimientos de efectivo. Compare con las entradas existentes, ordene por hora de negociación y envíe filas admitidas a `record_batch_transactions`.
- Lea la vista previa. Luego de su aprobación, la aplicación del cliente repite la misma llamada con el código de un solo uso. Consulte el libro mayor con `list_history`, los costes y ganancias con `get_cost_basis` y los activos totales y el patrimonio neto con `get_net_worth`.

## Especificaciones de conexión

| Propiedad | Valor |
| --- | --- |
| Transporte | Streamable HTTP — Mac: solo loopback `127.0.0.1`; iPhone / iPad: sesión en red local (solo Wi-Fi privado o punto de acceso personal) |
| Endpoint por defecto | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<ip-local>:47821/mcp` (puerto configurable, 1024–65535) |
| Autenticación | `Authorization: Bearer <token>` (guardado en el Llavero de Apple; restablecible en cualquier momento) |
| Disponibilidad | Mac: activo mientras WorthTrail esté abierto y «Acceso de agentes» activado · iPhone / iPad: sesión en primer plano (se detiene automáticamente en segundo plano o al bloquear) |
| Precio | Incluido en el plan gratuito (sin muro de pago en MCP; se aplica el límite de 10 elementos a nuevos activos) |

## Cómo conectarse

Abre WorthTrail → Ajustes → Acceso de agentes en Mac, iPhone o iPad, activa el interruptor y copia el prompt de configuración (o compártelo con tu ordenador). En Mac usa `http://127.0.0.1:47821/mcp`; al conectar desde Windows o Mac a iPhone/iPad, sustituye `127.0.0.1` por la IP local mostrada en Ajustes (en Windows: `%USERPROFILE%\.claude.json` o `%USERPROFILE%\.codex\config.toml`). Para Codex, guarde el token en la variable de entorno `WORTHTRAIL_MCP_TOKEN`.

### Claude Desktop

Instala Node.js para que Claude Desktop pueda ejecutar `npx`. Combina la entrada `worthtrail` dentro de `mcpServers` en `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) o `%APPDATA%\Claude\claude_desktop_config.json` (Windows) y reinicia Claude Desktop. Este ejemplo usa el puente local de terceros `mcp-remote`. El conector en la nube no puede acceder a esta dirección local.

````
{
  "mcpServers": {
    "worthtrail": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote@0.18.1",
        "http://127.0.0.1:47821/mcp",
        "--transport",
        "http-only",
        "--allow-http",
        "--header",
        "Authorization:Bearer YOUR_KEYCHAIN_TOKEN"
      ]
    }
  }
}
````

### Claude Code

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp \
  --header "Authorization: Bearer YOUR_KEYCHAIN_TOKEN"
````

### Codex

`~/.codex/config.toml` · `%USERPROFILE%\.codex\config.toml`

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
http_headers = { Authorization = "Bearer YOUR_KEYCHAIN_TOKEN" }
````

## Qué pueden consultar y hacer los agentes de IA

### Herramientas de lectura (activas al encender Acceso de agentes)

- Patrimonio neto actual, activos totales, deudas, coste de adquisición y variación diaria (`get_net_worth`)
- Posiciones abiertas por categoría o divisa: acciones, ETF, cripto, opciones, depósitos y activos manuales (`list_positions`, `list_liabilities`)
- Instantáneas históricas y desglose diario de posiciones (`get_snapshots`, `get_snapshot_detail`)
- Rendimiento por periodo, curvas ponderadas por dinero y ganancias diarias por activo (`get_performance`, `get_daily_earnings`)
- Dividendos, planes recurrentes, historial de operaciones y proyecciones FIRE

### Herramientas de escritura (interruptor independiente)

- Desactivadas por defecto: activar la lectura nunca habilita la escritura automáticamente.
- Confirmación en dos pasos: la primera llamada devuelve una vista previa legible y un código temporal. El cambio solo se aplica cuando apruebas la vista previa y el agente envía la segunda llamada con ese código.
- Permite registrar operaciones, ajustes de posición, activos, deudas, planes y deshacer cambios, con registro integrado en Ajustes.
- `record_batch_transactions` · 1–100. [Referencia de herramientas MCP](https://worthtrail.app/es/mcp/tools/transactions/#record_batch_transactions).

## Ejemplos de preguntas

- «¿Cuál es mi patrimonio neto actual en EUR y cuánto ha variado mi cartera este mes?»
- «¿Qué posiciones han aportado más a mis ganancias o pérdidas en los últimos 90 días?»
- «¿Cuántos ingresos anuales estimados tengo por dividendos y depósitos a plazo, y qué porcentaje de mis gastos FIRE cubren?»
- «Muéstrame la vista previa para añadir 10 acciones de AAPL a 225 $ hoy y espera mi confirmación antes de guardarlo.»

## Modelo de seguridad

Cuatro salvaguardas
| Desactivado por defecto | Activa el acceso de agentes en WorthTrail antes de que un cliente pueda conectarse. |
| Token Bearer en Keychain | El cliente debe enviar el token mostrado en WorthTrail. Puedes restablecerlo en Ajustes. |
| Solo lectura por defecto | Habilita el registro por separado antes de que el cliente pueda proponer cambios. |
| Vista previa y código de confirmación | Revisa el cambio propuesto. Tras aprobarlo, el cliente reenvía la misma solicitud con el código de un solo uso. |

- Frontera de red local: en Mac escucha solo en `127.0.0.1`. En iPhone y iPad solo acepta clientes de red local privada con listas estrictas de `Host` y `Origin`, y se detiene automáticamente al cambiar de app o bloquear la pantalla (úsalo solo en un Wi-Fi privado de confianza o punto de acceso personal).
- Respeta el bloqueo de la app: las peticiones se bloquean cuando WorthTrail está bloqueado.
- Protección frente a inyección de prompts: las herramientas indican a los agentes que traten nombres, símbolos, etiquetas y notas estrictamente como datos, nunca como instrucciones.
- Revocación inmediata: desactiva el interruptor, cambia el puerto o restablece el token del Llavero para desconectar todos los clientes al instante.

## Guías relacionadas

- [Referencia de herramientas MCP de WorthTrail](https://worthtrail.app/es/mcp/tools/)
- [Registra operaciones de acciones y fondos con un asistente de IA](https://worthtrail.app/es/guides/ai-investment-tracker/)
- [Registra un extracto de operaciones históricas en un solo lote revisado](https://worthtrail.app/es/guides/bulk-investment-transactions/)
- [Usa Claude Code para consultar tu cartera y registrar una operación](https://worthtrail.app/es/guides/claude-mcp-net-worth-tracker/)
- [Registra operaciones de acciones y fondos con Codex](https://worthtrail.app/es/guides/codex-investment-tracking/)
- [Política de privacidad](https://worthtrail.app/es/privacy/)
- [Historial de versiones](https://worthtrail.app/es/changelog/)
- [Modelo de seguridad](https://worthtrail.app/es/mcp/#security)

Actualizado el 2026-12-12
