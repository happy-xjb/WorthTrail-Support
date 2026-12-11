[HTML](https://worthtrail.app/it/guides/multi-account-portfolio/)

# Seguire posizioni, liquidità e debiti su più conti

Puoi monitorare insieme diversi broker, una piattaforma di fondi, depositi e un mutuo senza collegare nessuno di questi conti. I tag dell'account preservano l'appartenenza di ciascuna posizione. Le quotazioni di mercato e i tassi FX valutano le posizioni di investimento registrate.

## Configura una visualizzazione dell'account

- Crea un gruppo di tag per i conti e un tag per ciascuna piattaforma di intermediazione, banca o fondo. Registrare ogni saldo di partecipazione e regolamento una volta. Aggiungi le passività separatamente.
- Contrassegna posizioni e contanti con il conto corrispondente. Se lo stesso ETF viene mantenuto presso due broker con costi diversi, mantieni due posizioni contrassegnate. In MCP, controlla le corrispondenze esistenti prima di scegliere di consentire un simbolo duplicato.
- Scegli la valuta dei tuoi rapporti. Esamina attività e passività nella panoramica, quindi confronta i gruppi di conti. I trasferimenti tra i tuoi conti di cassa monitorati possono essere registrati come un trasferimento collegato.

## Esempio con due broker

Posiziona un fondo USD ETF e il suo saldo USD sotto il Broker A. Tagga un fondo CNY e la sua liquidità sotto il Broker B. Il portafoglio valuta entrambi nella tua valuta di base. Aggiungi il tuo deposito e il prestito in sospeso per visualizzare il patrimonio netto della famiglia. Utilizza `list_tags` e `get_allocation` con il gruppo di tag del conto per leggere le attività, le passività e il valore netto di ciascun gruppo.

## Domande frequenti

### Le nuove operazioni del mio broker verranno visualizzate automaticamente?

Registra o importa le transazioni. Gli aggiornamenti automatici dei prezzi modificano le valutazioni. La sincronizzazione privata iCloud opzionale trasporta i tuoi dati WorthTrail su tutti i tuoi dispositivi.

### Esiste uno strumento separato per la connessione del conto di intermediazione?

Utilizza i tag dei conti e gli ID delle partecipazioni e dei conti in contanti. MCP può elencarli e la loro assegnazione. Non accede ai broker.

Verificato con WorthTrail 1.4.69 per iOS/iPadOS 17+ e macOS 14+.

## Guide correlate

- [Capire come cambiano le posizioni e il rendimento](https://worthtrail.app/it/guides/investment-performance/)
- [Tenere un registro degli investimenti senza collegare la banca](https://worthtrail.app/it/guides/no-bank-login-net-worth-tracker/)
- [Registrare operazioni su azioni e fondi con un assistente IA](https://worthtrail.app/it/guides/ai-investment-tracker/)
- [Portafoglio, rendimento e istantanee](https://worthtrail.app/it/mcp/tools/portfolio/)

[Scarica su App Store](https://apps.apple.com/app/id6777620163)

Aggiornato il 2026-12-11
