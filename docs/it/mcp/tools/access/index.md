[HTML](https://worthtrail.app/it/mcp/tools/access/)

# Modifiche agenti e backup

Modifiche agenti e backup: permessi, parametri, risultati ed esempi di chiamata. Verificato per v1.4.69. Consulta le [regole condivise su permessi, risposte, errori e nuovi tentativi](https://worthtrail.app/it/mcp/tools/#protocol).

## Strumenti in questa pagina

- [`get_backup_status`](https://worthtrail.app/it/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/it/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/it/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/it/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce disponibilità di iCloud, timestamp dei backup e stato delle modifiche locali per il backup manuale.

Campi restituiti (se applicabili) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Nessun parametro di ingresso.

### Esempio di chiamata · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lettura · attiva Accesso agenti e sblocca l’app

Elenca le modifiche locali recenti degli agenti e se possono essere annullate.

Campi restituiti (se applicabili) · `changes`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima dell’annullamento di una modifica idonea. L’annullamento non crea una nuova voce reversibile nel registro.

Campi restituiti (se applicabili) · `status` · `preview`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima dell’invio di un backup al database privato iCloud. Un backup cloud più recente può impedire il caricamento.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Guide correlate

- [Riferimento strumenti MCP WorthTrail](https://worthtrail.app/it/mcp/tools/)
- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Cronologia versioni](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
