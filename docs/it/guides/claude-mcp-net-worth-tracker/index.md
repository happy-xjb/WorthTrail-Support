[HTML](https://worthtrail.app/it/guides/claude-mcp-net-worth-tracker/)

# Consultare il portafoglio e registrare operazioni con Claude Code

Usa Claude Code sul computer che può raggiungere WorthTrail. Inizia con una lettura del tipo “Quali sono le mie attività e passività totali?” Abilita la registrazione quando desideri Claude redigere e applicare le voci del libro mastro.

## Connettiti dal terminale

- Su Mac, apri Accesso agenti. Su iPhone o iPad, avvia la sessione, consenti l'accesso alla rete locale e rimani sullo schermo Accesso agenti su Wi-Fi attendibile o Hotspot personale.
- Sul computer utilizza l'URL e il token visualizzati da WorthTrail. Per la porta Mac predefinita, il comando seguente registra un server con ambito utente. Sostituisci l'URL visualizzato del telefono con una sessione LAN.
- In Claude Code apri `/mcp` per ispezionare la connessione. Richiedi `get_net_worth` e `list_positions` prima di abilitare le scritture.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Dalla prima lettura a una voce confermata

Prova "Quale dei miei fondi ha un costo registrato?" Quindi abilita Consenti agli agenti di registrare modifiche e chiedi "Anteprima di un acquisto di 12 unità in più in questa azienda a 8.50 nella propria valuta". Controlla la posizione dell'investimento, la data di esecuzione, il prezzo e il conto liquidità. Dopo l'approvazione, Claude invia gli stessi argomenti con il codice. Richiedi l'elenco delle transazioni della posizione di investimento per verificare il risultato.

## Claude Connettori desktop e remoti

Il comando del terminale configura Claude Code. I connettori personalizzati remoti di Anthropic si connettono dal suo cloud, anche quando aggiunti nella chat del desktop. Un endpoint HTTP locale del dispositivo richiede un runtime client con una route locale. Controlla su quale superficie Claude è in esecuzione la connessione al server prima di utilizzare una ricetta di configurazione. [Claude Code MCP documentazione](https://code.claude.com/docs/en/mcp) · [Requisiti del connettore antropico](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Domande frequenti

### Il mio telefono mostra un indirizzo ma Claude non riesce a connettersi. Cosa devo controllare?

Utilizza l'indirizzo LAN e la porta visualizzati, mantieni lo schermo aperto e utilizza il token corrente. Su un computer, 127.0.0.1 punta al computer stesso.

I batch di transazioni native sono arrivati su Mac in 1.4.64. Le sessioni LAN iPhone e iPad sono arrivate in 1.4.65. Regole controllate rispetto a 1.4.69.

## Guide correlate

- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Registrare insieme le operazioni di un estratto conto](https://worthtrail.app/it/guides/bulk-investment-transactions/)
- [Registrare operazioni su azioni e fondi con Codex](https://worthtrail.app/it/guides/codex-investment-tracking/)
- [Operazioni di investimento e movimenti di liquidità](https://worthtrail.app/it/mcp/tools/transactions/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
