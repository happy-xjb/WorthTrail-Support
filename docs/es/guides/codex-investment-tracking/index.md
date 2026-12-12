[HTML](https://worthtrail.app/es/guides/codex-investment-tracking/)

# Registra operaciones de acciones y fondos con Codex

Un cliente local de Codex puede leer WorthTrail mediante Streamable HTTP y preparar asientos de transacciones. Usa un ordenador con acceso al punto de conexión loopback del Mac o a la sesión activa en red privada de tu iPhone o iPad.

## Configura Codex en tu ordenador

- Abre Acceso de agentes en WorthTrail. Copia el punto de conexión y guarda el token en la variable de entorno `WORTHTRAIL_MCP_TOKEN` accesible para tu proceso de Codex.
- Añade el siguiente bloque a tu configuración de usuario de Codex (`~/.codex/config.toml`). Para un iPhone o iPad, usa la dirección que muestra el dispositivo en lugar de localhost. Guarda siempre las credenciales en tu ordenador.
- Abre una sesión local de Codex y comprueba `codex mcp list`. Pídele que liste tus posiciones y sus divisas antes de registrar nada.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Previsualiza el reembolso de un fondo

Pide: «Asocia este extracto a mi fondo en Bróker B. Previsualiza un reembolso de 50 participaciones a 1,20, comisión de 0,50, en la divisa del fondo». Codex pasa el ID correspondiente a `record_sell`. Revisa la fecha de ejecución y las participaciones restantes. Con el registro activado, aprueba la vista previa y pide a Codex que verifique el asiento guardado.

Para un archivo de extracto local, da acceso al cliente únicamente a ese archivo y pide un borrador de las filas dudosas antes de enviar cualquier llamada de escritura. [Configuración MCP de Codex](https://developers.openai.com/codex/mcp/).

## Preguntas frecuentes

### ¿Conectar Codex le da permiso para operar en bolsa?

Puede consultar tu diario de WorthTrail y, con el registro activado, actualizarlo. El servicio no almacena ninguna credencial de bróker.

### ¿Por qué ha caducado una llamada de confirmación?

Revisa la sesión actual y el token activo. Solicita una nueva vista previa, comprueba de nuevo las filas y envía el nuevo código con los mismos parámetros sin cambios.

Los lotes nativos de transacciones llegaron a Mac en 1.4.64 y las sesiones en red local en iPhone y iPad en 1.4.65. Reglas verificadas con 1.4.69.

## Guías relacionadas

- [Consultar el patrimonio y registrar operaciones de inversión](https://worthtrail.app/es/mcp/)
- [Registra operaciones de acciones y fondos con un asistente de IA](https://worthtrail.app/es/guides/ai-investment-tracker/)
- [Registra un extracto de operaciones históricas en un solo lote revisado](https://worthtrail.app/es/guides/bulk-investment-transactions/)
- [Operaciones de inversión y efectivo](https://worthtrail.app/es/mcp/tools/transactions/)

[Descargar en el App Store](https://apps.apple.com/app/id6777620163)

Actualizado el 2026-12-11
