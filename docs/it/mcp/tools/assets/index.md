[HTML](https://worthtrail.app/it/mcp/tools/assets/)

# Posizioni, conti e tag

Posizioni, conti e tag. Autorizzazioni, parametri, risultati ed esempi di chiamata. Verificato per v1.4.69. Consulta le [regole su autorizzazioni, risposte, errori e nuovi tentativi](https://worthtrail.app/it/mcp/tools/#protocol).

## Strumenti in questa pagina

- [`add_cash_account`](https://worthtrail.app/it/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/it/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/it/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/it/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/it/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/it/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/it/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/it/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/it/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/it/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/it/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/it/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/it/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/it/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/it/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/it/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/it/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: un conto cassa con saldo iniziale e valuta. Un commit restituisce asset_id.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- |
| `balance` | number Obbligatorio | Saldo in quella valuta. |
| `currency` | string Obbligatorio | Codice valuta ISO, ad esempio CNY o USD. |
| `name` | string Obbligatorio | Nome utente. maxLength = 100 / minLength = 1 |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `notes` | string Facoltativo | Note facoltative mostrate in WorthTrail. maxLength = 500 |
| `tags` | object Facoltativo | Tag opzionali come {"tag group": "tag"}, per nome o ID da list_tags; null cancella un gruppo e i gruppi esclusi mantengono il proprio tag. Un gruppo o un tag che non esiste ancora viene creato prima con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "add_cash_account",
  "arguments": {
    "name": "Broker A cash",
    "currency": "USD",
    "balance": 2500
  }
}
````

## `add_manual_asset`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: creazione di un asset valutato manualmente. La risposta contiene asset_id al commit.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Obbligatorio | Codice valuta ISO. |
| `name` | string Obbligatorio | Nome della risorsa. maxLength = 100 / minLength = 1 |
| `price` | number Obbligatorio | Valore attuale per unità. exclusiveMinimum = 0 |
| `quantity` | number Obbligatorio | Unità detenute; 1 per un singolo articolo. exclusiveMinimum = 0 |
| `average_cost` | number Facoltativo | Costo facoltativo per unità. minimum = 0 |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `notes` | string Facoltativo | Note facoltative mostrate in WorthTrail. maxLength = 500 |
| `symbol` | string Facoltativo | Codice breve opzionale; per impostazione predefinita è il nome. maxLength = 20 |
| `tags` | object Facoltativo | Tag opzionali come {"tag group": "tag"}, per nome o ID da list_tags; null cancella un gruppo e i gruppi esclusi mantengono il proprio tag. Un gruppo o un tag che non esiste ancora viene creato prima con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "add_manual_asset",
  "arguments": {
    "name": "Property",
    "currency": "USD",
    "quantity": 1,
    "price": 200000
  }
}
````

## `add_market_asset`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: apertura di una posizione quotata da un risultato di ricerca, comprese le corrispondenze di simboli esistenti. La risposta contiene asset_id al commit.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number Obbligatorio | Unità detenute. exclusiveMinimum = 0 |
| `result_id` | string Obbligatorio | Da search_assets, come yahooFinance-ETN. |
| `allow_duplicate` | boolean Facoltativo | Il valore predefinito è false, che rifiuta un elenco già detenuto. true aggiunge una posizione separata della stessa inserzione, come quella in un altro account. |
| `average_cost` | number Facoltativo | Costo medio unitario facoltativo nella valuta dell'asset. Senza di esso, non viene tracciato alcun costo o guadagno. Obbligatorio con cash_account_id, dove è il prezzo di acquisto. minimum = 0 |
| `cash_account_id` | string Facoltativo | Conto contanti opzionale nella stessa valuta in cui è stato effettuato il pagamento. |
| `date` | string Facoltativo | Quando hai iniziato a detenere la risorsa: ISO 8601 o YYYY-MM-DD per mezzogiorno ora locale. Impostazioni predefinite ad ora. |
| `fee` | number Facoltativo | Commissione facoltativa per la transazione di apertura nella valuta dell'asset. Aggiunge alla base del costo iniziale e al flusso di cassa. Richiede average_cost. minimum = 0 |
| `name` | string Facoltativo | Nome facoltativo da mostrare al posto del nome del mercato. maxLength = 100 |
| `notes` | string Facoltativo | Note facoltative mostrate in WorthTrail. maxLength = 500 |
| `tags` | object Facoltativo | Tag opzionali come {"tag group": "tag"}, per nome o ID da list_tags; null cancella un gruppo e i gruppi esclusi mantengono il proprio tag. Un gruppo o un tag che non esiste ancora viene creato prima con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "add_market_asset",
  "arguments": {
    "result_id": "yahooFinance-ETN",
    "quantity": 5,
    "average_cost": 80
  }
}
````

## `add_market_assets`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Controlli prima della registrazione fino a 50 posizioni di apertura quotate. Un commit riuscito restituisce asset_ids. Un'anteprima rifiutata restituisce lo stato rifiutato con i dettagli dell'articolo e nessun codice.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] Obbligatorio |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Obbligatorio | Unità detenute. exclusiveMinimum = 0 |
| `items[].result_id` | string Obbligatorio | Da search_assets, come yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Facoltativo | Il valore predefinito è false, che rifiuta un elenco già detenuto. true aggiunge una posizione separata della stessa inserzione, come quella in un altro account. |
| `items[].average_cost` | number Facoltativo | Costo medio unitario facoltativo nella valuta dell'asset. Senza di esso, non viene tracciato alcun costo o guadagno. Obbligatorio con cash_account_id, dove è il prezzo di acquisto. minimum = 0 |
| `items[].cash_account_id` | string Facoltativo | Conto contanti opzionale nella stessa valuta in cui è stato effettuato il pagamento. |
| `items[].date` | string Facoltativo | Quando hai iniziato a detenere la risorsa: ISO 8601 o YYYY-MM-DD per mezzogiorno ora locale. Impostazioni predefinite ad ora. |
| `items[].fee` | number Facoltativo | Commissione facoltativa per la transazione di apertura nella valuta dell'asset. Aggiunge alla base del costo iniziale e al flusso di cassa. Richiede average_cost. minimum = 0 |
| `items[].name` | string Facoltativo | Nome facoltativo da mostrare al posto del nome del mercato. maxLength = 100 |
| `items[].notes` | string Facoltativo | Note facoltative mostrate in WorthTrail. maxLength = 500 |
| `items[].tags` | object Facoltativo | Tag opzionali come {"tag group": "tag"}, per nome o ID da list_tags; null cancella un gruppo e i gruppi esclusi mantengono il proprio tag. Un gruppo o un tag che non esiste ancora viene creato prima con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "add_market_assets",
  "arguments": {
    "items": [
      {
        "result_id": "yahooFinance-ETN",
        "quantity": 5,
        "average_cost": 80
      }
    ]
  }
}
````

## `close_position`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: chiusura dell'intera posizione, facoltativamente regolamento in contanti. La sua data di chiusura deve tenere conto delle operazioni precedenti.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | Una posizione aperta (non contanti o deposito a termine), da list_positions. |
| `cash_account_id` | string Facoltativo | Conto contanti opzionale nella stessa valuta in cui vengono ricevuti i proventi. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `fee` | number Facoltativo | Commissione di transazione opzionale per la chiusura della posizione, nella valuta di quella posizione. minimum = 0 |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `price` | number Facoltativo | Prezzo per unità; viene impostato automaticamente sul prezzo corrente. minimum = 0 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "close_position",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 130
  }
}
````

## `delete_asset`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: cancellazione permanente di una posizione di investimento, conto cassa o deposito e la sua cronologia.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | Da list_positions. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: eliminazione di un prezzo manuale identificato dalla sua risorsa e dall'ID record.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | Il bene valutato manualmente. |
| `record_id` | string Obbligatorio | Da list_asset_prices. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "delete_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "record_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `delete_tag_group`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: eliminazione di un gruppo e rimozione dei relativi tag da partecipazioni e passività. Questa operazione non può essere annullata.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string Obbligatorio | Da list_tags. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene la cronologia dei prezzi e gli ID record per un bene valutato manualmente.

Campi dei risultati (se applicabile) · `asset` · `currency` · `current_price` · `prices`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | Un bene valutato manualmente, da list_positions. |

### Esempio di chiamata · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene posizioni chiuse e depositi regolati con date di chiusura e risultati realizzati disponibili.

Campi dei risultati (se applicabile) · `positions` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- |
| `end_date` | string Facoltativo | Chiuso entro questo giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Facoltativo | Il valore predefinito è 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Facoltativo | Righe da saltare, per la pagina successiva. Il valore predefinito è 0. minimum = 0 |
| `start_date` | string Facoltativo | Chiuso a partire da questo giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esempio di chiamata · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene una cronologia per pagine delle attività e passività eliminate e dei record associati.

Campi dei risultati (se applicabile) · `records` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- |
| `limit` | integer Facoltativo | Il valore predefinito è 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Facoltativo | Righe da saltare, per la pagina successiva. Il valore predefinito è 0. minimum = 0 |

### Esempio di chiamata · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene gruppi di tag, nomi di tag e ID per account o altri raggruppamenti.

Campi dei risultati (se applicabile) · `groups`

Questo strumento non accetta parametri di input.

### Esempio di chiamata · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: un prezzo unitario manuale in una data. L'ultima valutazione può impostare il prezzo corrente.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | Un bene valutato manualmente, da list_positions. |
| `price` | number Obbligatorio | Valore per unità nella valuta dell'asset. exclusiveMinimum = 0 |
| `date` | string Facoltativo | Il giorno, YYYY-MM-DD. Impostazioni predefinite ad oggi; non può essere in futuro o prima che la risorsa fosse aggiunta. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 205000
  }
}
````

## `save_tag_group`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: creazione o modifica di un gruppo di tag e dei relativi tag ordinati.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string Obbligatorio | Nome del gruppo, ad esempio Conto o Rischio. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Obbligatorio | I tag del gruppo, in ordine. maxItems = 50 / minItems = 1 |
| `group_id` | string Facoltativo | Gruppo opzionale da modificare, da list_tags. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "save_tag_group",
  "arguments": {
    "name": "Broker",
    "tags": [
      "Broker A",
      "Broker B"
    ]
  }
}
````

## `search_assets`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene strumenti di mercato abbinati e ID dei risultati. La fonte e la valuta restringono la ricerca.

Campi dei risultati (se applicabile) · `results`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- |
| `query` | string Obbligatorio | Un simbolo o un nome, ad esempio AAPL, D o 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Facoltativo | Filtro valuta opzionale nei risultati di ricerca. |
| `source` | string Facoltativo | Filtro opzionale dell'origine dati per cercare solo tale origine. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Esempio di chiamata · tools/call

````
{
  "name": "search_assets",
  "arguments": {
    "query": "AAPL",
    "currency": "USD"
  }
}
````

## `update_asset`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: modifica del nome, dei tag, della nota o della data di aggiunta di una posizione di investimento.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | Da list_positions. |
| `added_date` | string Facoltativo | Quando hai iniziato a detenere il bene (inizio del saldo di un conto in contanti), ISO 8601 o YYYY-MM-DD (mezzogiorno ora locale). Può muoversi prima o dopo solo fino alla prima operazione o entrata in contanti. Lo spostamento non sposta l'operazione che ha aperto la posizione; cambialo con update_transaction. |
| `name` | string Facoltativo | Nuovo nome. Per un asset di mercato una stringa vuota rimanda al nome del mercato. maxLength = 100 |
| `notes` | string Facoltativo | Note facoltative mostrate in WorthTrail. maxLength = 500 |
| `tags` | object Facoltativo | Tag opzionali come {"tag group": "tag"}, per nome o ID da list_tags; null cancella un gruppo e i gruppi esclusi mantengono il proprio tag. Un gruppo o un tag che non esiste ancora viene creato prima con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "update_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "name": "Broker A holding"
  }
}
````

## `update_closing_record`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: modifica di una posizione chiusa e ricalcolo del guadagno realizzato e della liquidità collegata.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | Una posizione chiusa, da list_closed_positions. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `fee` | number | null Facoltativo | Commissione di transazione di chiusura aggiornata nella valuta della posizione; passa null per cancellare. Si applica solo quando esiste un'operazione di chiusura. minimum = 0 |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `price` | number Facoltativo | Prezzo di chiusura aggiornato per unità nella valuta della posizione. minimum = 0 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Guide correlate

- [Guida agli strumenti MCP](https://worthtrail.app/it/mcp/tools/)
- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Cronologia delle versioni per il portafoglio e MCP](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
