[HTML](https://worthtrail.app/it/guides/investment-performance/)

# Capisci cosa ha fatto cambiare le tue posizioni e i tuoi rendimenti

WorthTrail mostra cosa possiedi oggi e come ha reso nel tempo. Costo iniziale e operazioni con prezzo alimentano l’analisi del costo di carico; dati giornalieri e flussi di capitale sostengono il Calendario P&L e la curva di rendimento.

## Leggere una vendita rispetto alla posizione residua

Parti da 10 azioni con un costo registrato di 100 $ ciascuna. Vendine quattro a 110 $ l’una con 2 $ di commissione di vendita. Senza altri aggiustamenti, la plusvalenza realizzata è di 38 $. Restano sei azioni: a una quotazione di 110 $, il loro guadagno non realizzato è di 60 $. Le variazioni di prezzo successive incideranno solo sulle sei azioni ancora aperte.

## Dove trovare i numeri

- Inserisci quantità e costo iniziali, poi registra acquisti e vendite con prezzi e commissioni reali. Una vendita con la sola quantità non consente di calcolare una plusvalenza realizzata.
- Apri Rendimento per consultare dettaglio dei costi, Calendario P&L o curva di periodo. Verifica che intervallo temporale e ambito coincidano con la tua domanda.
- Tramite MCP richiedi `get_cost_basis` per le posizioni con costo di carico e i risultati chiusi, oppure `get_daily_earnings` per il P&L giornaliero. Usa `get_performance` con `range: 1M` per la vista mensile.

## Distinguere il rendimento dai nuovi versamenti

Un versamento fa salire il saldo del conto, ma il calcolo del rendimento depura i flussi di capitale. Una variazione del patrimonio netto può includere anche debiti e oscillazioni dei cambi. Controlla sempre valuta base, storico dei prezzi e periodo di riferimento quando riconcili i dati.

## Domande frequenti

### Perché manca un dato di guadagno?

Le posizioni senza costo di carico registrato hanno comunque un valore di mercato, ma il report dei costi include solo le posizioni con costo. Inoltre, una variazione di periodo può non essere disponibile se lo storico è insufficiente.

Verificato con WorthTrail 1.4.69 per iOS/iPadOS 17+ e macOS 14+.

## Guide correlate

- [Tieni d’occhio le posizioni presso più broker insieme a liquidità e debiti](https://worthtrail.app/it/guides/multi-account-portfolio/)
- [Registra operazioni su azioni e fondi con un assistente IA](https://worthtrail.app/it/guides/ai-investment-tracker/)
- [Portafoglio, rendimento e snapshot](https://worthtrail.app/it/mcp/tools/portfolio/)
- [Cronologia versioni](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
