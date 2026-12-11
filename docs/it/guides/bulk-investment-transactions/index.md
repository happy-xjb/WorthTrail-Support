[HTML](https://worthtrail.app/it/guides/bulk-investment-transactions/)

# Registrare insieme le operazioni di un estratto conto

Un assistente può leggere una dichiarazione che condividi, preparare righe e chiamare lo strumento batch nativo di WorthTrail. Un'approvazione copre 1–100 righe. Utilizza CSV e gli importatori di screenshot sul dispositivo quando hai un elenco delle partecipazioni attuali.

## Scegli il giusto punto di partenza

Una partecipazione CSV o uno screenshot ti fornisce posizioni, quantità e costi in un determinato momento. Utilizzare Importazione multipla per mappare le colonne o rivedere le partecipazioni riconosciute a livello locale. Una conferma dell'operazione o un estratto conto del broker ha eseguito operazioni con date e movimenti di cassa. Fornisci quel file a un'applicazione client in grado di leggerlo e chiedi una tabella datata. WorthTrail MCP accetta oggetti di transazione. Non ha argomenti di caricamento del file di istruzioni.

## Ricostruisci il registro in ordine di data

- Inizia con le partecipazioni iniziali e il contante effettivamente detenuto prima della prima riga. Abbina valute e tag dell'account. Controlla la cronologia esistente per le righe già inserite. Un’istantanea delle partecipazioni attuali più gli stessi acquisti storici conterebbero due volte le unità.
- Ordina l'applicazione del cliente in base all'orario di negoziazione e mostra unità, prezzo di esecuzione, commissioni, valuta e conto di regolamento. Tieni da parte le linee non riconosciute. Ometti una riga separata della commissione se la stessa commissione è già presente su un'operazione.
- Invia fino a 100 righe a `record_batch_transactions`. Comprende `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` e `cash_transfer`. I dividendi utilizzano dividendi separati o strumenti di riconciliazione.
- Confronta l'anteprima con l'estratto conto, approva l'intero lotto e verifica le giacenze e le chiusure di cassa. Più di 100 righe necessitano di più approvazioni. Utilizzare batch successivi più piccoli se una riga dipende da una modifica precedente che deve ancora essere registrata.

## Esempio lavorato

Una dichiarazione elenca un acquisto di cinque unità ETF a $ 80, una commissione di custodia separata di $ 2 e $ 4 di interessi in contanti. Su un conto di deposito esistente e corrispondente in contanti, questi diventano un acquisto regolato per $ 400, una commissione in contanti e interessi in contanti. La variazione monetaria prevista è −$398. L'applicazione client invia le righe nell'ordine selezionato.

## Errori e tentativi sicuri

Un'anteprima rifiutata identifica gli indici di riga e non restituisce alcun codice. Correggere le righe e visualizzare di nuovo l'anteprima. In caso di errore di commit, il gestore batch ripristina lo stato precedente del portfolio. Un batch accettato ha un ID di modifica per l'annullamento. Un timeout può nascondere un commit riuscito. Controlla le modifiche dell'agente e la cronologia delle transazioni prima di inviare nuovamente. Questo strumento non offre chiavi duplicate generali o garanzie di durata in caso di arresto anomalo tra lotti separati.

## Domande frequenti

### Posso inserire operazioni di diversi anni fa?

Sì, entro le regole sulla data del registro. Una transazione non può precedere la data di apertura della posizione di investimento. Ricostruire la posizione di apertura, controllare le date e riconciliare ciascun periodo dell'estratto conto prima di procedere.

### Una conferma copre l'intero file?

Copre esattamente un batch inviato con gli stessi argomenti. Un file può richiedere diversi batch o altri strumenti, ciascuno con la propria anteprima.

I batch di transazioni native sono arrivati su Mac in 1.4.64. Le sessioni LAN iPhone e iPad sono arrivate in 1.4.65. Regole controllate rispetto a 1.4.69.

## Guide correlate

- [Registrare operazioni su azioni e fondi con un assistente IA](https://worthtrail.app/it/guides/ai-investment-tracker/)
- [Operazioni di investimento e movimenti di liquidità](https://worthtrail.app/it/mcp/tools/transactions/)
- [Dividendi e riconciliazione degli estratti conto](https://worthtrail.app/it/mcp/tools/income/)
- [Consultare il portafoglio e registrare operazioni con Claude Code](https://worthtrail.app/it/guides/claude-mcp-net-worth-tracker/)
- [Registrare operazioni su azioni e fondi con Codex](https://worthtrail.app/it/guides/codex-investment-tracking/)
- [Cronologia delle versioni per il portafoglio e MCP](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
