[HTML](https://worthtrail.app/it/guides/investment-performance/)

# Capire come cambiano le posizioni e il rendimento

WorthTrail mostra ciò che possiedi oggi e come si è comportato nel tempo. I costi di apertura e le operazioni prezzate supportano il reporting basato sui costi. Le registrazioni giornaliere e i flussi di cassa supportano il calendario degli utili e la curva delle prestazioni.

## Leggi una vendita rispetto alla partecipazione rimanente

Inizia con 10 azioni al costo registrato di $100 ciascuna. Vendine quattro per $110 ciascuno con una commissione di vendita di $2. Senza altri aggiustamenti, il guadagno realizzato è $ 38. Rimangono sei azioni. Ad una quotazione di $110 il loro guadagno non realizzato è $60. Le successive modifiche alle quotazioni influiscono sulle sei azioni aperte.

## Trova le cifre

- Inserisci le unità di apertura e il costo, quindi registra gli acquisti e le vendite con i prezzi e le commissioni effettivi. Una vendita di sola quantità non può stabilire un guadagno realizzato.
- Apri Prestazioni per rivedere la ripartizione dei costi, il calendario o la curva del periodo. Verifica che l'intervallo di date e l'ambito corrispondano alla domanda.
- Attraverso MCP chiedi `get_cost_basis` per partecipazioni costate e risultati chiusi, o `get_daily_earnings` per calendario P&L. Utilizza `get_performance` con `range: 1M` per una visualizzazione mensile.

## Separare il rendimento dell'investimento dal denaro aggiunto

Un deposito aumenta il saldo del conto. Il calcolo degli utili si adegua ai flussi di capitale. Una variazione del patrimonio netto può includere anche passività e movimenti dei tassi di cambio. Controlla la valuta di base, la cronologia dei prezzi e il periodo di riferimento durante la riconciliazione delle cifre.

## Domande frequenti

### Perché manca un guadagno?

Le partecipazioni senza costo registrato possono comunque avere un valore di mercato. Il report sui costi identifica le posizioni con costo. Una modifica del periodo può non essere disponibile quando la cronologia non è sufficiente.

Verificato con WorthTrail 1.4.69 per iOS/iPadOS 17+ e macOS 14+.

## Guide correlate

- [Seguire posizioni, liquidità e debiti su più conti](https://worthtrail.app/it/guides/multi-account-portfolio/)
- [Registrare operazioni su azioni e fondi con un assistente IA](https://worthtrail.app/it/guides/ai-investment-tracker/)
- [Portafoglio, rendimento e istantanee](https://worthtrail.app/it/mcp/tools/portfolio/)
- [Cronologia delle versioni per il portafoglio e MCP](https://worthtrail.app/it/changelog/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
