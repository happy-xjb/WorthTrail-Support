[HTML](https://worthtrail.app/it/mcp/tools/transactions/)

# Operazioni di investimento e movimenti di liquidità

Operazioni di investimento e movimenti di liquidità. Autorizzazioni, parametri, risultati ed esempi di chiamata. Verificato per v1.4.69. Consulta le [regole su autorizzazioni, risposte, errori e nuovi tentativi](https://worthtrail.app/it/mcp/tools/#protocol).

## Strumenti in questa pagina

- [`correct_holding`](https://worthtrail.app/it/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/it/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/it/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/it/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/it/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/it/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/it/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/it/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/it/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/it/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/it/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/it/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/it/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/it/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/it/mcp/tools/transactions/#update_transaction)

## `correct_holding`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: una correzione datata alla quantità effettiva detenuta o al costo riportato dal broker.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- |
| `asset_id` | string Obbligatorio | Un'azienda, da list_positions. |
| `average_cost` | number Facoltativo | Costo medio per unità nella valuta dell'asset. minimum = 0 |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `diluted_cost` | number Facoltativo | Costo diluito per unità nella valuta dell'asset, anziché average_cost. minimum = 0 |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `quantity` | number Facoltativo | Numero totale di quote effettivamente detenute alla data specificata. Se omesso, la quantità rimane invariata e viene corretto solo il costo. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "correct_holding",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 20,
    "average_cost": 125
  }
}
````

## `delete_transaction`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: rimozione di una partecipazione idonea, registrazione di contanti o passività e ricalcolo del suo saldo. Questa eliminazione non può essere annullata.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obbligatorio | Da list_transactions o list_liability_transactions. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene una cronologia paginata dell'intero portafoglio filtrata per data, posizione, responsabilità, categoria o tipo.

Campi dei risultati (se applicabile) · `records` · `next_offset`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
| `asset_id` | string Facoltativo | Solo i record che coinvolgono questa risorsa, aperti o chiusi. |
| `category` | string Facoltativo |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Facoltativo | Entro o prima di questo giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Facoltativo |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Facoltativo | Solo i documenti che implicano questa responsabilità. |
| `limit` | integer Facoltativo | Il valore predefinito è 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Facoltativo | Righe da saltare, per la pagina successiva. Il valore predefinito è 0. minimum = 0 |
| `start_date` | string Facoltativo | In o dopo questo giorno. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Esempio di chiamata · tools/call

````
{
  "name": "list_history",
  "arguments": {
    "start_date": "2026-06-01",
    "end_date": "2026-06-30"
  }
}
````

## `list_transactions`

Lettura · occorre abilitare l’accesso agenti e sbloccare l’app

La risposta contiene operazioni e correzioni per un'azienda o registrazioni per un conto cassa, inclusi gli ID dei record.

Campi dei risultati (se applicabile) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | Un conto di deposito o di cassa aperto o chiuso, da list_positions o list_closed_positions. |
| `limit` | integer Facoltativo | Il valore predefinito è 50. maximum = 500 / minimum = 1 |

### Esempio di chiamata · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Controlla le transazioni 1–100 nell'ordine fornito. Il risultato contiene un'anteprima per ogni riga, o validation_failed. L'intero batch utilizza una conferma e produce una voce nel registro delle modifiche dell'agente.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
| `items` | array[object] Obbligatorio | Elenco delle transazioni in ordine di esecuzione. Ogni riga richiede type (cash_change, cash_interest, cash_fee, cash_transfer, buy o sell) e i parametri dello strumento individuale corrispondente. Ometti confirmation all'interno di ogni riga. maxItems = 100 / minItems = 1 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_batch_transactions",
  "arguments": {
    "items": [
      {
        "type": "buy",
        "asset_id": "00000000-0000-4000-8000-000000000001",
        "quantity": 5,
        "price": 80,
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "date": "2026-06-02"
      },
      {
        "type": "cash_fee",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 2,
        "date": "2026-06-03"
      },
      {
        "type": "cash_interest",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 4,
        "date": "2026-06-04"
      }
    ]
  }
}
````

## `record_buy`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Mostra un'anteprima di un acquisto di azioni o di una sottoscrizione confermata di quote di fondi in una posizione esistente. Specificare il prezzo di esecuzione quando si registrano le commissioni o si regola tramite un conto contanti nella stessa valuta.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | L'azienda, da list_positions. |
| `quantity` | number Obbligatorio | Unità scambiate. exclusiveMinimum = 0 |
| `cash_account_id` | string Facoltativo | Conto di cassa opzionale nella stessa valuta che paga un acquisto o riceve una vendita. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `fee` | number Facoltativo | Commissione di transazione opzionale (commissione/imposta) nella valuta della posizione di investimento. Aggiunge la base del costo di acquisto e il deflusso di cassa; sottrae dalla vendita il guadagno realizzato e i proventi in contanti. Richiede il prezzo. minimum = 0 |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `price` | number Facoltativo | Prezzo facoltativo per quota nella valuta della posizione di investimento. Senza di esso la posizione dell’investimento cambia ma il suo costo medio non cambia, e una vendita non registra alcun guadagno realizzato. Obbligatorio con cash_account_id. minimum = 0 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_buy",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 10,
    "price": 125,
    "fee": 1,
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "date": "2026-06-02T10:30:00-04:00"
  }
}
````

## `record_cash_change`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: un deposito o un prelievo in contanti nella valuta del conto. Utilizza un importo firmato.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obbligatorio | Importo firmato nella valuta del conto. |
| `cash_account_id` | string Obbligatorio | ID del conto cassa. Usa list_positions e seleziona un record con kind = cash. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_cash_change",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 500
  }
}
````

## `record_cash_fee`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: una spesa di investimento autonoma detratta dalla liquidità. Fornire un importo di commissione positivo.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obbligatorio | Importo della commissione positivo nella valuta del conto. exclusiveMinimum = 0 |
| `cash_account_id` | string Obbligatorio | ID del conto da cui viene detratta la commissione. Usa list_positions e seleziona un record con kind = cash. |
| `asset_id` | string Facoltativo | La trattenuta facoltativa a cui si riferisce questa commissione (ad esempio, una commissione di custodia ADR). |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_cash_fee",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 2
  }
}
````

## `record_cash_interest`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente variazione: interessi positivi accreditati in contanti e inclusi nel reddito da investimenti.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obbligatorio | Importo degli interessi positivi nella valuta del conto. exclusiveMinimum = 0 |
| `cash_account_id` | string Obbligatorio | ID del conto accreditato con gli interessi. Usa list_positions e seleziona un record con kind = cash. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_cash_interest",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 4
  }
}
````

## `record_cash_transfer`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: trasferimento di contanti collegato o FX gambe e commissione. La destinazione del rifornimento procede per FX.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obbligatorio | Importo in uscita dal conto di origine nella valuta di origine. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Obbligatorio | Il conto che lasciano i soldi. |
| `to_cash_account_id` | string Obbligatorio | Il conto in cui arrivano i soldi. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `fee` | number Facoltativo | Trasferimento facoltativo o commissione FX pagata nella valuta del conto delle commissioni. Conta come una spesa di investimento e si annulla atomicamente con il trasferimento. minimum = 0 |
| `fee_account` | string Facoltativo | Il conto addebitava la commissione. Per la conversione di valuta il valore predefinito è destination. Per i trasferimenti nella stessa valuta il valore predefinito è source. source · destination |
| `fee_cash_account_id` | string Facoltativo | Conto contante di terze parti opzionale che paga la commissione (ad esempio commissione USD su un cambio HKD→CNY). Sostituisce fee_account. |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `received_amount` | number Facoltativo | Importo che arriva sul conto di destinazione nella sua valuta. Richiesto per gli scambi di valute incrociate; omettere (o abbinare l'importo) per i trasferimenti nella stessa valuta. exclusiveMinimum = 0 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_cash_transfer",
  "arguments": {
    "from_cash_account_id": "00000000-0000-4000-8000-000000000002",
    "to_cash_account_id": "00000000-0000-4000-8000-000000000003",
    "amount": 100,
    "received_amount": 720
  }
}
````

## `record_corporate_action`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: un frazionamento, un frazionamento inverso o un'emissione bonus su una partecipazione idonea utilizzando la data ex e il rapporto.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | Una partecipazione quotata, da list_positions. |
| `denominator` | integer Obbligatorio | Numero di azioni prima dell'operazione societaria: 1 per un frazionamento inverso di 3-per-1, 5 per un frazionamento inverso di 1-per-5 o 10 per 2 azioni bonus per 10 possedute. Deve differire da numerator. minimum = 1 |
| `ex_date` | string Obbligatorio | La data ex (YYYY-MM-DD) in cui entra in vigore l'emissione frazionata o bonus. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Obbligatorio | Azioni post-azione (ad esempio 3 per un frazionamento inverso 3-per-1, 1 per un frazionamento inverso 1-per-5, 12 per un bonus di 10-per-2). minimum = 1 |
| `kind` | string Facoltativo | Tipo di azione aziendale facoltativa. Il valore predefinito è split se numerator > denominator, altrimenti reverse_split. split · reverse_split · bonus_issue |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_corporate_action",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "ex_date": "2026-06-02",
    "numerator": 3,
    "denominator": 1
  }
}
````

## `record_sell`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Mostra un'anteprima della vendita di azioni o del riscatto di quote di fondi. La quantità non può superare le unità detenute. Se specifichi il prezzo di esecuzione e il costo è noto, lo strumento calcola il guadagno o la perdita realizzati.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | L'azienda, da list_positions. |
| `quantity` | number Obbligatorio | Unità scambiate. exclusiveMinimum = 0 |
| `cash_account_id` | string Facoltativo | Conto di cassa opzionale nella stessa valuta che paga un acquisto o riceve una vendita. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `fee` | number Facoltativo | Commissione di transazione opzionale (commissione/imposta) nella valuta della posizione di investimento. Aggiunge la base del costo di acquisto e il deflusso di cassa; sottrae dalla vendita il guadagno realizzato e i proventi in contanti. Richiede il prezzo. minimum = 0 |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `price` | number Facoltativo | Prezzo facoltativo per quota nella valuta della posizione di investimento. Senza di esso la posizione dell’investimento cambia ma il suo costo medio non cambia, e una vendita non registra alcun guadagno realizzato. Obbligatorio con cash_account_id. minimum = 0 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_sell",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 3,
    "price": 130,
    "fee": 1
  }
}
````

## `record_unit_yield`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: reddito ricevuto come unità di detenzione aggiuntive.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obbligatorio | Un'azienda, da list_positions. |
| `quantity` | number Obbligatorio | Unità ricevute. exclusiveMinimum = 0 |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "record_unit_yield",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 0.5
  }
}
````

## `update_cash_transaction`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: modifica di una registrazione di cassa supportata o di un trasferimento FX collegato. I campi validi dipendono dal tipo.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obbligatorio | Un ID di ingresso cassa da list_transactions. |
| `amount` | number Facoltativo | Nuovo importo nella valuta della voce. Per manualAdjustment, utilizza un importo firmato. Per openingBalance, utilizza zero o un importo positivo. I trasferimenti e i cambi di valuta richiedono un importo positivo. |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `fee` | number | null Facoltativo | Solo per trasferimenti o scambi FX: nuovo importo della commissione nella valuta del conto della commissione; null o 0 rimuove la tariffa allegata. minimum = 0 |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `received_amount` | number Facoltativo | Solo per cambi multivaluta FX: nuovo importo ricevuto nella valuta di destinazione. exclusiveMinimum = 0 |
| `sent_amount` | number Facoltativo | Solo per scambi multivaluta FX: nuovo importo inviato nella valuta di origine. exclusiveMinimum = 0 |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "update_cash_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "amount": 480
  }
}
````

## `update_transaction`

Scrittura · occorre autorizzare la registrazione e confermare l’anteprima

Questo strumento mostra un'anteprima prima di registrare la seguente modifica: modifica di un'operazione, mantenimento della correzione o rendimento unitario. I campi modificabili dipendono dal tipo di record.

Campi dei risultati (se applicabile) · `status` · `preview` · `change_id` · `can_undo`

| Parametro | Tipo e obbligatorietà | Significato, default e vincoli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obbligatorio | Una correzione di acquisto, vendita o mantenimento, da list_transactions. |
| `action` | string Facoltativo | Se omesso, viene mantenuta la direzione commerciale esistente. Omettere questo campo per una correzione di posizione. buy · sell |
| `average_cost` | number | null Facoltativo | Il costo medio unitario di una correzione di mantenimento; null lascia che venga calcolato al prezzo di mercato. Solo per una correzione della posizione di investimento. minimum = 0 |
| `date` | string Facoltativo | Quando è successo: ISO 8601 (ora locale se non c'è differenza), o YYYY-MM-DD per mezzogiorno di quel giorno. Impostazioni predefinite ad ora. Non può essere nel futuro. |
| `fee` | number | null Facoltativo | Commissione di transazione nella valuta dell'asset; null o 0 lo cancella. Inadempienza alla tariffa attuale. Non per una correzione della posizione di investimento. minimum = 0 |
| `note` | string Facoltativo | Nota facoltativa mostrata in WorthTrail. maxLength = 500 |
| `price` | number | null Facoltativo | Prezzo unitario nella valuta dell'asset; null lo cancella. Valore predefinito al prezzo corrente. Non per una correzione della posizione di investimento. minimum = 0 |
| `quantity` | number Facoltativo | Le unità di un'operazione (sopra lo zero) o la posizione di investimento impostata da una correzione. Il valore predefinito è quello attuale. |
| `confirmation` | string Facoltativo | Il codice dall'anteprima di questo strumento. Omettilo per ottenere l'anteprima. |

### Esempio di chiamata · tools/call

````
{
  "name": "update_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "quantity": 4,
    "price": 120
  }
}
````

## Guide correlate

- [Guida agli strumenti MCP](https://worthtrail.app/it/mcp/tools/)
- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Cronologia delle versioni per il portafoglio e MCP](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
