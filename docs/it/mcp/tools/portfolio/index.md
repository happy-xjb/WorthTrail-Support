[HTML](https://worthtrail.app/it/mcp/tools/portfolio/)

# Portafoglio, rendimento e snapshot

Portafoglio, rendimento e snapshot: permessi, parametri, risultati ed esempi di chiamata. Verificato per v1.4.69. Consulta le [regole condivise su permessi, risposte, errori e nuovi tentativi](https://worthtrail.app/it/mcp/tools/#protocol).

## Strumenti in questa pagina

- [`create_snapshot`](https://worthtrail.app/it/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/it/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/it/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/it/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/it/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/it/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/it/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/it/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/it/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/it/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/it/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/it/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/it/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/it/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/it/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/it/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/it/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/it/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/it/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima del salvataggio di uno snapshot manuale per oggi, sostituendo un eventuale snapshot manuale precedente della stessa giornata.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima dell’eliminazione di snapshot tramite ID. Operazione irreversibile; lo storico automatico può rigenerarsi.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `snapshot_ids` | array[string] Obbligatorio | ID da list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "delete_snapshots",
  "arguments": {
    "snapshot_ids": [
      "00000000-0000-4000-8000-000000000004"
    ]
  }
}
````

## `get_allocation`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce attività, passività, valore netto e pesi per ciascuna etichetta di un gruppo, inclusi gli elementi senza etichetta.

Campi restituiti (se applicabili) · `tag_group` · `total_assets` · `groups`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `tag_group_id` | string Obbligatorio | Da list_tags. |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |

### Esempio di chiamata · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce quantità, prezzi, costo, valore e dividendi pendenti per data di un asset aperto, chiuso o eliminato.

Campi restituiti (se applicabili) · `asset_id` · `days` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `asset_id` | string Obbligatorio | Da list_positions, list_closed_positions o un'istantanea. |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |
| `end_date` | string Facoltativo | Ultimo giorno compreso. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Facoltativo | Il valore predefinito è 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Facoltativo | Righe da saltare, per la pagina successiva. Il valore predefinito è 0. minimum = 0 |
| `start_date` | string Facoltativo | Primo giorno compreso. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esempio di chiamata · tools/call

````
{
  "name": "get_asset_history",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 30
  }
}
````

## `get_cost_basis`

Lettura · attiva Accesso agenti e sblocca l’app

Elenca le posizioni con costo registrato, costo di carico, valore di mercato, risultati realizzati e latenti, più i risultati delle posizioni chiuse.

Campi restituiti (se applicabili) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |

### Esempio di chiamata · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce i periodi di calendario con guadagni, rendimento e valore finale, includendo facoltativamente il contributo di ogni asset e passività.

Campi restituiti (se applicabili) · `period` · `scope` · `periods` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `asset_id` | string Facoltativo | Utilizzato quando scope = asset. |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |
| `end_date` | string Facoltativo | Solo i periodi che iniziano a partire da questo giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Facoltativo | Elenca anche il contributo di ciascuna attività e passività. Fino a 400 periodi per chiamata. |
| `limit` | integer Facoltativo | Il valore predefinito è 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Facoltativo | Righe da saltare, per la pagina successiva. Il valore predefinito è 0. minimum = 0 |
| `period` | string Facoltativo | Valore predefinito: day. day · week · month · year |
| `scope` | string Facoltativo | Il valore predefinito è net_worth. Per asset, fornisci asset_id per una posizione aperta o chiusa. Per tag, fornisci tag_group_id. Per selezionare un singolo tag in quel gruppo, fornisci anche tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Facoltativo | Solo i periodi che iniziano a partire da questo giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Facoltativo | Utilizzato quando scope = tag. Recupera l'ID con list_tags. |
| `tag_id` | string Facoltativo | Quando scope = tag, specifica l'ID di un tag nel gruppo o ometti questo campo per selezionare l'intero gruppo. |

### Esempio di chiamata · tools/call

````
{
  "name": "get_daily_earnings",
  "arguments": {
    "period": "month",
    "include_contributions": true,
    "limit": 12
  }
}
````

## `get_data_status`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce stato delle quotazioni, fonti attive, lacune storiche e avanzamento del ricalcolo.

Campi restituiti (se applicabili) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Nessun parametro di ingresso.

### Esempio di chiamata · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce il drawdown attuale e massimo e ciascun episodio di ribasso con date di picco, minimo e recupero.

Campi restituiti (se applicabili) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `range` | string Obbligatorio | 1W, 1M, 3M, 6M e 1Y finiscono adesso; MTD e YTD iniziano dal mese o dall'anno; ALL copre l'intera storia; CUSTOM necessita di start_date e end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Facoltativo | Utilizzato quando scope = asset. |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |
| `end_date` | string Facoltativo | Ultimo giorno di un intervallo di CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Facoltativo | Restituisce anche il drawdown di ogni giorno. Predefinito: false. |
| `scope` | string Facoltativo | Il valore predefinito è net_worth. Per asset, fornisci asset_id per una posizione aperta o chiusa. Per tag, fornisci tag_group_id. Per selezionare un singolo tag in quel gruppo, fornisci anche tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Facoltativo | Primo giorno di un intervallo CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Facoltativo | Utilizzato quando scope = tag. Recupera l'ID con list_tags. |
| `tag_id` | string Facoltativo | Quando scope = tag, specifica l'ID di un tag nel gruppo o ometti questo campo per selezionare l'intero gruppo. |

### Esempio di chiamata · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce i tassi di cambio per USD e nella valuta base con la relativa fonte. Indica una data per leggere i tassi archiviati.

Campi restituiti (se applicabili) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `date` | string Facoltativo | Una data passata; utilizza i tassi di cambio del registro giornaliero di quel giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esempio di chiamata · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce ipotesi FIRE, ambito, obiettivo, reddito passivo e stime di avanzamento.

Campi restituiti (se applicabili) · `settings` · `counted_scope` · `counted` · `passive_income`

Nessun parametro di ingresso.

### Esempio di chiamata · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce patrimonio netto, attività, passività, conteggi e risultati delle posizioni con costo di carico registrato.

Campi restituiti (se applicabili) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |

### Esempio di chiamata · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce valori iniziale e finale, variazione e rendimento dell’investimento. Con storico insufficiente alcuni campi possono essere null. CUSTOM richiede entrambe le date.

Campi restituiti (se applicabili) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `range` | string Obbligatorio | 1W, 1M, 3M, 6M e 1Y finiscono adesso; MTD e YTD iniziano dal mese o dall'anno; ALL copre l'intera storia; CUSTOM necessita di start_date e end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Facoltativo | Utilizzato quando scope = asset. |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |
| `curve` | string Facoltativo | value (predefinito) mostra il valore dell’ambito; earnings mostra profitti e perdite cumulativi dal primo giorno, come nel grafico P&L. value · earnings |
| `end_date` | string Facoltativo | Ultimo giorno di un intervallo di CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Facoltativo | Restituisci anche ogni punto del grafico. Il valore predefinito è false. |
| `scope` | string Facoltativo | Il valore predefinito è net_worth. Per asset, fornisci asset_id per una posizione aperta o chiusa. Per tag, fornisci tag_group_id. Per selezionare un singolo tag in quel gruppo, fornisci anche tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Facoltativo | Primo giorno di un intervallo CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Facoltativo | Utilizzato quando scope = tag. Recupera l'ID con list_tags. |
| `tag_id` | string Facoltativo | Quando scope = tag, specifica l'ID di un tag nel gruppo o ometti questo campo per selezionare l'intero gruppo. |

### Esempio di chiamata · tools/call

````
{
  "name": "get_performance",
  "arguments": {
    "range": "1M",
    "include_points": true
  }
}
````

## `get_snapshot_detail`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce posizioni, debiti, tassi di cambio, fonti dei prezzi e completezza di un singolo snapshot.

Campi restituiti (se applicabili) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |
| `date` | string Facoltativo | Una data; viene utilizzato il registro giornaliero di quel giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Facoltativo | Un record da list_snapshot_records. |

### Esempio di chiamata · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce i valori datati di patrimonio netto, attività e passività con il numero di giorni sorgente. max_points limita il numero di punti restituiti.

Campi restituiti (se applicabili) · `currency` · `day_count` · `points`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |
| `end_date` | string Facoltativo | Ultimo giorno compreso. Default ad oggi. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Facoltativo | Il valore predefinito è 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Facoltativo | Primo giorno compreso. Il valore predefinito è il primo record. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esempio di chiamata · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Lettura · attiva Accesso agenti e sblocca l’app

Restituisce il saldo totale delle passività nella valuta di reportistica e ogni singola passività.

Campi restituiti (se applicabili) · `currency` · `total` · `liabilities`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |

### Esempio di chiamata · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Lettura · attiva Accesso agenti e sblocca l’app

Elenca posizioni aperte e conti in contanti con ID, valuta nativa, quantità, valori, costi, pesi ed etichette. Il parametro currency imposta la valuta di reportistica.

Campi restituiti (se applicabili) · `currency` · `as_of` · `positions`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `category` | string Facoltativo | Solo posizioni di questa categoria. `custom` copre contanti, depositi e beni valutati manualmente. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |

### Esempio di chiamata · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Lettura · attiva Accesso agenti e sblocca l’app

Elenca identificativi e fonti degli snapshot datati per il dettaglio o l’eliminazione.

Campi restituiti (se applicabili) · `currency` · `records`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `end_date` | string Facoltativo | Ultimo giorno, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Facoltativo | Il valore predefinito è 100. maximum = 500 / minimum = 1 |
| `start_date` | string Facoltativo | Primo giorno, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esempio di chiamata · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima del cambio della valuta di reportistica del portafoglio.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `currency` | string Obbligatorio | Codice valuta ISO 4217, ad esempio USD o CNY. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Scrittura · autorizza la registrazione e conferma l’anteprima

Mostra l’anteprima di una modifica alle ipotesi FIRE. Indica la spesa annua in valuta base e i tassi come frazioni decimali.

Campi restituiti (se applicabili) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, valori predefiniti e vincoli |
| --- | --- | --- |
| `annual_contribution` | number | null Facoltativo | Aggiunto ogni anno, nella valuta di base; null è automatico (ciò che è entrato dall'esterno negli ultimi dodici mesi). minimum = 0 |
| `annual_spending` | number Facoltativo | Spesa annuale nella valuta di base. exclusiveMinimum = 0 |
| `birth_year` | integer | null Facoltativo | Con plan_to_age, pianifica fino a quell’età; imposta entrambi su null per pianificare solo in base al tasso di prelievo. |
| `expected_return` | number Facoltativo | Rendimento annuale come frazione, solo per la proiezione. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Facoltativo | Conta i dividendi dei prossimi dodici mesi come reddito passivo. |
| `include_interest` | boolean Facoltativo | Contare gli interessi sui depositi a termine dei prossimi dodici mesi come reddito passivo. |
| `plan_to_age` | integer | null Facoltativo | Età target per la proiezione finanziaria. Deve superare l'età attuale. |
| `withdrawal_rate` | number Facoltativo | Tasso di prelievo espresso come numero decimale. La regola del 4% corrisponde a 0.04. Si può scegliere 0.03, 0.035, 0.04 o un altro tasso. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Guide correlate

- [Riferimento strumenti MCP WorthTrail](https://worthtrail.app/it/mcp/tools/)
- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Cronologia versioni](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
