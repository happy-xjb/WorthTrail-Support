[HTML](https://worthtrail.app/es/guides/claude-mcp-net-worth-tracker/)

# Consultar la cartera y registrar operaciones con Claude Code

Utilice Claude Code en la computadora que pueda alcanzar WorthTrail. Comience con una lectura como "¿Cuáles son mis activos y pasivos totales?" Habilite la grabación cuando desee que Claude redacte y aplique asientos contables.

## Conectar desde la terminal

- En Mac, abra Acceso de agentes. En iPhone o iPad, inicie la sesión, permita el acceso a la red local y permanezca en la pantalla Acceso de agentes en Wi-Fi o punto de acceso personal confiable.
- En la computadora, use la URL y el token que se muestran en WorthTrail. Para el puerto Mac predeterminado, el siguiente comando registra un servidor de ámbito de usuario. Sustituya la URL que se muestra en el teléfono por una sesión LAN.
- En Claude Code abra `/mcp` para inspeccionar la conexión. Solicite `get_net_worth` y `list_positions` antes de habilitar las escrituras.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Desde la primera lectura hasta una entrada confirmada

Pruebe "¿Cuál de mis fondos tiene un costo registrado?" Luego habilite Permitir que los agentes registren cambios y pregunte "Vista previa de una compra de 12 unidades más en esta participación a 8.50 en su propia moneda". Consulta la posición de inversión, fecha de ejecución, precio y cuenta de efectivo. Después de la aprobación, Claude envía los mismos argumentos con el código. Solicite la lista de transacciones de la posición de inversión para verificar el resultado.

## Claude Conectores de escritorio y remotos

El comando de terminal configura Claude Code. Los conectores personalizados remotos de Anthropic se conectan desde su nube, incluso cuando se agregan al chat de escritorio. Un punto final HTTP local del dispositivo requiere un tiempo de ejecución de cliente con una ruta local. Verifique qué superficie Claude está ejecutando la conexión del servidor antes de usar una receta de configuración. [Claude Code MCP documentación](https://code.claude.com/docs/en/mcp) · [Requisitos del conector antrópico](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Preguntas frecuentes

### Mi teléfono muestra una dirección pero Claude no puede conectarse. ¿Qué debo comprobar?

Utilice la dirección LAN y el puerto mostrados, mantenga la pantalla abierta y utilice el token actual. En una computadora, 127.0.0.1 apunta a la computadora misma.

Los lotes de transacciones nativas llegaron a Mac en 1.4.64. Las sesiones LAN iPhone y iPad llegaron en 1.4.65. Reglas comparadas con 1.4.69.

## Guías relacionadas

- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Registrar por lotes las operaciones de un extracto del bróker](https://worthtrail.app/es/guides/bulk-investment-transactions/)
- [Registrar operaciones con acciones y fondos con Codex](https://worthtrail.app/es/guides/codex-investment-tracking/)
- [Operaciones de inversión y movimientos de efectivo](https://worthtrail.app/es/mcp/tools/transactions/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-12
