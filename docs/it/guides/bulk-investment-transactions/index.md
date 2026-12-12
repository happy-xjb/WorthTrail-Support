[HTML](https://worthtrail.app/it/guides/bulk-investment-transactions/)

# Registra un estratto di operazioni storiche in un unico lotto verificato

Un assistente può leggere un estratto conto che condividi, preparare le righe e chiamare lo strumento nativo di inserimento in blocco di WorthTrail. Una sola approvazione copre da 1 a 100 righe. Usa l’importazione CSV o da screenshot su dispositivo quando parti semplicemente da un elenco delle posizioni attuali.

## Scegli il punto di partenza giusto

Un CSV o uno screenshot del portafoglio mostra posizioni, quantità e costi a una data precisa. Usa Importazione in blocco per associare le colonne o verificare le posizioni riconosciute in locale. Una contabile o un estratto conto del broker contiene invece eseguiti datati e movimenti di liquidità. Consegna quel file a un client in grado di leggerlo e chiedi una tabella ordinata per data. WorthTrail MCP accetta oggetti transazione e non prevede l’upload diretto di file di estratto conto.

## Ricostruisci il registro in ordine cronologico

- Parti dalle posizioni iniziali e dalla liquidità effettivamente detenuta prima della prima riga. Allinea valute ed etichette conto e controlla lo storico esistente per evitare di registrare righe già presenti. Uno snapshot attuale sommato agli stessi acquisti storici duplicherebbe le quote.
- Fai ordinare al client per data e ora dell’operazione mostrando quantità, prezzo eseguito, commissioni, valuta e conto in contanti di regolamento. Metti da parte le righe non riconosciute ed evita una riga di commissione separata se la stessa spesa è già inclusa nell’operazione.
- Invia fino a 100 righe a `record_batch_transactions`, che supporta `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` e `cash_transfer`. I dividendi usano gli strumenti dedicati ai dividendi o alla riconciliazione.
- Confronta l’anteprima con l’estratto conto, approva l’intero lotto e verifica posizioni e saldo finale di cassa. Oltre 100 righe richiedono più approvazioni. Usa lotti successivi più piccoli se una riga dipende da una modifica precedente non ancora registrata.

## Esempio pratico

Un estratto riporta l’acquisto di cinque quote ETF a 80 $, una commissione di custodia separata di 2 $ e 4 $ di interessi attivi. Su una posizione esistente e il relativo conto in contanti diventano un acquisto regolato per 400 $, una commissione in contanti e interessi attivi. La variazione attesa di liquidità è −398 $. Il client invia le righe nell’ordine che hai verificato.

## Errori e nuovi tentativi in sicurezza

Un’anteprima respinta indica gli indici delle righe non valide e non restituisce alcun codice. Correggi le righe e richiedi una nuova anteprima. In caso di errore durante il salvataggio, il gestore del lotto ripristina lo stato precedente del portafoglio. Un lotto accettato ottiene un unico ID di modifica per l’annullamento completo. Poiché un timeout può nascondere un salvataggio riuscito, controlla sempre le modifiche degli agenti e lo storico delle transazioni prima di inviare di nuovo. Questo strumento non offre una chiave generale anti-duplicato né garanzie di persistenza in caso di arresto anomalo tra lotti separati.

## Domande frequenti

### Posso inserire operazioni di diversi anni fa?

Sì, nel rispetto delle regole sulle date del registro. Un’operazione non può precedere la data di apertura della posizione. Ricostruisci la posizione iniziale, verifica le date e riconcilia ogni periodo dell’estratto prima di proseguire.

### Una sola conferma copre l’intero file?

Copre esattamente un lotto inviato con parametri identici. Un file esteso può richiedere più lotti o altri strumenti, ciascuno con la propria anteprima.

I lotti nativi di transazioni sono arrivati su Mac nella versione 1.4.64; le sessioni LAN su iPhone e iPad nella 1.4.65. Regole verificate con 1.4.69.

## Guide correlate

- [Registra operazioni su azioni e fondi con un assistente IA](https://worthtrail.app/it/guides/ai-investment-tracker/)
- [Operazioni di investimento e conti in contanti](https://worthtrail.app/it/mcp/tools/transactions/)
- [Dividendi e riconciliazione estratti conto](https://worthtrail.app/it/mcp/tools/income/)
- [Usa Claude Code per leggere il portafoglio e registrare un’operazione](https://worthtrail.app/it/guides/claude-mcp-net-worth-tracker/)
- [Registra operazioni su azioni e fondi con Codex](https://worthtrail.app/it/guides/codex-investment-tracking/)
- [Cronologia versioni](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
