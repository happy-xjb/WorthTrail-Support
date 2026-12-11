[HTML](https://worthtrail.app/it/mcp/tools/plans/)

# Debiti, depositi vincolati e piani periodici

Debiti, depositi vincolati e piani periodici. Autorizzazioni, parametri, risultati ed esempi di chiamata. Verificato per v1.4.69. Consulta le [regole su autorizzazioni, risposte, errori e nuovi tentativi](https://worthtrail.app/it/mcp/tools/#protocol).

## Strumenti in questa pagina

- [`add_liability`](https://worthtrail.app/it/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/it/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/it/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/it/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/it/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/it/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/it/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/it/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/it/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/it/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/it/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/it/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/it/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/it/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/it/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/it/mcp/tools/plans/#update_liability)

## `add_liability`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: creazione di una passività nel saldo e nella valuta di apertura.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- |
| `balance` | number Obbligatorio | Importo dovuto (0 è consentito per una carta di credito o una linea di credito pagata). minimum = 0 |
| `currency` | string Obbligatorio | Codice valuta ISO. |
| `name` | string Obbligatorio | Nome della responsabilità. maxLength = 100 / minLength = 1 |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `notes` | string Facoltativo | Note facoltative mostrate in WorthTrail. maxLength = 500 |
| `tags` | object Facoltativo | Tag opzionali come {"tag group": "tag"}, per nome o ID da list_tags; null cancella un gruppo e i gruppi esclusi mantengono il proprio tag. Un gruppo o un tag che non esiste ancora viene creato prima con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "add_liability",
  "arguments": {
    "name": "Loan",
    "currency": "USD",
    "balance": 10000
  }
}
````

## `delete_liability`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: cancellazione permanente di una passività, cronologia delle transazioni e piano di rimborso automatico.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Obbligatorio | Da list_liabilities. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene il saldo del passivo e le registrazioni dei rimborsi, degli aumenti e delle rettifiche.

Campi dei risultati (se applicabile) · `liability` · `balance` · `state` · `transactions`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
| `liability_id` | string Obbligatorio | Da list_liabilities. |
| `limit` | integer Facoltativo | Il valore predefinito è 50. maximum = 500 / minimum = 1 |

### Esempio di chiamata · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene occorrenze paginate di piani di investimento e di rimborso.

Campi dei risultati (se applicabile) · `runs` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
| `end_date` | string Facoltativo | Scadenza entro questo giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Facoltativo | Il valore predefinito è 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Facoltativo | Righe da saltare, per la pagina successiva. Il valore predefinito è 0. minimum = 0 |
| `plan_id` | string Facoltativo | Viene eseguito solo questo piano, da list_recurring_plans. |
| `plan_kind` | string Facoltativo |  investment · repayment |
| `start_date` | string Facoltativo | Scadenza a partire da questo giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esempio di chiamata · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene piani di investimento e di rimborso, facoltativamente inclusi piani terminati.

Campi dei risultati (se applicabile) · `plans`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `include_ended` | boolean Facoltativo | Elenca anche i piani terminati. Il valore predefinito è false. |

### Esempio di chiamata · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene eventi del ciclo di vita del deposito paginato, inclusi interessi e regolamento.

Campi dei risultati (se applicabile) · `events` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- |
| `asset_id` | string Facoltativo | Solo gli eventi di questo deposito. |
| `limit` | integer Facoltativo | Il valore predefinito è 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Facoltativo | Righe da saltare, per la pagina successiva. Il valore predefinito è 0. minimum = 0 |

### Esempio di chiamata · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene depositi a termine, capitale, tassi, scadenza e dettagli di regolamento.

Campi dei risultati (se applicabile) · `term_deposits`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- |
| `include_closed` | boolean Facoltativo | Elenca anche i depositi scaduti, ritirati e rinnovati. Il valore predefinito è false. |

### Esempio di chiamata · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: l'apertura di un deposito a termine. Fornire un termine o una data di scadenza e un tasso annuo frazionario.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- |
| `annual_rate` | number Obbligatorio | Tasso annuo nominale come frazione: 0.0215 è 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Obbligatorio | Codice valuta ISO. |
| `name` | string Obbligatorio | Nome del prodotto. maxLength = 100 / minLength = 1 |
| `principal` | number Obbligatorio |  exclusiveMinimum = 0 |
| `at_maturity` | string Facoltativo | Il valore predefinito è confirm_manually: WorthTrail chiede all'utente di confermare l'importo. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Facoltativo | Conto cassa opzionale da cui proviene il capitale. |
| `institution` | string Facoltativo | Banca o fornitore facoltativo. maxLength = 100 |
| `interest_destination` | string Facoltativo | Scegli dove accreditare il pagamento degli interessi. Per cash_account, specificare payout_cash_account_id. Il valore predefinito è add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Facoltativo | Il valore predefinito è at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Facoltativo |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Facoltativo | Note facoltative mostrate in WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Facoltativo | Conto in contanti che riceve interessi e il pagamento alla scadenza. |
| `start_date` | string Facoltativo | YYYY-MM-DD; il valore predefinito è oggi. Non può essere nel futuro. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Facoltativo | Tag opzionali come {"tag group": "tag"}, per nome o ID da list_tags; null cancella un gruppo e i gruppi esclusi mantengono il proprio tag. Un gruppo o un tag che non esiste ancora viene creato prima con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Facoltativo |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Facoltativo |  maximum = 600 / minimum = 1 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "open_term_deposit",
  "arguments": {
    "name": "Six-month deposit",
    "currency": "USD",
    "principal": 1000,
    "annual_rate": 0.02,
    "term_months": 6
  }
}
````

## `record_liability_increase`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: aumento di una passività esistente di un importo positivo.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obbligatorio | Importo aggiunto al debito. exclusiveMinimum = 0 |
| `liability_id` | string Obbligatorio | Una passività attiva, da list_liabilities. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_liability_increase",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 250
  }
}
````

## `record_liability_repayment`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: un rimborso e un finanziamento facoltativo da un conto cassa.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obbligatorio | Importo rimborsato; non più di quanto dovuto. exclusiveMinimum = 0 |
| `liability_id` | string Obbligatorio | Una passività attiva, da list_liabilities. |
| `cash_account_id` | string Facoltativo | Conto cassa opzionale da cui esce il rimborso. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_liability_repayment",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200
  }
}
````

## `save_investment_plan`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: un piano di investimenti nuovo o aggiornato. I nuovi piani richiedono la posizione di investimento e un importo o quantità.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Facoltativo | Denaro per acquisto o unità con fixed_quantity. Necessario per un nuovo piano. exclusiveMinimum = 0 |
| `amount_mode` | string Facoltativo | Investi un importo fisso di denaro (impostazione predefinita) o acquista un numero fisso di unità. fixed_amount · fixed_quantity |
| `asset_id` | string Facoltativo | La posizione da acquistare, da list_positions. Necessario per un nuovo piano. |
| `cash_account_id` | string Facoltativo | Conto contanti opzionale nella stessa valuta che paga; null lo rimuove durante la modifica. |
| `day_of_month` | integer Facoltativo | Per mensile; un mese più breve utilizza il suo ultimo giorno. Il valore predefinito è il giorno della data di inizio. maximum = 31 / minimum = 1 |
| `end_date` | string | null Facoltativo | Ultimo giorno facoltativo, YYYY-MM-DD; null lo rimuove durante la modifica. |
| `fixed_price` | number Facoltativo | Acquista ogni volta a questo prezzo anziché al prezzo di mercato. Obbligatorio per gli asset valutati manualmente. exclusiveMinimum = 0 |
| `frequency` | string Facoltativo | Necessario per un nuovo piano. daily · weekly · biweekly · monthly |
| `plan_id` | string Facoltativo | Piano opzionale da modificare, da list_recurring_plans. |
| `start_date` | string Facoltativo | Primo giorno, YYYY-MM-DD; oggi o più tardi. Impostazioni predefinite ad oggi per un nuovo piano. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Facoltativo | Ora locale HH:mm. Il valore predefinito è 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Facoltativo | 1 è domenica… 7 è sabato, per settimanale e bisettimanale. Il valore predefinito è il giorno della settimana della data di inizio. maximum = 7 / minimum = 1 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "save_investment_plan",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "amount": 100,
    "frequency": "monthly"
  }
}
````

## `save_repayment_plan`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: un piano di rimborso nuovo o aggiornato. I nuovi piani richiedono una responsabilità e un importo.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `allows_negative_cash` | boolean Facoltativo | Continua a pagare quando il conto in contanti scende sotto lo zero. Il valore predefinito è false. |
| `amount` | number Facoltativo | Importo rimborsato ogni volta. Necessario per un nuovo piano. exclusiveMinimum = 0 |
| `cash_account_id` | string Facoltativo | Conto contanti opzionale nella stessa valuta che paga; null lo rimuove durante la modifica. |
| `day_of_month` | integer Facoltativo | Per mensile; un mese più breve utilizza il suo ultimo giorno. Il valore predefinito è il giorno della data di inizio. maximum = 31 / minimum = 1 |
| `end_date` | string | null Facoltativo | Ultimo giorno facoltativo, YYYY-MM-DD; null lo rimuove durante la modifica. |
| `frequency` | string Facoltativo | Necessario per un nuovo piano. daily · weekly · biweekly · monthly |
| `liability_id` | string Facoltativo | Da list_liabilities. Necessario per un nuovo piano. |
| `plan_id` | string Facoltativo | Piano opzionale da modificare, da list_recurring_plans. |
| `start_date` | string Facoltativo | Primo giorno, YYYY-MM-DD; oggi o più tardi. Impostazioni predefinite ad oggi per un nuovo piano. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Facoltativo | Ora locale HH:mm. Il valore predefinito è 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Facoltativo | 1 è domenica… 7 è sabato, per settimanale e bisettimanale. Il valore predefinito è il giorno della settimana della data di inizio. maximum = 7 / minimum = 1 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "save_repayment_plan",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200,
    "frequency": "monthly"
  }
}
````

## `set_liability_balance`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la modifica successiva: una correzione al saldo effettivamente dovuto.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `balance` | number Obbligatorio | L'importo dovuto in quella data. minimum = 0 |
| `liability_id` | string Obbligatorio | Da list_liabilities. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "set_liability_balance",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "balance": 8500
  }
}
````

## `set_plan_state`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: sospensione, ripresa o fine di un piano ricorrente.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `plan_id` | string Obbligatorio | Da list_recurring_plans. |
| `state` | string Obbligatorio |  paused · active · ended |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "set_plan_state",
  "arguments": {
    "plan_id": "00000000-0000-4000-8000-000000000007",
    "state": "paused"
  }
}
````

## `settle_term_deposit`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente variazione: scadenza o ritiro anticipato. Per un ritiro parziale, specificare l'importo del capitale da ritirare.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | Il deposito è di asset_id, da list_term_deposits. |
| `kind` | string Obbligatorio |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Facoltativo | Conto contanti opzionale nella stessa valuta in cui riceve il denaro. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `fee` | number Facoltativo |  minimum = 0 |
| `interest` | number Facoltativo | Importo degli interessi pagati al momento del regolamento del deposito a termine. minimum = 0 |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `penalty` | number Facoltativo | Eventuale penalità per recesso anticipato. minimum = 0 |
| `principal` | number Facoltativo | Il capitale viene eliminato; per impostazione predefinita è tutto. Richiesto per partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "settle_term_deposit",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "kind": "partial_withdrawal",
    "principal": 100
  }
}
````

## `update_liability`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: modifica del nome, della data di inizio, delle note o dei tag di una responsabilità.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Obbligatorio | Da list_liabilities. |
| `name` | string Facoltativo | Nuovo nome. maxLength = 100 / minLength = 1 |
| `notes` | string Facoltativo | Note facoltative mostrate in WorthTrail. maxLength = 500 |
| `start_date` | string Facoltativo | Orario di inizio saldo di apertura: ISO 8601 (ora locale senza offset) o YYYY-MM-DD per mezzogiorno. Omettere per mantenere l'inizio corrente. Non può essere successivo a questo momento, la prima iscrizione successiva o l'inizio di qualsiasi piano di rimborso automatico. |
| `tags` | object Facoltativo | Tag opzionali come {"tag group": "tag"}, per nome o ID da list_tags; null cancella un gruppo e i gruppi esclusi mantengono il proprio tag. Un gruppo o un tag che non esiste ancora viene creato prima con save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Guide correlate

- [Guida agli strumenti MCP](https://worthtrail.app/it/mcp/tools/)
- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Cronologia delle versioni per il portafoglio e MCP](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
