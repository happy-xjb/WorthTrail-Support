[HTML](https://worthtrail.app/it/guides/ai-investment-tracker/)

# Registra operazioni su azioni e fondi con un assistente IA

Racconta a un assistente collegato cosa hai acquistato o venduto. WorthTrail calcola l’effetto sul tuo diario di investimento e restituisce un’anteprima. Decidi tu se registrarla. La posizione risultante compare accanto a conti in contanti, depositi a termine e debiti nel patrimonio netto.

## Parti dalla contabile dell’operazione

Per un acquisto azionario ti servono la posizione, la data dell’operazione e il numero di azioni. Includi prezzo di esecuzione e commissione per tracciare il costo di carico. Per un fondo comune, usa le quote confermate e il NAV di esecuzione riportati sulla conferma. Il solo addebito bancario può già includere commissioni o riferirsi a un ordine ancora in attesa di assegnazione.

## Da una frase a un’operazione registrata

- Attiva Accesso agenti in WorthTrail e collega il tuo client. Chiedigli di elencare le posizioni e verifica simbolo, valuta ed etichetta conto. Se si tratta di una nuova posizione, creane prima la posizione iniziale.
- Per una posizione esistente in USD, prova: «Registra il mio acquisto del 2 giugno di 10 azioni a 125 $, con 1 $ di commissione. Mostrami prima l’anteprima.» L’agente chiama `record_buy` con ID della posizione, quantità, prezzo, commissione e data. Un conto in contanti collegato deve essere in USD.
- Controlla l’incremento di 10 azioni e la commissione. Con azioni ordinarie e regolamento collegato, l’uscita di cassa è di 1.251 $. Approva nella conversazione: il client ripeterà la chiamata con il codice di conferma. Verifica la registrazione con `list_transactions`.

## Sottoscrizione e rimborso di un fondo

Per un fondo esistente in CNY, «Sottoscrivi 800 quote confermate a NAV 1,25 con 2 ¥ di commissione» corrisponde a `record_buy`. «Rimborsa 300 quote a NAV 1,30, commissione 1 ¥» corrisponde a `record_sell`. Indica le date effettive di esecuzione. Puoi esaminarle separatamente o richiedere un’unica anteprima in blocco. Per vendere occorrono quote sufficienti alla data dell’operazione.

## Domande frequenti

### Il mio assistente può leggere uno screenshot?

Dipende dal client e dal formato del file. Chiedigli di estrarre una tabella bozza e segnalare i campi poco leggibili. WorthTrail MCP riceve parametri strutturati; per creare posizioni direttamente da screenshot, l’app offre il proprio importatore locale su dispositivo.

### Viene inviato un ordine reale a mercato?

No. La modifica aggiorna esclusivamente il tuo registro personale. Le quotazioni si aggiornano in modo indipendente. Accesso al broker e inoltro ordini non fanno parte di questo flusso.

I lotti nativi di transazioni sono arrivati su Mac nella versione 1.4.64; le sessioni LAN su iPhone e iPad nella 1.4.65. Regole verificate con 1.4.69.

## Guide correlate

- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Registra un estratto di operazioni storiche in un unico lotto verificato](https://worthtrail.app/it/guides/bulk-investment-transactions/)
- [Capisci cosa ha fatto cambiare le tue posizioni e i tuoi rendimenti](https://worthtrail.app/it/guides/investment-performance/)
- [Operazioni di investimento e conti in contanti](https://worthtrail.app/it/mcp/tools/transactions/)
- [Cronologia versioni](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
