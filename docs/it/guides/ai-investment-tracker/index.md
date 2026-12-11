[HTML](https://worthtrail.app/it/guides/ai-investment-tracker/)

# Registrare operazioni su azioni e fondi con un assistente IA

Racconta a un assistente connesso cosa hai comprato o venduto. WorthTrail trova l'effetto sul tuo diario degli investimenti e restituisce un'anteprima. Decidi tu se registrarlo. La partecipazione risultante si affianca alla liquidità, ai depositi e ai debiti nel patrimonio netto.

## Inizia con la conferma dell'operazione

Per un acquisto di azioni sono necessari la posizione di investimento, la data di negoziazione e il numero di azioni. Includi il prezzo di riempimento e la commissione per tenere traccia dei costi. Per un fondo comune, utilizzare le quote confermate e la negoziazione NAV sulla conferma. Un importo addebitato esclusivamente alla tua banca può includere una commissione o coprire un ordine ancora in attesa di assegnazione.

## Dalla sentenza allo scambio registrato

- Abilita Accesso agenti in WorthTrail e connetti il tuo client. Chiedigli di elencare le posizioni. Abbina il simbolo, la valuta e il tag dell'account. Se si tratta di una nuova partecipazione, stabilisci prima la sua posizione di apertura.
- Per una posizione USD esistente, prova "Registra il mio acquisto di 2 di giugno di 10 azioni a $ 125, con una commissione di $ 1. Mostrami prima l'anteprima. " L'agente utilizza `record_buy` con l'ID della tua azienda, la quantità, il prezzo, la commissione e la data. Un conto in contanti collegato deve essere in USD.
- Controlla l'aumento della quota di 10 e la commissione. Con le azioni ordinarie e il regolamento collegato, il deflusso di cassa è di $ 1,251. Approva nella conversazione. L'applicazione client ripete la chiamata con il codice di conferma. Controlla la voce con `list_transactions`.

## Acquisto di quote di fondi e riscatto

Per un fondo esistente da CNY, “Sottoscrivi per 800 unità confermate a NAV 1.25, con una commissione di ¥2” corrisponde a `record_buy`. "Riscatta 300 unità a NAV 1.30, tariffa ¥1" mappata su `record_sell`. Fornire le date di esecuzione effettive. Esaminateli separatamente o richiedete un'anteprima batch. La vendita richiede unità sufficienti alla data di negoziazione.

## Domande frequenti

### Il mio assistente può leggere uno screenshot?

Dipende dall'applicazione client e dal formato del file. Chiedigli di estrarre una bozza di tabella e contrassegnare i campi illeggibili. WorthTrail MCP riceve argomenti strutturati. L'importatore di screenshot separato sul dispositivo dell'app crea partecipazioni.

### Effettua un ordine in tempo reale?

No. La modifica aggiorna il tuo registro personale. Le quotazioni possono essere aggiornate in modo indipendente. L'accesso al broker e la connessione per l'instradamento degli ordini sono esterni a questo flusso di lavoro.

I batch di transazioni native sono arrivati su Mac in 1.4.64. Le sessioni LAN iPhone e iPad sono arrivate in 1.4.65. Regole controllate rispetto a 1.4.69.

## Guide correlate

- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Registrare insieme le operazioni di un estratto conto](https://worthtrail.app/it/guides/bulk-investment-transactions/)
- [Capire come cambiano le posizioni e il rendimento](https://worthtrail.app/it/guides/investment-performance/)
- [Operazioni di investimento e movimenti di liquidità](https://worthtrail.app/it/mcp/tools/transactions/)
- [Cronologia delle versioni per il portafoglio e MCP](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
