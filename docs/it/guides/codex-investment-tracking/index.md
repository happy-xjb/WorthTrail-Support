[HTML](https://worthtrail.app/it/guides/codex-investment-tracking/)

# Registra operazioni su azioni e fondi con Codex

Un client Codex locale può leggere WorthTrail tramite Streamable HTTP e preparare le registrazioni delle operazioni. Usa un computer con accesso all’endpoint loopback del Mac o alla sessione di rete privata attiva su iPhone o iPad.

## Configura Codex sul tuo computer

- Apri Accesso agenti in WorthTrail. Copia l’endpoint e salva il token nella variabile d’ambiente `WORTHTRAIL_MCP_TOKEN` accessibile al processo Codex.
- Aggiungi il blocco seguente alla configurazione utente di Codex (`~/.codex/config.toml`). Per iPhone o iPad usa l’indirizzo mostrato sul dispositivo al posto di localhost. Mantieni le credenziali esclusivamente sul tuo computer.
- Avvia una sessione Codex locale e verifica `codex mcp list`. Chiedigli di elencare posizioni e valute prima di registrare qualsiasi dato.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Anteprima del rimborso di un fondo

Chiedi: «Associa questo estratto al mio fondo presso Broker B. Mostra l’anteprima del rimborso di 50 quote a 1,20, commissione 0,50, nella valuta del fondo.» Codex passa l’ID associato a `record_sell`. Verifica la data di esecuzione e le quote residue. Con la registrazione abilitata, approva l’anteprima e chiedi a Codex di controllare la riga salvata.

Per un file di estratto conto locale, concedi al client l’accesso al solo file interessato e chiedi prima una bozza delle righe ambigue prima di inviare chiamate di scrittura. [Configurazione MCP di Codex](https://developers.openai.com/codex/mcp/).

## Domande frequenti

### Collegare Codex gli conferisce poteri di trading?

Può interrogare il tuo registro WorthTrail e, con la registrazione abilitata, aggiornarlo. Il servizio non conserva alcuna credenziale del broker.

### Perché una chiamata di conferma è scaduta?

Controlla la sessione attiva e il token corrente. Richiedi una nuova anteprima, verifica di nuovo le righe e invia il nuovo codice mantenendo identici i parametri.

I lotti nativi di transazioni sono arrivati su Mac nella versione 1.4.64; le sessioni LAN su iPhone e iPad nella 1.4.65. Regole verificate con 1.4.69.

## Guide correlate

- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Registra operazioni su azioni e fondi con un assistente IA](https://worthtrail.app/it/guides/ai-investment-tracker/)
- [Registra un estratto di operazioni storiche in un unico lotto verificato](https://worthtrail.app/it/guides/bulk-investment-transactions/)
- [Operazioni di investimento e conti in contanti](https://worthtrail.app/it/mcp/tools/transactions/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
