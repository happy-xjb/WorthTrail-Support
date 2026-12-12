[HTML](https://worthtrail.app/no/mcp/)

Model Context Protocol · iPhone, iPad & Mac · Kun lokalt

# Se formuen og registrer handler

Med skrivetilgang kan assistenten registrere kjøp og salg av aksjer og fondsandeler. Se gjennom opptil 100 posteringer og godkjenn dem samlet. Den valgte KI-klienten leser bilagene. WorthTrail på iPhone, iPad og Mac har en innebygd lokal MCP-server (Model Context Protocol) over Streamable HTTP. Koble til Claude Code Codex eller en hvilken som helst kompatibel klient — lokalt på Mac eller fra en Windows-/Mac-datamaskin over privat Wi-Fi eller delt internett til WorthTrail på iPhone/iPad.
[Last ned WorthTrail](https://apps.apple.com/app/id6777620163) [Les FAQ](https://worthtrail.app/no/faq/)

## Hva går hvor?

Klientapplikasjonen tolker ordene dine og, hvis den støtter formatet, trekker ut rader fra skjermbilder eller filer. MCP mottar strukturerte tall, datoer og beholdnings-ID-er. Mac godtar loopback-tilkoblinger. En datamaskin i nærheten kan nå iPhone eller iPad (1.4.65+) på klarert Wi-Fi eller personlig hotspot mens Agenttilgang-skjermen er åpen. Claude Code og lokal Codex støtte HTTP med et Bearer-token. Nettskybaserte Claude eksterne koblinger kan ikke nå dette private endepunktet direkte.

Hovedboken er lagret på enheten din med valgfri privat iCloud-synkronisering. Kunden din kan sende resultatene til sin modellleverandør. Den gratis planen inkluderer MCP for opptil ti eiendeler, kontantkontoer og gjeld til sammen. Krever iOS/iPadOS 17+ eller macOS 14+. [Bla gjennom verktøyreferansen](https://worthtrail.app/no/mcp/tools/).

## Fra handelsbekreftelse til transaksjonspost

- Aksjekjøp: "På juni 2 kjøpte jeg 10 flere aksjer til $125 med en $1 provisjon." Bruk `list_positions` for å matche investeringsposisjonen og en eventuell oppgjørskonto i samme valuta, deretter `record_buy`.
- Fondsutveksling: «Abonner på 800 enheter på NAV 1.25» og «Løs inn 300 enheter på NAV 1.30.» Oppgi bekreftede enheter, datoer, avgifter og valuta. For en eksisterende holder disse kartene til `record_buy` og `record_sell`.
- Flere handler eller en gammel uttalelse: be en dyktig klient om å trekke ut en datert tabell over fyllinger og kontantbevegelser. Sammenlign med eksisterende oppføringer, sorter etter byttetid og send støttede rader til `record_batch_transactions`.
- Les forhåndsvisningen. Etter din godkjenning gjentar klientapplikasjonen den samme samtalen med engangskoden. Sjekk hovedboken med `list_history`, kostnader og gevinster med `get_cost_basis`, og totale eiendeler og nettoverdi med `get_net_worth`.

## Tilkoblingsspesifikasjoner

| Egenskap | Verdi |
| --- | --- |
| Transport | Streamable HTTP — Mac: kun loopback `127.0.0.1`; iPhone / iPad: LAN-økt (kun privat Wi-Fi eller delt internett) |
| Standard endepunkt | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<lokal-ip>:47821/mcp` (port kan endres, 1024–65535) |
| Autentisering | `Authorization: Bearer <token>` (lagret i Apple Nøkkelring; kan tilbakestilles når som helst) |
| Tilgjengelighet | Mac: aktiv mens WorthTrail er åpen og «Agenttilgang» er på · iPhone / iPad: aktiv forgrunnsøkt (stopper automatisk i bakgrunnen eller ved låsing) |
| Pris | Inkludert i gratisplanen (ingen betalingsmur på MCP; grensen på 10 poster gjelder nye eiendeler) |

## Slik kobler du til

Åpne WorthTrail → Innstillinger → Agenttilgang på Mac, iPhone eller iPad, slå på tilgang og kopier oppsettsprompten (eller del den til datamaskinen). Bruk `http://127.0.0.1:47821/mcp` på Mac; ved tilkobling fra Windows/Mac til iPhone eller iPad bytter du ut `127.0.0.1` med den lokale IP-adressen i Innstillinger (på Windows: `%USERPROFILE%\.claude.json` eller `%USERPROFILE%\.codex\config.toml`). Angi tokenet for Codex i miljøvariabelen `WORTHTRAIL_MCP_TOKEN`.

### Claude Desktop

Installer Node.js slik at Claude Desktop kan kjøre `npx`. Slå sammen `worthtrail` under `mcpServers` i `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) eller `%APPDATA%\Claude\claude_desktop_config.json` (Windows), og start Claude Desktop på nytt. Eksemplet bruker den lokale tredjepartsbroen `mcp-remote`. Skybaserte tilkoblinger kan ikke nå denne lokale adressen.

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

## Hva AI-agenter kan spørre om og gjøre

### Leseverktøy (aktive når Agenttilgang er på)

- Nåværende nettoformue, totale eiendeler, gjeld, kostpris og dagens endring (`get_net_worth`)
- Åpne posisjoner etter kategori eller valuta: aksjer, ETF-er, krypto, opsjoner, tidsinnskudd og manuelle eiendeler (`list_positions`, `list_liabilities`)
- Historiske øyeblikksbilder og daglig fordeling per beholdning (`get_snapshots`, `get_snapshot_detail`)
- Periodeytelse, pengevektede avkastningskurver og daglig resultat per beholdning (`get_performance`, `get_daily_earnings`)
- Utbytte, gjentakende planer, transaksjonshistorikk og FIRE-prognoser

### Skriveverktøy (egen bryter)

- Av som standard — å slå på lesetilgang aktiverer aldri skriving automatisk.
- Totrinnsbekreftelse: første kall returnerer en lesbar forhåndsvisning og en kortvarig kode. Endringen lagres først når du godkjenner og agenten sender andre kall med koden.
- Støtter handler, beholdningsjusteringer, eiendeler, gjeld, planer og angre — med innebygd endringslogg i Innstillinger.
- `record_batch_transactions` · 1–100. [Oversikt over MCP-verktøy](https://worthtrail.app/no/mcp/tools/transactions/#record_batch_transactions).

## Eksempelspørsmål

- «Hva er min nåværende nettoformue i NOK, og hvor mye har porteføljen endret seg denne måneden?»
- «Hvilke beholdninger har bidratt mest til resultatet mitt de siste 90 dagene?»
- «Hvor mye årlig utbytte og renteinntekt forventes jeg å få, og hvor stor del av FIRE-utgiftene dekker det?»
- «Lag en forhåndsvisning for kjøp av 10 AAPL-aksjer til $225 i dag og vent på min godkjenning før du lagrer.»

## Sikkerhetsmodell

Fire sikkerhetstiltak
| Av som standard | Slå på Agent Access i WorthTrail før en klient kan koble til. |
| Keychain Bearer-token | Klienten må sende tokenet som vises i WorthTrail. Du kan tilbakestille det i Innstillinger. |
| Skrivebeskyttet som standard | Tillat registrering separat før klienten kan foreslå endringer. |
| Forhåndsvisning og bekreftelseskode | Se gjennom den foreslåtte endringen. Etter godkjenning sender klienten samme forespørsel med engangskoden. |

- Lokal nettverksgrense: på Mac lyttes det kun på `127.0.0.1`. På iPhone og iPad godtas kun private LAN-klienter med streng `Host`- og `Origin`-kontroll, og serveren stopper automatisk ved appbytte eller låsing (bruk kun på betrodd privat Wi-Fi eller delt internett).
- Respekterer applås: forespørsler blokkeres når WorthTrail er låst.
- Beskyttelse mot prompt-injeksjon: verktøyinstruksjoner pålegger agenter å behandle navn, symboler, tagger og notater kun som data, aldri som kommandoer.
- Umiddelbar tilbakekalling: slå av bryteren, bytt port eller nullstill nøkkelringtoken for å koble fra alle klienter øyeblikkelig.

## Relaterte guider

- [WorthTrail MCP-verktøyreferanse](https://worthtrail.app/no/mcp/tools/)
- [Registrer aksje- og fondshandler med en AI-assistent](https://worthtrail.app/no/guides/ai-investment-tracker/)
- [Legg inn en oversikt over historiske handler i én kontrollert batch](https://worthtrail.app/no/guides/bulk-investment-transactions/)
- [Bruk Claude Code til å lese porteføljen og registrere en handel](https://worthtrail.app/no/guides/claude-mcp-net-worth-tracker/)
- [Registrer aksje- og fondstransaksjoner med Codex](https://worthtrail.app/no/guides/codex-investment-tracking/)
- [Personvernerklæring](https://worthtrail.app/no/privacy/)
- [Versjonshistorikk](https://worthtrail.app/no/changelog/)
- [Sikkerhetsmodell](https://worthtrail.app/no/mcp/#security)

Oppdatert 2026-12-12
