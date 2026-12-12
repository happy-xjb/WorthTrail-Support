[HTML](https://worthtrail.app/it/guides/claude-mcp-net-worth-tracker/)

# Usa Claude Code per leggere il portafoglio e registrare un’operazione

Esegui Claude Code sul Mac su cui gira WorthTrail, oppure su un PC Windows o Mac collegato allo stesso Wi-Fi fidato o Hotspot personale del tuo iPhone o iPad. Mantieni WorthTrail in primo piano durante la sessione mobile. Inizia con una lettura come «A quanto ammontano i miei asset totali e i miei debiti?» e abilita la registrazione solo quando vuoi che Claude Code prepari e applichi movimenti.

## Collegamento dal terminale

- Su Mac apri Accesso agenti. Su iPhone o iPad avvia la sessione, consenti l’accesso alla Rete locale e resta sulla schermata Accesso agenti su un Wi-Fi fidato o Hotspot personale.
- Sul computer usa URL e token mostrati da WorthTrail. Per la porta predefinita del Mac, il comando seguente registra un server a livello utente. Sostituisci l’URL con quello mostrato dal telefono per una sessione LAN.
- In Claude Code apri `/mcp` per verificare la connessione. Richiedi prima `get_net_worth` e `list_positions` prima di abilitare la scrittura.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Dalla prima lettura a una registrazione confermata

Prova: «Quali dei miei fondi hanno un costo di carico registrato?» Poi attiva «Consenti agli agenti di registrare modifiche» e chiedi: «Mostra l’anteprima dell’acquisto di altre 12 quote su questa posizione a 8,50 nella sua valuta.» Controlla posizione, data di esecuzione, prezzo e conto in contanti. Dopo la tua approvazione, Claude invia gli stessi parametri con il codice. Chiedi infine l’elenco delle transazioni della posizione per confermare il risultato.

## Claude Desktop e connettori remoti

Il comando da terminale configura Claude Code. I connettori personalizzati remoti di Anthropic si collegano dal cloud, anche quando vengono aggiunti nella chat Desktop. Un endpoint HTTP locale sul dispositivo richiede invece un runtime client con instradamento locale. Verifica quindi quale interfaccia di Claude gestisce la connessione al server prima di seguire una procedura. [Documentazione MCP di Claude Code](https://code.claude.com/docs/en/mcp) · [Requisiti dei connettori Anthropic](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Domande frequenti

### Il telefono mostra un indirizzo, ma Claude non riesce a connettersi. Cosa devo controllare?

Usa esattamente l’indirizzo LAN e la porta visualizzati, mantieni la schermata aperta e utilizza il token attivo. Su un computer, 127.0.0.1 punta sempre al computer stesso.

I lotti nativi di transazioni sono arrivati su Mac nella versione 1.4.64; le sessioni LAN su iPhone e iPad nella 1.4.65. Regole verificate con 1.4.69.

## Guide correlate

- [Consultare il patrimonio e registrare le operazioni](https://worthtrail.app/it/mcp/)
- [Registra un estratto di operazioni storiche in un unico lotto verificato](https://worthtrail.app/it/guides/bulk-investment-transactions/)
- [Registra operazioni su azioni e fondi con Codex](https://worthtrail.app/it/guides/codex-investment-tracking/)
- [Operazioni di investimento e conti in contanti](https://worthtrail.app/it/mcp/tools/transactions/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
