[HTML](https://worthtrail.app/es/guides/claude-mcp-net-worth-tracker/)

# Usa Claude Code para consultar tu cartera y registrar una operación

Ejecuta Claude Code en el Mac donde tienes WorthTrail o desde un PC Windows o Mac en el mismo Wi-Fi de confianza o Punto de acceso personal que tu iPhone o iPad. Mantén WorthTrail en primer plano durante la sesión móvil. Empieza con una consulta de lectura como «¿Cuál es el total de mis activos y deudas?» y activa el registro solo cuando quieras que Claude Code prepare y aplique asientos.

## Conecta desde el terminal

- En Mac, abre Acceso de agentes. En iPhone o iPad, inicia la sesión, concede permiso de Red local y permanece en la pantalla Acceso de agentes dentro de un Wi-Fi de confianza o Punto de acceso personal.
- En el ordenador, usa la URL y el token que muestra WorthTrail. Para el puerto predeterminado de Mac, el siguiente comando registra un servidor a nivel de usuario. Sustituye la URL por la que muestra el teléfono si usas una sesión en red local.
- En Claude Code, ejecuta `/mcp` para revisar la conexión. Pide primero `get_net_worth` y `list_positions` antes de habilitar escrituras.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## De la primera lectura a un asiento confirmado

Prueba con: «¿Cuáles de mis fondos tienen un coste registrado?» Después activa «Permitir que los agentes registren cambios» y pregunta: «Muéstrame la vista previa de la compra de 12 participaciones adicionales en esta posición a 8,50 en su propia divisa». Revisa posición, fecha de ejecución, precio y cuenta de efectivo. Tras tu aprobación, Claude envía los mismos parámetros junto con el código. Pide la lista de transacciones de la posición para verificar el resultado.

## Claude Desktop y conectores remotos

El comando de terminal configura Claude Code. Los conectores personalizados remotos de Anthropic se conectan desde su nube, incluso cuando se añaden desde el chat de Desktop. Un punto de conexión HTTP local en el dispositivo requiere un entorno cliente con ruta local. Comprueba qué interfaz de Claude ejecuta la conexión al servidor antes de seguir una guía de configuración. [Documentación MCP de Claude Code](https://code.claude.com/docs/en/mcp) · [Requisitos de conectores de Anthropic](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Preguntas frecuentes

### Mi teléfono muestra una dirección, pero Claude no consigue conectarse. ¿Qué debo comprobar?

Utiliza la dirección LAN y el puerto exactos que aparecen en pantalla, mantén la pantalla abierta y usa el token activo. En un ordenador, 127.0.0.1 apunta siempre al propio ordenador.

Los lotes nativos de transacciones llegaron a Mac en 1.4.64 y las sesiones en red local en iPhone y iPad en 1.4.65. Reglas verificadas con 1.4.69.

## Guías relacionadas

- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Registra un extracto de operaciones históricas en un solo lote revisado](https://worthtrail.app/es/guides/bulk-investment-transactions/)
- [Registra operaciones de acciones y fondos con Codex](https://worthtrail.app/es/guides/codex-investment-tracking/)
- [Operaciones de inversión y efectivo](https://worthtrail.app/es/mcp/tools/transactions/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
