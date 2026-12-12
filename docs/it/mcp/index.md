[HTML](https://worthtrail.app/it/mcp/)

Model Context Protocol · iPhone, iPad e Mac · Solo locale

# Consultare il patrimonio e registrare le operazioni

Con il permesso di scrittura, l’assistente può registrare acquisti e vendite di azioni e quote di fondi. Controlla l’anteprima di un massimo di 100 movimenti e conferma il lotto. I documenti vengono letti dal client IA scelto. WorthTrail su iPhone, iPad e Mac include un server locale MCP (Model Context Protocol) via Streamable HTTP. Collega Claude Code Codex o qualsiasi client compatibile: localmente su Mac oppure da un computer Windows o Mac verso WorthTrail su iPhone/iPad tramite Wi-Fi privato o hotspot personale.
[Scarica WorthTrail](https://apps.apple.com/app/id6777620163) [Leggi le FAQ](https://worthtrail.app/it/faq/)

## Cosa corre dove?

L'applicazione client interpreta le tue parole e, se supporta il formato, estrae righe da screenshot o file. MCP riceve numeri strutturati, date e ID di partecipazione. Il Mac accetta connessioni di loopback. Un computer vicino può raggiungere iPhone o iPad (1.4.65+) su Wi-Fi affidabile o hotspot personale mentre lo schermo Accesso agenti è aperto. Claude Code e locale Codex supportano HTTP con un token Bearer. I connettori remoti Claude ospitati sul cloud non possono raggiungere direttamente questo endpoint privato.

Il registro viene archiviato sul tuo dispositivo con la sincronizzazione privata opzionale iCloud. Il tuo cliente può passare i risultati al suo fornitore di modelli. Il piano gratuito include MCP per un massimo di dieci attività, conti di cassa e passività combinati. Richiede iOS/iPadOS 17+ o macOS 14+. [Sfoglia il riferimento dello strumento](https://worthtrail.app/it/mcp/tools/).

## Dalla conferma dell'operazione al record della transazione

- Acquisto di azioni: "Il 2 giugno ho acquistato altre 10 azioni a $125 con una commissione di $1." Utilizzare `list_positions` per abbinare la posizione di investimento e qualsiasi conto di regolamento nella stessa valuta, quindi `record_buy`.
- Negoziazione dei fondi: “Sottoscrivi 800 quote a NAV 1.25” e “Riscatta 300 quote a NAV 1.30”. Fornisci le unità, le date, le commissioni e la valuta confermate. Per un'azienda esistente, queste mappano su `record_buy` e `record_sell`.
- Diverse operazioni o un vecchio estratto conto: chiedi a un cliente capace di estrarre una tabella datata dei riempimenti e dei movimenti di cassa. Confronta con le voci esistenti, ordina per orario di scambio e invia le righe supportate a `record_batch_transactions`.
- Leggi l'anteprima. Dopo la tua approvazione, l'applicazione client ripete la stessa chiamata con il codice monouso. Controlla il registro con `list_history`, costi e guadagni con `get_cost_basis` e totale attività e patrimonio netto con `get_net_worth`.

## Specifiche di connessione

| Proprietà | Valore |
| --- | --- |
| Trasporto | Streamable HTTP — Mac: solo loopback `127.0.0.1`; iPhone / iPad: sessione LAN (solo Wi-Fi privato o hotspot personale) |
| Endpoint predefinito | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<ip-locale>:47821/mcp` (porta configurabile, 1024–65535) |
| Autenticazione | `Authorization: Bearer <token>` (salvato nel Portachiavi Apple; rigenerabile in qualsiasi momento) |
| Disponibilità | Mac: attivo mentre WorthTrail è aperto e «Accesso agenti» è attivo · iPhone / iPad: sessione attiva in primo piano (si interrompe automaticamente in background o al blocco) |
| Prezzo | Incluso nel piano gratuito (nessun paywall per MCP; resta il limite di 10 voci per aggiungere nuovi asset) |

## Come connettersi

Apri WorthTrail → Impostazioni → Accesso agenti su Mac, iPhone o iPad, attiva l’accesso e copia il prompt di configurazione (o invialo al computer). Su Mac usa `http://127.0.0.1:47821/mcp`; collegandoti da Windows o Mac a iPhone/iPad sostituisci `127.0.0.1` con l’IP locale mostrato in Impostazioni (su Windows: `%USERPROFILE%\.claude.json` o `%USERPROFILE%\.codex\config.toml`). Per Codex, imposta il token nella variabile d’ambiente `WORTHTRAIL_MCP_TOKEN`.

### Claude Desktop

Installa Node.js in modo che Claude Desktop possa eseguire `npx`. Unisci la voce `worthtrail` in `mcpServers` nel file `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) o `%APPDATA%\Claude\claude_desktop_config.json` (Windows), quindi riavvia Claude Desktop. Questo esempio usa il bridge locale di terze parti `mcp-remote`. Il connettore cloud personalizzato non può raggiungere questo indirizzo locale.

````
{
  "mcpServers": {
    "worthtrail": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote@0.18.1",
        "http://127.0.0.1:47821/mcp",
        "--transport",
        "http-only",
        "--allow-http",
        "--header",
        "Authorization:Bearer YOUR_KEYCHAIN_TOKEN"
      ]
    }
  }
}
````

### Claude Code

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp \
  --header "Authorization: Bearer YOUR_KEYCHAIN_TOKEN"
````

### Codex

`~/.codex/config.toml` · `%USERPROFILE%\.codex\config.toml`

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
http_headers = { Authorization = "Bearer YOUR_KEYCHAIN_TOKEN" }
````

## Cosa possono interrogare e fare gli agenti IA

### Strumenti di lettura (attivi con Accesso agenti)

- Patrimonio netto attuale, totale asset, passività, costo di carico e variazione giornaliera (`get_net_worth`)
- Posizioni aperte per categoria o valuta: azioni, ETF, cripto, opzioni, depositi e asset manuali (`list_positions`, `list_liabilities`)
- Snapshot storici e dettaglio giornaliero delle posizioni (`get_snapshots`, `get_snapshot_detail`)
- Prestazioni nel periodo, curve di rendimento ponderato e profitti giornalieri per titolo (`get_performance`, `get_daily_earnings`)
- Dividendi, piani ricorrenti, storico operazioni e proiezioni FIRE

### Strumenti di scrittura (interruttore separato)

- Disattivati di default: abilitare la lettura non abilita mai automaticamente la scrittura.
- Conferma in due passaggi: la prima chiamata restituisce un’anteprima leggibile e un codice temporaneo. La modifica viene applicata solo quando approvi e l’agente invia la seconda chiamata con quel codice.
- Supporta operazioni, rettifiche di posizione, asset, passività, piani e annullamento, con registro delle modifiche in Impostazioni.
- `record_batch_transactions` · 1–100. [Guida agli strumenti MCP](https://worthtrail.app/it/mcp/tools/transactions/#record_batch_transactions).

## Esempi di domande

- «Qual è il mio patrimonio netto attuale in EUR e quanto è variato il portafoglio questo mese?»
- «Quali posizioni hanno contribuito di più al mio P&L negli ultimi 90 giorni?»
- «A quanto ammontano i dividendi e gli interessi annuali stimati e quale quota delle mie spese FIRE coprono?»
- «Mostrami l’anteprima per aggiungere 10 azioni AAPL a 225 $ oggi e attendi la mia conferma prima di registrarla.»

## Modello di sicurezza

Quattro misure di sicurezza
| Disattivato per impostazione predefinita | Attiva l'accesso Agent in WorthTrail prima che un client possa connettersi. |
| Token Bearer nel Portachiavi | Il client deve inviare il token mostrato in WorthTrail. Puoi reimpostarlo nelle Impostazioni. |
| Sola lettura per impostazione predefinita | Abilita separatamente la registrazione prima che il client possa proporre modifiche. |
| Anteprima e codice di conferma | Esamina la modifica proposta. Dopo la tua approvazione, il client invia la stessa richiesta con il codice monouso. |

- Confine di rete locale: su Mac ascolta solo su `127.0.0.1`. Su iPhone e iPad accetta solo client di rete locale privata con controlli rigorosi di `Host` e `Origin` e si arresta automaticamente cambiando app o bloccando lo schermo (usa solo su Wi-Fi privato fidato o hotspot personale).
- Rispetta il blocco app: le richieste vengono bloccate se WorthTrail è bloccato.
- Difesa da prompt injection: le istruzioni impongono agli agenti di trattare nomi, simboli, etichette e note solo come dati e mai come comandi.
- Revoca immediata: spegni l’interruttore, cambia porta o rigenera il token nel Portachiavi per disconnettere subito tutti i client.

## Guide correlate

- [Riferimento strumenti MCP WorthTrail](https://worthtrail.app/it/mcp/tools/)
- [Registra operazioni su azioni e fondi con un assistente IA](https://worthtrail.app/it/guides/ai-investment-tracker/)
- [Registra un estratto di operazioni storiche in un unico lotto verificato](https://worthtrail.app/it/guides/bulk-investment-transactions/)
- [Usa Claude Code per leggere il portafoglio e registrare un’operazione](https://worthtrail.app/it/guides/claude-mcp-net-worth-tracker/)
- [Registra operazioni su azioni e fondi con Codex](https://worthtrail.app/it/guides/codex-investment-tracking/)
- [Informativa sulla privacy](https://worthtrail.app/it/privacy/)
- [Cronologia versioni](https://worthtrail.app/it/changelog/)
- [Modello di sicurezza](https://worthtrail.app/it/mcp/#security)

Aggiornato il 2026-12-12
