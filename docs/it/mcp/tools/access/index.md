[HTML](https://worthtrail.app/it/mcp/tools/access/)

# Modifiche dell’agente e backup

Modifiche dell’agente e backup. Autorizzazioni, parametri, risultati ed esempi di chiamata. Verificato per v1.4.69. Consulta le [regole su autorizzazioni, risposte, errori e nuovi tentativi](https://worthtrail.app/it/mcp/tools/#protocol).

## Strumenti in questa pagina

- [`get_backup_status`](https://worthtrail.app/it/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/it/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/it/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/it/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene iCloud disponibilità, timestamp del backup e stato di modifica locale per l'azione di backup esplicita.

Campi dei risultati (se applicabile) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Questo strumento non accetta parametri di input.

### Esempio di chiamata · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene le modifiche recenti dell'agente locale e la relativa idoneità all'annullamento.

Campi dei risultati (se applicabile) · `changes`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- |
| `limit` | integer Facoltativo | Il valore predefinito è 20. maximum = 200 / minimum = 1 |

### Esempio di chiamata · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: annullamento di una modifica idonea. L'annullamento stesso non crea una nuova voce di registro reversibile.

Campi dei risultati (se applicabile) · `status` · `preview`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- |
| `change_id` | string Obbligatorio | Da list_agent_changes. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: invio di un backup al database privato iCloud. Un backup nel cloud più recente può impedire il caricamento.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Guide correlate

- [Guida agli strumenti MCP](https://worthtrail.app/it/mcp/tools/)
- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Cronologia delle versioni per il portafoglio e MCP](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
