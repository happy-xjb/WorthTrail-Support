[HTML](https://worthtrail.app/it/mcp/tools/income/)

# Dividendi e riconciliazione estratti conto

Dividendi e riconciliazione estratti conto: permessi, parametri, risultati ed esempi di chiamata. Verificato per v1.4.69. Consulta le [regole condivise su permessi, risposte, errori e nuovi tentativi](https://worthtrail.app/it/mcp/tools/#protocol).

## Strumenti in questa pagina

- [`get_dividend_forecast`](https://worthtrail.app/it/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/it/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/it/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/it/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/it/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/it/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/it/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/it/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/it/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/it/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/it/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/it/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce dividendi annunciati e stimati per i prossimi dodici mesi per mese, pagamento e posizione.

Campi restituiti (se applicabili) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Nessun parametro di ingresso.

### Esempio di chiamata · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce le impostazioni di contabilizzazione dei dividendi per posizione e predefinite per etichetta.

Campi restituiti (se applicabili) · `basis_tag_group` · `defaults` · `holdings`

Nessun parametro di ingresso.

### Esempio di chiamata · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce quantità e contanti alla data di chiusura dell’estratto e le differenze rispetto ai valori attesi.

Campi restituiti (se applicabili) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `date` | string Obbligatorio | Giorno di chiusura dell'estratto conto, compreso. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Facoltativo | Limitare i contanti su questo conto; senza tag, includere i titoli regolati tramite esso. |
| `expected_cash` | object Facoltativo | Dall'ID conto al saldo finale previsto. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Facoltativo | ID risorsa alle unità finali previste. Le posizioni omesse vengono lasciate senza confronto. additionalProperties = {"type": "number"} |
| `limit` | integer Facoltativo | Il valore predefinito è 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Facoltativo | Righe da saltare, per la pagina successiva. Il valore predefinito è 0. minimum = 0 |
| `start_date` | string Facoltativo | Primo giorno di supporto delle voci contabili, compreso. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Facoltativo | Etichetta da list_tags. |
| `time_zone` | string Facoltativo | IANA fuso orario, ad esempio America/New_York. Impostazione predefinita del fuso orario del reporting del portafoglio. |

### Esempio di chiamata · tools/call

````
{
  "name": "get_reconciliation",
  "arguments": {
    "date": "2026-06-30",
    "time_zone": "America/New_York",
    "expected_cash": {
      "00000000-0000-4000-8000-000000000002": 500
    }
  }
}
````

## `list_dividend_events`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce gli eventi dividendo dei provider e gli importi per quota.

Campi restituiti (se applicabili) · `holdings`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `asset_id` | string Facoltativo | Solo gli eventi di questa risorsa. |

### Esempio di chiamata · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce i record paginati dei dividendi per data ex, inclusi importi e stato di contabilizzazione.

Campi restituiti (se applicabili) · `records` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `asset_id` | string Facoltativo | Solo i dividendi di questo asset. |
| `end_date` | string Facoltativo | Ex-dividendo entro questo giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Facoltativo | Il valore predefinito è 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Facoltativo | Righe da saltare, per la pagina successiva. Il valore predefinito è 0. minimum = 0 |
| `start_date` | string Facoltativo | Ex dividendo a partire da questo giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Facoltativo |  pending · paid · ignored |

### Esempio di chiamata · tools/call

````
{
  "name": "list_dividends",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 20
  }
}
````

## `record_reconciliation`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra insieme l’anteprima delle rettifiche da estratto conto. Un batch_id stabile consente un nuovo tentativo identico; riutilizzarlo con parametri diversi fallisce.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `batch_id` | string Obbligatorio | Dichiarazione univoca e stabile o ID di correzione. |
| `cash_entries` | array[object] Facoltativo | — |
| `cash_entries[].amount` | number Obbligatorio | — |
| `cash_entries[].date` | string Obbligatorio | Data e ora: ISO 8601 (ora locale senza fuso orario) o YYYY-MM-DD per le 12:00 di quel giorno. Predefinito: adesso. Non può essere nel futuro. |
| `cash_entries[].cash_account_id` | string Facoltativo | Conto cassa per un nuovo adeguamento. |
| `cash_entries[].cash_entry_id` | string Facoltativo | Conguaglio di cassa manuale esistente da modificare. |
| `cash_entries[].note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Facoltativo | ID univoco e stabile per una nuova regolazione. |
| `date` | string Facoltativo | Giorno limite dell'estratto conto per l'anteprima di cassa. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Facoltativo |  Argomenti del dividendo in contanti da update_dividend_record, senza conferma o accept_provider_revision. |
| `dividends` | array[object] Facoltativo | — |
| `dividends[].asset_id` | string Obbligatorio | Tenuta aperta o chiusa. |
| `dividends[].ex_dividend_date` | string Obbligatorio | Data ex dividendo come indicata nel rendiconto. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Obbligatorio |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Obbligatorio | Data di pagamento come indicato sull'estratto conto. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Obbligatorio | ID dividendo univoco e stabile. |
| `dividends[].withholding_amount` | number Obbligatorio |  minimum = 0 |
| `dividends[].cash_account_id` | string Facoltativo | Conto di incasso. Omettere solo per reddito. |
| `dividends[].currency` | string Facoltativo | Valuta del dividendo. Predefinita: valuta della posizione. |
| `dividends[].eligible_quantity` | number Facoltativo |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Facoltativo | Rettifiche manuali esistenti per lordo, ritenuta e commissioni, in questo ordine. Omettere le voci pari a zero. |
| `dividends[].fees` | number Facoltativo |  minimum = 0 |
| `dividends[].kind` | string Facoltativo |  regular · special |
| `dividends[].record_id` | string Facoltativo | Record del fornitore esistente da sostituire se necessario. |
| `expected_cash` | object Facoltativo | Dall'ID del conto in contanti al saldo finale previsto. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Facoltativo | Ignora i record dei fornitori non modificati il cui giorno ex è successivo alla chiusura. Si applica a tutte le partecipazioni a meno che non venga fornito tag_id. |
| `tag_id` | string Facoltativo | Limita le risorse e gli account interessati a questo tag da list_tags. |
| `time_zone` | string Facoltativo | Dichiarazione IANA fuso orario, ad esempio America/New_York. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_reconciliation",
  "arguments": {
    "batch_id": "example-june-cash",
    "cash_entries": [
      {
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 5,
        "date": "2026-06-02",
        "reference": "example-cash-01"
      }
    ]
  }
}
````

## `record_statement_dividend`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima di un dividendo esatto da estratto conto con lordo, ritenuta e commissioni, sostituendo facoltativamente il record del provider.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `asset_id` | string Obbligatorio | Tenuta aperta o chiusa. |
| `ex_dividend_date` | string Obbligatorio | Data ex dividendo come indicata nel rendiconto. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Obbligatorio |  exclusiveMinimum = 0 |
| `payment_date` | string Obbligatorio | Data di pagamento come indicato sull'estratto conto. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Obbligatorio | ID dividendo univoco e stabile. |
| `withholding_amount` | number Obbligatorio |  minimum = 0 |
| `cash_account_id` | string Facoltativo | Conto di incasso. Omettere solo per reddito. |
| `currency` | string Facoltativo | Valuta del dividendo. Predefinita: valuta della posizione. |
| `eligible_quantity` | number Facoltativo |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Facoltativo | Rettifiche manuali esistenti per lordo, ritenuta e commissioni, in questo ordine. Omettere le voci pari a zero. |
| `fees` | number Facoltativo |  minimum = 0 |
| `kind` | string Facoltativo |  regular · special |
| `record_id` | string Facoltativo | Record del fornitore esistente da sostituire se necessario. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_statement_dividend",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "reference": "example-dividend-01",
    "ex_dividend_date": "2026-05-15",
    "payment_date": "2026-06-02",
    "gross_amount": 20,
    "withholding_amount": 3,
    "cash_account_id": "00000000-0000-4000-8000-000000000002"
  }
}
````

## `set_dividend_basis_tag_group`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima della scelta del gruppo di etichette che determina le impostazioni predefinite dei dividendi.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `tag_group_id` | string | null Obbligatorio | Da list_tags; null per nessuno. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima dell’operazione per ignorare o ripristinare un record di dividendo.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `ignored` | boolean Obbligatorio | — |
| `record_id` | string Obbligatorio | Da list_dividends. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "set_dividend_ignored",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "ignored": true
  }
}
````

## `update_dividend_default`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima della modifica delle impostazioni predefinite dei dividendi per un’etichetta o le posizioni senza etichetta.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `default_id` | string Obbligatorio | Utilizza un ID tag del gruppo che determina le impostazioni dei dividendi o il valore letterale untagged. Vedi get_dividend_settings. |
| `cash_accounts` | object Facoltativo | Codice valuta → ID conto in contanti in quella valuta o null per cancellarlo. Le valute lasciate fuori mantengono le loro. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Facoltativo |  cash · reinvested |
| `update_existing_records` | boolean Facoltativo | Ricalcolare anche i record esistenti alla velocità precedente. Il valore predefinito è false. |
| `withholding_rate` | number | null Facoltativo | Aliquota della ritenuta d'acconto in formato decimale. Utilizzare null per nessuna ritenuta d'acconto. maximum = 1 / minimum = 0 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "update_dividend_default",
  "arguments": {
    "default_id": "untagged",
    "withholding_rate": 0.15
  }
}
````

## `update_dividend_record`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima della modifica di date, contabilizzazione o importi di un dividendo. I record da estratto accettano anche lordo, ritenuta e commissioni esatti.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `record_id` | string Obbligatorio | Da list_dividends. |
| `accept_provider_revision` | boolean Facoltativo | Prendi invece i valori più recenti dell'origine dati; non passare altro. |
| `amount_per_unit` | number Facoltativo | Dividendo unitario al lordo delle imposte, nella valuta del record. minimum = 0 |
| `cash_account_id` | string | null Facoltativo | Con contanti: il conto cassa su cui viene versato, nella valuta del record; null lo registra solo come reddito. Una ricevuta diversa dall'impostazione della posizione di investimento si applica solo a questo record. |
| `eligible_quantity` | number Facoltativo | Quote qualificate il giorno ex dividendo. minimum = 0 |
| `fees` | number Facoltativo | Commissioni esatte su un dividendo dichiarato. minimum = 0 |
| `gross_amount` | number Facoltativo | Dividendo lordo totale prima delle detrazioni, esattamente come mostrato nel rendiconto dell'intermediazione. exclusiveMinimum = 0 |
| `payment_date` | string Facoltativo | Il giorno del pagamento. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Facoltativo |  cash · reinvested |
| `reinvested_quantity` | number | null Facoltativo | Per reinvested, specificare quante quote sono state acquistate con il dividendo. Utilizzare null per calcolare la quantità dal prezzo di chiusura alla data di pagamento. exclusiveMinimum = 0 |
| `withholding_amount` | number Facoltativo | Importo esatto della ritenuta d'imposta sul dividendo, come indicato nella dichiarazione di intermediazione. minimum = 0 |
| `withholding_rate` | number Facoltativo | Aliquota della ritenuta d'acconto in formato decimale, ad es. 0.1 per 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "update_dividend_record",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "payment_date": "2026-06-03"
  }
}
````

## `update_dividend_setting`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima della modifica del trattamento dividendi o della ritenuta di una posizione.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `asset_id` | string Obbligatorio | Una partecipazione con dividendi, da get_dividend_settings. |
| `cash_account_id` | string | null Facoltativo | Con contanti: il conto nella moneta della posizione patrimoniale; null registra i dividendi solo come reddito. |
| `receipt_method` | string Facoltativo |  cash · reinvested |
| `update_existing_records` | boolean Facoltativo | Ricalcolare anche i record esistenti alla velocità precedente. Il valore predefinito è false (solo dividendi futuri). |
| `withholding_rate` | number | null Facoltativo | Aliquota della ritenuta d'acconto in formato decimale. Utilizzare null per nessuna ritenuta d'acconto. maximum = 1 / minimum = 0 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Guide correlate

- [Riferimento strumenti MCP WorthTrail](https://worthtrail.app/it/mcp/tools/)
- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Cronologia versioni](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
