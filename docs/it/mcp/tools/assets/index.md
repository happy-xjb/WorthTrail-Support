[HTML](https://worthtrail.app/it/mcp/tools/assets/)

# Posizioni, conti ed etichette

Posizioni, conti ed etichette: permessi, parametri, risultati ed esempi di chiamata. Verificato per v1.4.69. Consulta le [regole condivise su permessi, risposte, errori e nuovi tentativi](https://worthtrail.app/it/mcp/tools/#protocol).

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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima della creazione di un conto in contanti con saldo iniziale e valuta. Restituisce asset_id alla conferma.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `balance` | number Obbligatorio | Saldo in quella valuta. |
| `currency` | string Obbligatorio | Codice valuta ISO, ad esempio CNY o USD. |
| `name` | string Obbligatorio | Nome utente. maxLength = 100 / minLength = 1 |
| `date` | string Facoltativo | Data e ora: ISO 8601 (ora locale senza fuso orario) o YYYY-MM-DD per le 12:00 di quel giorno. Predefinito: adesso. Non può essere nel futuro. |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima della creazione di un asset valutato manualmente. Restituisce asset_id alla conferma.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `currency` | string Obbligatorio | Codice valuta ISO. |
| `name` | string Obbligatorio | Nome della risorsa. maxLength = 100 / minLength = 1 |
| `price` | number Obbligatorio | Valore attuale per unità. exclusiveMinimum = 0 |
| `quantity` | number Obbligatorio | Unità detenute; 1 per un singolo articolo. exclusiveMinimum = 0 |
| `average_cost` | number Facoltativo | Costo facoltativo per unità. minimum = 0 |
| `date` | string Facoltativo | Data e ora: ISO 8601 (ora locale senza fuso orario) o YYYY-MM-DD per le 12:00 di quel giorno. Predefinito: adesso. Non può essere nel futuro. |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima dell’apertura di una posizione quotata da un risultato di ricerca, segnalando simboli già presenti. Restituisce asset_id alla conferma.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `quantity` | number Obbligatorio | Unità detenute. exclusiveMinimum = 0 |
| `result_id` | string Obbligatorio | Da search_assets, come yahooFinance-ETN. |
| `allow_duplicate` | boolean Facoltativo | Il valore predefinito è false, che rifiuta un elenco già detenuto. true aggiunge una posizione separata della stessa inserzione, come quella in un altro account. |
| `average_cost` | number Facoltativo | Costo medio unitario facoltativo nella valuta dell'asset. Senza di esso, non viene tracciato alcun costo o guadagno. Obbligatorio con cash_account_id, dove è il prezzo di acquisto. minimum = 0 |
| `cash_account_id` | string Facoltativo | Conto in contanti opzionale nella stessa valuta in cui è stato effettuato il pagamento. |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Verifica fino a 50 posizioni quotate di apertura. Alla conferma restituisce asset_ids; un’anteprima respinta restituisce status rejected con dettagli e senza codice.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `items` | array[object] Obbligatorio |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Obbligatorio | Unità detenute. exclusiveMinimum = 0 |
| `items[].result_id` | string Obbligatorio | Da search_assets, come yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Facoltativo | Il valore predefinito è false, che rifiuta un elenco già detenuto. true aggiunge una posizione separata della stessa inserzione, come quella in un altro account. |
| `items[].average_cost` | number Facoltativo | Costo medio unitario facoltativo nella valuta dell'asset. Senza di esso, non viene tracciato alcun costo o guadagno. Obbligatorio con cash_account_id, dove è il prezzo di acquisto. minimum = 0 |
| `items[].cash_account_id` | string Facoltativo | Conto in contanti opzionale nella stessa valuta in cui è stato effettuato il pagamento. |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima della chiusura completa di una posizione, con regolamento opzionale in contanti. La data di chiusura deve essere compatibile con le operazioni precedenti.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `asset_id` | string Obbligatorio | Una posizione aperta (non contanti o deposito a termine), da list_positions. |
| `cash_account_id` | string Facoltativo | Conto in contanti opzionale nella stessa valuta in cui vengono ricevuti i proventi. |
| `date` | string Facoltativo | Data e ora: ISO 8601 (ora locale senza fuso orario) o YYYY-MM-DD per le 12:00 di quel giorno. Predefinito: adesso. Non può essere nel futuro. |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima dell’eliminazione definitiva di una posizione, un conto in contanti o un deposito a termine con tutta la sua cronologia.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima dell’eliminazione di un prezzo manuale identificato da asset e ID record.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima dell’eliminazione di un gruppo e della rimozione delle sue etichette da posizioni e passività. Operazione irreversibile.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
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

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce la cronologia dei prezzi e gli ID record di un asset valutato manualmente.

Campi restituiti (se applicabili) · `asset` · `currency` · `current_price` · `prices`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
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

Lettura · attiva Accesso agenti e sblocca l’app

Elenca posizioni chiuse e depositi a termine regolati con data di chiusura e risultato realizzato disponibile.

Campi restituiti (se applicabili) · `positions` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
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

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce la cronologia paginata di asset e passività eliminati e dei record associati.

Campi restituiti (se applicabili) · `records` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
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

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce gruppi di etichette, nomi e ID per raggruppare per conto o altro criterio.

Campi restituiti (se applicabili) · `groups`

Nessun parametro di ingresso.

### Esempio di chiamata · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima di un prezzo unitario manuale in una data. La valutazione più recente può impostare il prezzo corrente.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima della creazione o modifica di un gruppo di etichette e dell’ordine delle sue etichette.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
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

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce gli strumenti di mercato corrispondenti e gli ID risultato. Fonte e valuta restringono la ricerca.

Campi restituiti (se applicabili) · `results`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `query` | string Obbligatorio | Un simbolo o un nome, ad esempio AAPL, D o 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Facoltativo | Filtro valuta facoltativo per i risultati di ricerca. |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima della modifica di nome, etichette, nota o data di aggiunta di una posizione.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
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

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima della modifica di una posizione chiusa con ricalcolo della plusvalenza realizzata e del movimento di cassa collegato.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `asset_id` | string Obbligatorio | Una posizione chiusa, da list_closed_positions. |
| `date` | string Facoltativo | Data e ora: ISO 8601 (ora locale senza fuso orario) o YYYY-MM-DD per le 12:00 di quel giorno. Predefinito: adesso. Non può essere nel futuro. |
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

- [Riferimento strumenti MCP WorthTrail](https://worthtrail.app/it/mcp/tools/)
- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Cronologia versioni](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
