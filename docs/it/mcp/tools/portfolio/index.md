[HTML](https://worthtrail.app/it/mcp/tools/portfolio/)

# Portafoglio, rendimento e istantanee

Portafoglio, rendimento e istantanee. Autorizzazioni, parametri, risultati ed esempi di chiamata. Verificato per v1.4.69. Consulta le [regole su autorizzazioni, risposte, errori e nuovi tentativi](https://worthtrail.app/it/mcp/tools/#protocol).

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

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: salvataggio dell'istantanea manuale di oggi, sostituzione di un record manuale precedente per oggi.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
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

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: eliminazione tramite ID snapshot. Non è possibile annullarlo. La cronologia automatica può essere ricaricata.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- |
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

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene le attività e le passività dei membri, il valore netto e i pesi per ciascun tag in un gruppo, inclusi gli elementi senza tag.

Campi dei risultati (se applicabile) · `tag_group` · `total_assets` · `groups`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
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

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene quantità, prezzi, costi, valore e dividendi in sospeso con data per un asset aperto, chiuso o eliminato.

Campi dei risultati (se applicabile) · `asset_id` · `days` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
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

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

Elenca il costo e il valore di mercato delle posizioni con un costo di acquisto registrato, i relativi guadagni o perdite realizzati e non realizzati e i guadagni o le perdite da posizioni chiuse.

Campi dei risultati (se applicabile) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |

### Esempio di chiamata · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene periodi di calendario con guadagni, rendimento e valore finale, facoltativamente inclusi i contributi.

Campi dei risultati (se applicabile) · `period` · `scope` · `periods` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- |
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

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

Mostra lo stato dei prezzi di mercato, le fonti di dati di mercato abilitate, le lacune nei dati storici e i progressi nel colmare tali lacune.

Campi dei risultati (se applicabile) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Questo strumento non accetta parametri di input.

### Esempio di chiamata · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

Mostra il prelievo attuale e massimo e le date del picco, del minimo e del recupero per ciascun calo.

Campi dei risultati (se applicabile) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string Obbligatorio | 1W, 1M, 3M, 6M e 1Y finiscono adesso; MTD e YTD iniziano dal mese o dall'anno; ALL copre l'intera storia; CUSTOM necessita di start_date e end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Facoltativo | Utilizzato quando scope = asset. |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |
| `end_date` | string Facoltativo | Ultimo giorno di un intervallo di CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Facoltativo | Restituisce anche il prelievo di ogni giorno. Il valore predefinito è false. |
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

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

Mostra i tassi di cambio rispetto al dollaro USA e alla valuta di base e ne identifica l'origine. Specificare una data per recuperare i tassi di cambio storici memorizzati.

Campi dei risultati (se applicabile) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string Facoltativo | Un giorno passato; le tariffe del suo record giornaliero. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esempio di chiamata · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene FIRE ipotesi, ambito, target, reddito passivo e stime di progresso.

Campi dei risultati (se applicabile) · `settings` · `counted_scope` · `counted` · `passive_income`

Questo strumento non accetta parametri di input.

### Esempio di chiamata · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

Mostra patrimonio netto, attività, passività, numero di posizioni e risultato delle posizioni con costo di acquisto registrato.

Campi dei risultati (se applicabile) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- |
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

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

Mostra le valutazioni iniziali e finali, la variazione di valore e il rendimento dell'investimento. Se i dati storici non sono sufficienti, alcuni campi possono essere null. Per CUSTOM, specificare entrambe le date.

Campi dei risultati (se applicabile) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- |
| `range` | string Obbligatorio | 1W, 1M, 3M, 6M e 1Y finiscono adesso; MTD e YTD iniziano dal mese o dall'anno; ALL copre l'intera storia; CUSTOM necessita di start_date e end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Facoltativo | Utilizzato quando scope = asset. |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |
| `curve` | string Facoltativo | Utilizzare value (predefinito) per tracciare il valore totale delle posizioni selezionate. Usa earnings per tracciare profitti o perdite cumulativi dal primo giorno. value · earnings |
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

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

Mostra le posizioni, i debiti in sospeso e i tassi di cambio nell'istantanea selezionata, le fonti dei suoi prezzi e se i suoi dati sono completi.

Campi dei risultati (se applicabile) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |
| `date` | string Facoltativo | Un giorno; viene utilizzato il suo record giornaliero. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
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

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene il patrimonio netto datato, i valori delle attività e delle passività e il conteggio dei giorni di origine. max_points controlla il campionamento.

Campi dei risultati (se applicabile) · `currency` · `day_count` · `points`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- |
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

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene il saldo totale delle passività nella valuta di segnalazione e i record delle singole passività.

Campi dei risultati (se applicabile) · `currency` · `total` · `liabilities`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Facoltativo | Codice valuta ISO in cui riportare gli importi. Per impostazione predefinita è la valuta di base dell'utente. |

### Esempio di chiamata · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

Elenca le posizioni di investimento aperte e i conti contanti con i relativi ID, valute originali, quantità, valutazioni, costi, pesi di portafoglio e tag. Utilizzare currency per selezionare la valuta per il reporting degli importi.

Campi dei risultati (se applicabile) · `currency` · `as_of` · `positions`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- |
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

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene identificatori di record datati e fonti per i dettagli o l'eliminazione dello snapshot.

Campi dei risultati (se applicabile) · `currency` · `records`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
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

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: cambio della valuta di reporting del portafoglio.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- |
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

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: una modifica alle FIRE ipotesi. Utilizza la spesa annuale nella valuta di base e i tassi come frazioni.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
| `annual_contribution` | number | null Facoltativo | Aggiunto ogni anno, nella valuta di base; null è automatico (ciò che è entrato dall'esterno negli ultimi dodici mesi). minimum = 0 |
| `annual_spending` | number Facoltativo | Spesa annuale nella valuta di base. exclusiveMinimum = 0 |
| `birth_year` | integer | null Facoltativo | Con plan_to_age, pianifica fino a quell'età; entrambi null pianificare solo in base al tasso di prelievo. |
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

- [Guida agli strumenti MCP](https://worthtrail.app/it/mcp/tools/)
- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Cronologia delle versioni per il portafoglio e MCP](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
