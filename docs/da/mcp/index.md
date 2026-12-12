[HTML](https://worthtrail.app/da/mcp/)

Model Context Protocol · iPhone, iPad & Mac · Kun lokalt

# Se din formue og registrer handler

Med skriveadgang kan assistenten registrere køb og salg af aktier og investeringsbeviser. Gennemgå op til 100 posteringer, og godkend dem samlet. Den valgte AI-klient læser bilagene. WorthTrail på iPhone, iPad og Mac har en indbygget lokal MCP-server (Model Context Protocol) over Streamable HTTP. Forbind Claude Code Codex eller enhver kompatibel klient — lokalt på Mac eller fra en Windows-/Mac-computer over privat Wi-Fi eller internetdeling til WorthTrail på iPhone/iPad.
[Hent WorthTrail](https://apps.apple.com/app/id6777620163) [Læs FAQ](https://worthtrail.app/da/faq/)

## Hvad løber hvor?

Klientapplikationen fortolker dine ord og, hvis den understøtter formatet, udtrækker rækker fra skærmbilleder eller filer. MCP modtager strukturerede numre, datoer og beholdnings-id'er. Mac accepterer loopback-forbindelser. En computer i nærheden kan nå iPhone eller iPad (1.4.65+) på betroet Wi-Fi eller personligt hotspot, mens skærmen Agentadgang er åben. Claude Code og lokal Codex understøtter HTTP med et Bearer-token. Cloud-hostede Claude fjernforbindelser kan ikke nå dette private slutpunkt direkte.

Hovedbogen er gemt på din enhed med valgfri privat iCloud synkronisering. Din klient kan videregive resultater til sin modelleverandør. Den gratis plan inkluderer MCP for op til ti aktiver, kontantkonti og passiver tilsammen. Kræver iOS/iPadOS 17+ eller macOS 14+. [Gennemse værktøjsreferencen](https://worthtrail.app/da/mcp/tools/).

## Fra handelsbekræftelse til transaktionsregistrering

- Aktiekøb: "Den 2 juni købte jeg 10 flere aktier til $125 med en $1 kommission." Brug `list_positions` til at matche investeringspositionen og enhver afviklingskonto i samme valuta, derefter `record_buy`.
- Fondshandel: "Tilmeld dig for 800 enheder på NAV 1.25" og "Indløs 300 enheder ved NAV 1.30." Angiv de bekræftede enheder, datoer, gebyrer og valuta. For en eksisterende holder disse kort til `record_buy` og `record_sell`.
- Flere handler eller en gammel erklæring: Bed en dygtig klient om at udtrække en dateret tabel over fyldninger og kontantbevægelser. Sammenlign med eksisterende poster, sorter efter handelstid og send understøttede rækker til `record_batch_transactions`.
- Læs forhåndsvisningen. Efter din godkendelse gentager klientapplikationen det samme opkald med engangskoden. Tjek hovedbogen med `list_history`, omkostninger og gevinster med `get_cost_basis` og samlede aktiver og nettoværdi med `get_net_worth`.

## Forbindelsesspecifikationer

| Egenskab | Værdi |
| --- | --- |
| Transport | Streamable HTTP — Mac: kun loopback `127.0.0.1`; iPhone / iPad: LAN-session (kun privat Wi-Fi eller internetdeling) |
| Standard-endpoint | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<lokal-ip>:47821/mcp` (port kan ændres, 1024–65535) |
| Godkendelse | `Authorization: Bearer <token>` (gemt i Apple Nøglering; kan nulstilles når som helst) |
| Tilgængelighed | Mac: aktiv mens WorthTrail er åben og ”Agentadgang” er slået til · iPhone / iPad: aktiv forgrundssession (stopper automatisk i baggrunden eller ved lås) |
| Pris | Inkluderet i gratisplanen (ingen betalingsmur på MCP; grænsen på 10 poster gælder nye aktiver) |

## Sådan forbinder du

Åbn WorthTrail → Indstillinger → Agentadgang på Mac, iPhone eller iPad, slå adgang til og kopier din opsætningsprompt (eller del den til computeren). Brug `http://127.0.0.1:47821/mcp` på Mac; ved forbindelse fra Windows/Mac til iPhone eller iPad erstattes `127.0.0.1` med den lokale IP-adresse i Indstillinger (på Windows: `%USERPROFILE%\.claude.json` eller `%USERPROFILE%\.codex\config.toml`). Angiv tokenet til Codex i miljøvariablen `WORTHTRAIL_MCP_TOKEN`.

### Claude Desktop

Installer Node.js, så Claude Desktop kan køre `npx`. Flet `worthtrail` ind i `mcpServers` i `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) eller `%APPDATA%\Claude\claude_desktop_config.json` (Windows), og genstart Claude Desktop. Eksemplet bruger tredjepartsbroen `mcp-remote` lokalt på din computer. Cloud-tilpassede connectors kan ikke nå denne lokale adresse.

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

## Hvad AI-agenter kan forespørge og udføre

### Læseværktøjer (aktive når Agentadgang er slået til)

- Aktuel formue, samlede aktiver, gæld, kostpris og dagens ændring (`get_net_worth`)
- Åbne positioner efter kategori eller valuta: aktier, ETF'er, krypto, optioner, tidsindskud og manuelle aktiver (`list_positions`, `list_liabilities`)
- Historiske snapshots og daglig fordeling af beholdninger (`get_snapshots`, `get_snapshot_detail`)
- Periodeafkast, pengevægtede afkastkurver og daglig indtjening pr. beholdning (`get_performance`, `get_daily_earnings`)
- Udbytte, gentagne planer, transaktionshistorik og FIRE-fremskrivninger

### Skriveværktøjer (separat tilvalg)

- Deaktiveret som standard — læseadgang aktiverer aldrig skrivning automatisk.
- Totrinsbekræftelse: første kald returnerer en læsbar forhåndsvisning og en kortlivet kode. Ændringen gemmes først, når du godkender og agenten sender andet kald med koden.
- Understøtter handler, beholdningsjusteringer, aktiver, gæld, planer og fortryd — med indbygget ændringslog i Indstillinger.
- `record_batch_transactions` · 1–100. [Oversigt over MCP-værktøjer](https://worthtrail.app/da/mcp/tools/transactions/#record_batch_transactions).

## Eksempler på spørgsmål

- ”Hvad er min nuværende formue i DKK, og hvor meget har porteføljen ændret sig denne måned?”
- ”Hvilke beholdninger har bidraget mest til mit resultat de seneste 90 dage?”
- ”Hvor meget årligt udbytte og rente forventes jeg at modtage, og hvor stor en del af mine FIRE-udgifter dækker det?”
- ”Vis en forhåndsvisning for tilføjelse af 10 AAPL-aktier til $225 i dag og afvent min godkendelse.”

## Sikkerhedsmodel

Fire sikkerhedsværn
| Slået fra som standard | Slå Agent Access til i WorthTrail, før en klient kan oprette forbindelse. |
| Keychain Bearer-token | Klienten skal sende det token, som vises i WorthTrail. Du kan nulstille det i Indstillinger. |
| Skrivebeskyttet som standard | Tillad registrering separat, før klienten kan foreslå ændringer. |
| Forhåndsvisning og bekræftelseskode | Gennemgå den foreslåede ændring. Klienten indsender samme anmodning med engangskoden efter din godkendelse. |

- Lokal netværksgrænse: på Mac lyttes kun på `127.0.0.1`. På iPhone og iPad accepteres kun private LAN-klienter med streng `Host`- og `Origin`-kontrol, og serveren stopper automatisk ved appskift eller lås (brug kun på betroet privat Wi-Fi eller internetdeling).
- Respekterer applås: forespørgsler blokeres, når WorthTrail er låst.
- Beskyttelse mod prompt-injektion: værktøjsinstruktioner beder agenter om udelukkende at behandle navne, symboler, tags og noter som data, aldrig som kommandoer.
- Øjeblikkelig tilbagekaldelse: slå kontakten fra, skift port eller nulstil nøgleringstoken for straks at afbryde alle klienter.

## Relaterede guides

- [WorthTrail MCP-værktøjsreference](https://worthtrail.app/da/mcp/tools/)
- [Registrer aktie- og fondshandler med en AI-assistent](https://worthtrail.app/da/guides/ai-investment-tracker/)
- [Indtast et kontoudtog med historiske handler i én gennemgået batch](https://worthtrail.app/da/guides/bulk-investment-transactions/)
- [Brug Claude Code til at læse din portefølje og registrere en handel](https://worthtrail.app/da/guides/claude-mcp-net-worth-tracker/)
- [Registrer aktie- og fondstransaktioner med Codex](https://worthtrail.app/da/guides/codex-investment-tracking/)
- [Privatlivspolitik](https://worthtrail.app/da/privacy/)
- [Versionshistorik](https://worthtrail.app/da/changelog/)
- [Sikkerhedsmodel](https://worthtrail.app/da/mcp/#security)

Opdateret 2026-12-12
