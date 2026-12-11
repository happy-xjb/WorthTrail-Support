[HTML](https://worthtrail.app/it/guides/codex-investment-tracking/)

# Registrare operazioni su azioni e fondi con Codex

Un client Codex locale può leggere WorthTrail su Streamable HTTP e preparare le voci delle transazioni. Utilizza un computer con accesso all'endpoint di loopback del Mac o alla sessione di rete privata attiva di iPhone o iPad.

## Configura Codex sul tuo computer

- Apri Accesso agenti in WorthTrail. Copia l'endpoint e posiziona il suo token nella variabile di ambiente `WORTHTRAIL_MCP_TOKEN` disponibile per il tuo processo Codex.
- Aggiungi quanto segue alla tua configurazione utente Codex (`~/.codex/config.toml`). Per un iPhone o iPad, usa l'indirizzo visualizzato invece di localhost. Conserva le credenziali sul tuo computer.
- Apri una sessione Codex locale e seleziona `codex mcp list`. Chiedigli di elencare le posizioni e le relative valute prima di registrare qualsiasi cosa.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Anteprima del riscatto di un fondo

Chiedi "Abbina questa dichiarazione al mio fondo sotto il Broker B. Anteprima del riscatto di 50 unità a 1.20, commissione 0.50, nella valuta del fondo". Codex fornisce l'ID corrispondente a `record_sell`. Controlla la data di esecuzione e le unità rimanenti. Con la registrazione abilitata, approva l'anteprima e chiedi a Codex di verificare la riga memorizzata.

Per un file di istruzioni locale, concedere all'applicazione client l'accesso solo al file rilevante. Richiedi una bozza di righe ambigue prima di inviare qualsiasi chiamata di scrittura. [Codex MCP configurazione](https://developers.openai.com/codex/mcp/).

## Domande frequenti

### Il collegamento di Codex gli conferisce autorità commerciale?

Può interrogare e, con la registrazione abilitata, aggiornare il tuo registro WorthTrail. Il servizio non possiede credenziali di trading di intermediazione.

### Perché una chiamata confermata è scaduta?

Controlla la sessione e il token correnti. Richiedi una nuova anteprima, rivedi nuovamente le righe e invia il nuovo codice con argomenti invariati.

I batch di transazioni native sono arrivati su Mac in 1.4.64. Le sessioni LAN iPhone e iPad sono arrivate in 1.4.65. Regole controllate rispetto a 1.4.69.

## Guide correlate

- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Registrare operazioni su azioni e fondi con un assistente IA](https://worthtrail.app/it/guides/ai-investment-tracker/)
- [Registrare insieme le operazioni di un estratto conto](https://worthtrail.app/it/guides/bulk-investment-transactions/)
- [Operazioni di investimento e movimenti di liquidità](https://worthtrail.app/it/mcp/tools/transactions/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
