[HTML](https://worthtrail.app/it/mcp/tools/options/)

# Contratti di opzione e regolamento

Contratti di opzione e regolamento. Autorizzazioni, parametri, risultati ed esempi di chiamata. Verificato per v1.4.69. Consulta le [regole su autorizzazioni, risposte, errori e nuovi tentativi](https://worthtrail.app/it/mcp/tools/#protocol).

## Strumenti in questa pagina

- [`add_option_position`](https://worthtrail.app/it/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/it/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/it/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/it/mcp/tools/options/#search_option_chain)

## `add_option_position`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: una posizione lunga o corta da un risultato di ricerca o termini contrattuali forniti. La risposta contiene asset_id.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- |
| `premium` | number Obbligatorio | Premio di esecuzione per azione nella valuta del contratto. minimum = 0 |
| `quantity` | integer Obbligatorio | Numero intero di contratti diverso da zero. Positivo = lungo (acquista per aprire), negativo = corto (vendi per aprire). |
| `cash_account_id` | string Facoltativo | Conto contanti opzionale nella stessa valuta. Long pay (qtà × premio × moltiplicatore + commissione); riceve short (|qty| × premio × moltiplicatore − commissione). |
| `currency` | string Facoltativo | Codice ISO della valuta del contratto durante l'inserimento manuale. Il valore predefinito è USD. |
| `current_price` | number Facoltativo | Premio di opzione corrente facoltativo per azione per i contratti inseriti manualmente o retrospettivamente. Per impostazione predefinita lo strumento utilizza il valore di premium. minimum = 0 |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `expiration` | string Facoltativo | Data di scadenza YYYY-MM-DD (richiesto quando result_id viene omesso). Per il backfill storico sono consentite date passate. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Facoltativo | Commissione/spesa di apertura opzionale nella valuta del contratto. minimum = 0 |
| `multiplier` | number Facoltativo | Moltiplicatore del contratto (azioni per contratto) quando si inserisce manualmente. Il valore predefinito è 100. exclusiveMinimum = 0 |
| `name` | string Facoltativo | Sostituzione del nome visualizzato facoltativa. maxLength = 100 |
| `notes` | string Facoltativo | Note facoltative mostrate in WorthTrail. maxLength = 500 |
| `result_id` | string Facoltativo | Da search_option_chain per contratti monitorati dal mercato in tempo reale. Omettere quando si inseriscono manualmente i campi del contratto. |
| `side` | string Facoltativo | Utilizza call per un'opzione call o put per un'opzione put. Obbligatorio se ometti result_id. call · put |
| `strike` | number Facoltativo | Prezzo di esercizio per azione (richiesto quando result_id viene omesso). exclusiveMinimum = 0 |
| `tags` | object Facoltativo | Tag opzionali come {"tag group": "tag"}, per nome o ID da list_tags; null cancella un gruppo e i gruppi esclusi mantengono il proprio tag. Un gruppo o un tag che non esiste ancora viene creato prima con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Facoltativo | Simbolo sottostante (richiesto quando result_id viene omesso), ad es. AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "add_option_position",
  "arguments": {
    "underlying": "AAPL",
    "expiration": "2027-01-15",
    "side": "put",
    "strike": 100,
    "currency": "USD",
    "quantity": -1,
    "premium": 2
  }
}
````

## `record_option_assignment`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente variazione: assegnazione o esercizio, consegna del sottostante e regolamento in contanti opzionale. Abbina la direzione del sottostante e del contratto.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | La posizione dell'opzione aperta, da list_positions. |
| `adjust_stock_cost_by_premium` | boolean Facoltativo | Quando si acquistano azioni, inserire il premio netto dell'opzione nella base del costo del titolo (convenzione IBKR) e impostare il P&L realizzato dall'opzione su 0. Il valore predefinito è true. |
| `cash_account_id` | string Facoltativo | Conto contante opzionale nella stessa valuta che paga le azioni acquisite o riceve i proventi della vendita. |
| `create_manual_underlying` | boolean Facoltativo | Impostare su true per creare una partecipazione azionaria valutata manualmente (nessuna fonte di dati di mercato) quando si acquistano azioni senza underlying_asset_id o underlying_result_id. Il valore predefinito è false. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `kind` | string Facoltativo | Il valore predefinito è assignment per le posizioni su opzioni corte e exercise per le posizioni su opzioni lunghe. assignment · exercise |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `stock_fee` | number Facoltativo | Commissione facoltativa sulla tratta di consegna delle scorte. minimum = 0 |
| `underlying_asset_id` | string Facoltativo | Detenzione aperta esistente del titolo sottostante a cui aggiungere o vendere azioni. Richiesto in caso di vendita di azioni; quando acquisti azioni, passa uno tra underlying_asset_id, underlying_result_id o create_manual_underlying: true. |
| `underlying_result_id` | string Facoltativo | Da search_assets, utilizzato quando si acquistano azioni crea una nuova posizione azionaria monitorata dal mercato (cambio esatto e fonte dati). |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_option_assignment",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "kind": "assignment",
    "underlying_asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_option_expiration`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: chiusura senza valore di un'opzione scaduta, eventualmente a pagamento.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | La posizione dell'opzione aperta, da list_positions. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `fee` | number Facoltativo | Commissione di scadenza/regolamento opzionale nella valuta del contratto. minimum = 0 |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_option_expiration",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "fee": 1
  }
}
````

## `search_option_chain`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene le scadenze delle opzioni e i contratti corrispondenti per un sottostante, con gli ID dei risultati della ricerca.

Campi dei risultati (se applicabile) · `underlying` · `expirations` · `contracts`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `underlying` | string Obbligatorio | Simbolo del titolo sottostante, come AMD, KO, META o AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Facoltativo | Data di scadenza facoltativa (YYYY-MM-DD). Ometti di elencare le scadenze disponibili e la catena più vicina. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Facoltativo | Filtro prezzo strike massimo opzionale. minimum = 0 |
| `min_strike` | number Facoltativo | Filtro prezzo minimo opzionale opzionale. minimum = 0 |
| `side` | string Facoltativo | Per filtrare i contratti di opzione, utilizzare call o put. call · put |
| `source` | string Facoltativo | Origine dati opzione. Il valore predefinito è yahooFinance. yahooFinance · webull |

### Esempio di chiamata · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## Guide correlate

- [Guida agli strumenti MCP](https://worthtrail.app/it/mcp/tools/)
- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Cronologia delle versioni per il portafoglio e MCP](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
