[HTML](https://worthtrail.app/es/guides/codex-investment-tracking/)

# Registrar operaciones con acciones y fondos con Codex

Un cliente Codex local puede leer WorthTrail sobre Streamable HTTP y preparar entradas de transacciones. Utilice una computadora con acceso al punto final de loopback de Mac o a la sesión de red privada activa de iPhone o iPad.

## Configura Codex en tu computadora

- Abra Acceso de agentes en WorthTrail. Copie el punto final y coloque su token en la variable de entorno `WORTHTRAIL_MCP_TOKEN` disponible para su proceso Codex.
- Agregue lo siguiente a su configuración de usuario Codex (`~/.codex/config.toml`). Para un iPhone o iPad, use su dirección mostrada en lugar de localhost. Mantenga las credenciales en su computadora.
- Abra una sesión Codex local y verifique `codex mcp list`. Pídale que enumere las posiciones y sus monedas antes de registrar nada.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Vista previa del reembolso de un fondo

Pregunte "Coteje este estado de cuenta con mi fondo bajo el corredor B. Obtenga una vista previa del canje de 50 unidades a 1.20, tarifa 0.50, en la moneda del fondo". Codex proporciona la identificación coincidente a `record_sell`. Consultar fecha de ejecución y unidades restantes. Con la grabación habilitada, apruebe la vista previa y solicite a Codex que verifique la fila almacenada.

Para un archivo de declaración local, otorgue a la aplicación cliente acceso solo al archivo relevante. Solicite un borrador de filas ambiguas antes de enviar cualquier llamada de escritura. [Codex MCP configuración](https://developers.openai.com/codex/mcp/).

## Preguntas frecuentes

### ¿La conexión Codex le otorga autoridad comercial?

Puede consultar y, con la grabación habilitada, actualizar su libro mayor WorthTrail. El servicio no tiene credenciales comerciales de corretaje.

### ¿Por qué expiró una llamada confirmada?

Verifique la sesión actual y el token. Solicite una vista previa nueva, revise las filas nuevamente y envíe el nuevo código con los argumentos sin cambios.

Los lotes de transacciones nativas llegaron a Mac en 1.4.64. Las sesiones LAN iPhone y iPad llegaron en 1.4.65. Reglas comparadas con 1.4.69.

## Guías relacionadas

- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Registrar operaciones con acciones y fondos con un asistente de IA](https://worthtrail.app/es/guides/ai-investment-tracker/)
- [Registrar por lotes las operaciones de un extracto del bróker](https://worthtrail.app/es/guides/bulk-investment-transactions/)
- [Operaciones de inversión y movimientos de efectivo](https://worthtrail.app/es/mcp/tools/transactions/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
