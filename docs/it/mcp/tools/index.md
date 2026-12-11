[HTML](https://worthtrail.app/it/mcp/tools/)

# Guida agli strumenti MCP

Questa guida si basa sul catalogo `tools/list` di WorthTrail 1.4.69. Scegli lo strumento in base all’operazione e prepara la chiamata con gli ID del tuo portafoglio.

## Cerca uno strumento per attività

- [Portafoglio, rendimento e istantanee](https://worthtrail.app/it/mcp/tools/portfolio/) (19) [`create_snapshot`](https://worthtrail.app/it/mcp/tools/portfolio/#create_snapshot), [`delete_snapshots`](https://worthtrail.app/it/mcp/tools/portfolio/#delete_snapshots), [`get_allocation`](https://worthtrail.app/it/mcp/tools/portfolio/#get_allocation), [`get_asset_history`](https://worthtrail.app/it/mcp/tools/portfolio/#get_asset_history), [`get_cost_basis`](https://worthtrail.app/it/mcp/tools/portfolio/#get_cost_basis), [`get_daily_earnings`](https://worthtrail.app/it/mcp/tools/portfolio/#get_daily_earnings), [`get_data_status`](https://worthtrail.app/it/mcp/tools/portfolio/#get_data_status), [`get_drawdown`](https://worthtrail.app/it/mcp/tools/portfolio/#get_drawdown), [`get_exchange_rates`](https://worthtrail.app/it/mcp/tools/portfolio/#get_exchange_rates), [`get_fire`](https://worthtrail.app/it/mcp/tools/portfolio/#get_fire), [`get_net_worth`](https://worthtrail.app/it/mcp/tools/portfolio/#get_net_worth), [`get_performance`](https://worthtrail.app/it/mcp/tools/portfolio/#get_performance), [`get_snapshot_detail`](https://worthtrail.app/it/mcp/tools/portfolio/#get_snapshot_detail), [`get_snapshots`](https://worthtrail.app/it/mcp/tools/portfolio/#get_snapshots), [`list_liabilities`](https://worthtrail.app/it/mcp/tools/portfolio/#list_liabilities), [`list_positions`](https://worthtrail.app/it/mcp/tools/portfolio/#list_positions), [`list_snapshot_records`](https://worthtrail.app/it/mcp/tools/portfolio/#list_snapshot_records), [`set_base_currency`](https://worthtrail.app/it/mcp/tools/portfolio/#set_base_currency), [`update_fire_settings`](https://worthtrail.app/it/mcp/tools/portfolio/#update_fire_settings)
- [Operazioni di investimento e movimenti di liquidità](https://worthtrail.app/it/mcp/tools/transactions/) (15) [`correct_holding`](https://worthtrail.app/it/mcp/tools/transactions/#correct_holding), [`delete_transaction`](https://worthtrail.app/it/mcp/tools/transactions/#delete_transaction), [`list_history`](https://worthtrail.app/it/mcp/tools/transactions/#list_history), [`list_transactions`](https://worthtrail.app/it/mcp/tools/transactions/#list_transactions), [`record_batch_transactions`](https://worthtrail.app/it/mcp/tools/transactions/#record_batch_transactions), [`record_buy`](https://worthtrail.app/it/mcp/tools/transactions/#record_buy), [`record_cash_change`](https://worthtrail.app/it/mcp/tools/transactions/#record_cash_change), [`record_cash_fee`](https://worthtrail.app/it/mcp/tools/transactions/#record_cash_fee), [`record_cash_interest`](https://worthtrail.app/it/mcp/tools/transactions/#record_cash_interest), [`record_cash_transfer`](https://worthtrail.app/it/mcp/tools/transactions/#record_cash_transfer), [`record_corporate_action`](https://worthtrail.app/it/mcp/tools/transactions/#record_corporate_action), [`record_sell`](https://worthtrail.app/it/mcp/tools/transactions/#record_sell), [`record_unit_yield`](https://worthtrail.app/it/mcp/tools/transactions/#record_unit_yield), [`update_cash_transaction`](https://worthtrail.app/it/mcp/tools/transactions/#update_cash_transaction), [`update_transaction`](https://worthtrail.app/it/mcp/tools/transactions/#update_transaction)
- [Posizioni, conti e tag](https://worthtrail.app/it/mcp/tools/assets/) (17) [`add_cash_account`](https://worthtrail.app/it/mcp/tools/assets/#add_cash_account), [`add_manual_asset`](https://worthtrail.app/it/mcp/tools/assets/#add_manual_asset), [`add_market_asset`](https://worthtrail.app/it/mcp/tools/assets/#add_market_asset), [`add_market_assets`](https://worthtrail.app/it/mcp/tools/assets/#add_market_assets), [`close_position`](https://worthtrail.app/it/mcp/tools/assets/#close_position), [`delete_asset`](https://worthtrail.app/it/mcp/tools/assets/#delete_asset), [`delete_asset_price`](https://worthtrail.app/it/mcp/tools/assets/#delete_asset_price), [`delete_tag_group`](https://worthtrail.app/it/mcp/tools/assets/#delete_tag_group), [`list_asset_prices`](https://worthtrail.app/it/mcp/tools/assets/#list_asset_prices), [`list_closed_positions`](https://worthtrail.app/it/mcp/tools/assets/#list_closed_positions), [`list_deleted_records`](https://worthtrail.app/it/mcp/tools/assets/#list_deleted_records), [`list_tags`](https://worthtrail.app/it/mcp/tools/assets/#list_tags), [`record_asset_price`](https://worthtrail.app/it/mcp/tools/assets/#record_asset_price), [`save_tag_group`](https://worthtrail.app/it/mcp/tools/assets/#save_tag_group), [`search_assets`](https://worthtrail.app/it/mcp/tools/assets/#search_assets), [`update_asset`](https://worthtrail.app/it/mcp/tools/assets/#update_asset), [`update_closing_record`](https://worthtrail.app/it/mcp/tools/assets/#update_closing_record)
- [Dividendi e riconciliazione degli estratti conto](https://worthtrail.app/it/mcp/tools/income/) (12) [`get_dividend_forecast`](https://worthtrail.app/it/mcp/tools/income/#get_dividend_forecast), [`get_dividend_settings`](https://worthtrail.app/it/mcp/tools/income/#get_dividend_settings), [`get_reconciliation`](https://worthtrail.app/it/mcp/tools/income/#get_reconciliation), [`list_dividend_events`](https://worthtrail.app/it/mcp/tools/income/#list_dividend_events), [`list_dividends`](https://worthtrail.app/it/mcp/tools/income/#list_dividends), [`record_reconciliation`](https://worthtrail.app/it/mcp/tools/income/#record_reconciliation), [`record_statement_dividend`](https://worthtrail.app/it/mcp/tools/income/#record_statement_dividend), [`set_dividend_basis_tag_group`](https://worthtrail.app/it/mcp/tools/income/#set_dividend_basis_tag_group), [`set_dividend_ignored`](https://worthtrail.app/it/mcp/tools/income/#set_dividend_ignored), [`update_dividend_default`](https://worthtrail.app/it/mcp/tools/income/#update_dividend_default), [`update_dividend_record`](https://worthtrail.app/it/mcp/tools/income/#update_dividend_record), [`update_dividend_setting`](https://worthtrail.app/it/mcp/tools/income/#update_dividend_setting)
- [Debiti, depositi vincolati e piani periodici](https://worthtrail.app/it/mcp/tools/plans/) (16) [`add_liability`](https://worthtrail.app/it/mcp/tools/plans/#add_liability), [`delete_liability`](https://worthtrail.app/it/mcp/tools/plans/#delete_liability), [`list_liability_transactions`](https://worthtrail.app/it/mcp/tools/plans/#list_liability_transactions), [`list_plan_occurrences`](https://worthtrail.app/it/mcp/tools/plans/#list_plan_occurrences), [`list_recurring_plans`](https://worthtrail.app/it/mcp/tools/plans/#list_recurring_plans), [`list_term_deposit_events`](https://worthtrail.app/it/mcp/tools/plans/#list_term_deposit_events), [`list_term_deposits`](https://worthtrail.app/it/mcp/tools/plans/#list_term_deposits), [`open_term_deposit`](https://worthtrail.app/it/mcp/tools/plans/#open_term_deposit), [`record_liability_increase`](https://worthtrail.app/it/mcp/tools/plans/#record_liability_increase), [`record_liability_repayment`](https://worthtrail.app/it/mcp/tools/plans/#record_liability_repayment), [`save_investment_plan`](https://worthtrail.app/it/mcp/tools/plans/#save_investment_plan), [`save_repayment_plan`](https://worthtrail.app/it/mcp/tools/plans/#save_repayment_plan), [`set_liability_balance`](https://worthtrail.app/it/mcp/tools/plans/#set_liability_balance), [`set_plan_state`](https://worthtrail.app/it/mcp/tools/plans/#set_plan_state), [`settle_term_deposit`](https://worthtrail.app/it/mcp/tools/plans/#settle_term_deposit), [`update_liability`](https://worthtrail.app/it/mcp/tools/plans/#update_liability)
- [Contratti di opzione e regolamento](https://worthtrail.app/it/mcp/tools/options/) (4) [`add_option_position`](https://worthtrail.app/it/mcp/tools/options/#add_option_position), [`record_option_assignment`](https://worthtrail.app/it/mcp/tools/options/#record_option_assignment), [`record_option_expiration`](https://worthtrail.app/it/mcp/tools/options/#record_option_expiration), [`search_option_chain`](https://worthtrail.app/it/mcp/tools/options/#search_option_chain)
- [Modifiche dell’agente e backup](https://worthtrail.app/it/mcp/tools/access/) (4) [`get_backup_status`](https://worthtrail.app/it/mcp/tools/access/#get_backup_status), [`list_agent_changes`](https://worthtrail.app/it/mcp/tools/access/#list_agent_changes), [`undo_agent_change`](https://worthtrail.app/it/mcp/tools/access/#undo_agent_change), [`upload_backup`](https://worthtrail.app/it/mcp/tools/access/#upload_backup)

## Connessione, permessi e risposte

Attiva Accesso agenti, sblocca WorthTrail e attendi il caricamento del registro. Invia richieste autenticate all'endpoint di loopback Mac o all'endpoint LAN iPhone o iPad attivo. Ogni POST su `/mcp` richiede l'attuale token Bearer. Le scritture richiedono anche Consenti agli agenti di registrare modifiche. Il rilevamento elenca tutte le definizioni degli utensili anche con la registrazione disattivata. L'indennità gratuita copre dieci attività, conti di cassa e passività combinate. Le transazioni su posizioni esistenti non consumano un articolo.

Gli esempi mostrano il `params` di un JSON-RPC `tools/call`. Sostituisci gli UUID illustrativi, le date e gli importi con gli ID cercati e i dettagli effettivi dell'estratto conto. Le letture riuscite restituiscono JSON in `result.structuredContent` e un rendering del testo in `content`. Ogni voce dello strumento descrive il suo risultato. Per le letture impaginate, passa `next_offset` come offset successivo fino a null.

Un'anteprima di scrittura restituisce `status: needs_confirmation`, `preview`, `confirmation` e `expires_in_seconds`. L'applicazione client mostra l'anteprima, ottiene la tua approvazione e invia lo stesso strumento e gli stessi argomenti più il codice monouso. Per impostazione predefinita i codici sono dieci minuti, con 2, 5, 10, 30 e 60 minuti disponibili. Il server controlla il token, le impostazioni, gli argomenti e il codice. L'approvazione umana avviene nell'applicazione client. Una modifica riuscita normalmente restituisce `status: recorded`, la sua anteprima, `change_id` e `can_undo`. L'annullamento stesso non crea un nuovo ID di modifica.

Un token non valido restituisce HTTP 401. Un'origine o un host rifiutato restituisce 403. L'argomento dello strumento e gli errori di blocco restituiscono `result.isError` e un messaggio. Il nome di uno strumento sconosciuto è JSON-RPC −32602. Ispeziona anche lo stato strutturato per individuare eventuali errori di convalida batch. Correggi l'input e visualizza nuovamente l'anteprima dopo un codice scaduto o utilizzato.

Il corpo della richiesta HTTP è limitato a 1 MiB. Le richieste più grandi restituiscono 413. Il limite della riga della transazione viene controllato separatamente.

## Convenzioni su data, valuta e argomento

Utilizza i numeri JSON per importi, prezzi, quantità e commissioni. Utilizza i codici valuta ISO supportati. Per impostazione predefinita, la segnalazione viene effettuata nella valuta di base. Le transazioni utilizzano la valuta della posizione di investimento e il regolamento in contanti opzionale richiede una valuta del conto corrispondente. Utilizza ISO 8601 con un offset per un timestamp commerciale. Senza un offset, si applica l'ora del dispositivo locale. Un semplice YYYY-MM-DD su uno scambio significa mezzogiorno locale. I filtri dell'intervallo di date accettano YYYY-MM-DD. La riconciliazione dell'estratto conto accetta anche il fuso orario IANA. Le percentuali sono frazioni, quindi 0.05 significa 5%.

Le tabelle includono campi obbligatori e facoltativi, tipi nidificati e vincoli pubblicizzati. I valori omessi seguono i valori predefiniti indicati o le regole condizionali del gestore. I nuovi piani richiedono una frequenza, gli intervalli CUSTOM richiedono due date e un deposito richiede esattamente un termine o una specifica di scadenza. Controlla lo scopo dello strumento per la risorsa o il tipo di record pertinente. Sul tuo dispositivo, `initialize` restituisce `serverInfo.version`. [Scarica gli schemi di input e le annotazioni](https://worthtrail.app/mcp/tools/schema.json).

Due gestori specializzano la descrizione del campo valuta condiviso nello schema non elaborato. Su search_assets filtra i risultati, senza restrizioni valutarie quando omesso. Per impostazione predefinita, un dividendo dell'estratto conto utilizza la valuta della posizione di investimento, anche all'interno di un batch di riconciliazione. Le tabelle documentano queste regole del gestore. Gli schemi scaricabili preservano le definizioni pubblicizzate.

## Batch di transazioni, errori e tentativi

`record_batch_transactions` accetta 1–100 oggetti. Ognuno ha un `type` e i corrispondenti argomenti a strumento singolo. I tipi supportati sono `buy`, `sell`, `cash_change`, `cash_interest`, `cash_fee` e `cash_transfer`. Il chiamante fornisce l'ordine. Qualsiasi riga non valida restituisce `validation_failed`, indici di riga in base zero ed errori senza codice. La conferma conferma le righe in ordine. Un errore di commit generato ripristina lo stato precedente del portfolio. Un batch riuscito viene registrato e può essere annullato come unità. L'atomicità tra batch e il recupero dalla conclusione del processo non rientrano in questa garanzia.

Le transazioni ordinarie e i batch di transazioni non hanno un ID commerciale estero generale, un filtro duplicato o una chiave di idempotenza. Il codice di conferma impedisce la riproduzione di quel codice. Una nuova anteprima può registrare le stesse operazioni due volte. Controlla il registro e il registro dopo una risposta persa. I dividendi e la riconciliazione delle dichiarazioni hanno una semantica di ripetizione specifica per `reference` e `batch_id`. Un nuovo tentativo corrispondente può restituire `already_recorded` con `operation_id`. Le argomentazioni contrastanti vengono respinte. Ciascun array di righe di riconciliazione accetta al massimo 1,000 voci. `add_market_assets` apre fino a 50 partecipazioni quotate con i propri controlli di simboli duplicati.

## Un solo acquisto, dall'anteprima alla conferma

Sostituisci l'UUID di esempio con una posizione effettiva aperta prima della data di negoziazione. Invia prima la richiesta di anteprima.

````
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "record_buy",
    "arguments": {
      "asset_id": "00000000-0000-4000-8000-000000000001",
      "quantity": 10,
      "price": 125,
      "fee": 1,
      "date": "2026-06-02T10:30:00-04:00"
    }
  }
}
````

Controlla le unità, il prezzo, le commissioni, il tempo e la variazione della posizione di investimento in structuredContent.preview. Dopo l'approvazione, sostituisci CODE_FROM_PREVIEW con la conferma non scaduta di quella risposta. Mantieni identici l'ID della posizione di investimento e tutti gli argomenti commerciali.

````
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "record_buy",
    "arguments": {
      "asset_id": "00000000-0000-4000-8000-000000000001",
      "quantity": 10,
      "price": 125,
      "fee": 1,
      "date": "2026-06-02T10:30:00-04:00",
      "confirmation": "CODE_FROM_PREVIEW"
    }
  }
}
````

In caso di successo, controlla lo stato e change_id, quindi chiama list_transactions con lo stesso asset_id. Per l'immissione in batch gli stessi due passaggi si applicano all'intero array di articoli, compreso il relativo ordine.

## Codici valuta supportati

AED · AFN · ALL · AMD · AOA · ARS · AUD · AZN · BAM · BBD · BDT · BHD · BMD · BND · BOB · BRL · BSD · BTN · BWP · BYN · BZD · CAD · CDF · CHF · CLP · CNY · COP · CRC · CVE · CZK · DKK · DOP · DZD · EGP · EUR · FJD · GBP · GEL · GHS · GMD · GTQ · GYD · HKD · HNL · HUF · IDR · ILS · INR · IQD · ISK · JMD · JOD · JPY · KES · KGS · KHR · KRW · KWD · KYD · KZT · LAK · LBP · LKR · LRD · LYD · MAD · MDL · MGA · MKD · MMK · MNT · MOP · MRU · MUR · MVR · MWK · MXN · MYR · MZN · NAD · NGN · NIO · NOK · NPR · NZD · OMR · PAB · PEN · PGK · PHP · PKR · PLN · PYG · QAR · RON · RSD · RUB · RWF · SAR · SBD · SCR · SEK · SGD · SLE · SRD · STN · SZL · THB · TJS · TMT · TND · TOP · TRY · TTD · TWD · TZS · UAH · UGX · USD · UYU · UZS · VES · VND · VUV · XAF · XCD · XOF · YER · ZAR · ZMW · ZWG

## Guide correlate

- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Registrare insieme le operazioni di un estratto conto](https://worthtrail.app/it/guides/bulk-investment-transactions/)
- [Cronologia delle versioni per il portafoglio e MCP](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
