[HTML](https://worthtrail.app/sv/mcp/)

Model Context Protocol · iPhone, iPad & Mac · Endast lokalt

# Se ditt innehav och registrera affärer

Med skrivbehörighet kan assistenten registrera köp och försäljning av aktier och fondandelar. Granska upp till 100 poster och godkänn hela gruppen. AI-klienten du väljer tolkar underlagen. WorthTrail på iPhone, iPad och Mac har en inbyggd lokal MCP-server (Model Context Protocol) via Streamable HTTP. Anslut Claude Code Codex eller valfri kompatibel klient — lokalt på Mac eller från en Windows-/Mac-dator över privat Wi-Fi eller internetdelning till WorthTrail på iPhone/iPad.
[Ladda ner WorthTrail](https://apps.apple.com/app/id6777620163) [Läs FAQ](https://worthtrail.app/sv/faq/)

## Vad går vart?

Klientapplikationen tolkar dina ord och, om den stöder formatet, extraherar rader från skärmdumpar eller filer. MCP får strukturerade nummer, datum och innehavs-ID. Mac accepterar loopback-anslutningar. En dator i närheten kan nå iPhone eller iPad (1.4.65+) på betrodd Wi-Fi eller personlig hotspot medan Agentåtkomst-skärmen är öppen. Claude Code och lokalt Codex stöd HTTP med en Bearer token. Molnbaserade Claude fjärranslutningar kan inte nå denna privata slutpunkt direkt.

Huvudboken lagras på din enhet med valfri privat iCloud synkronisering. Din kund kan skicka resultat till sin modellleverantör. Den kostnadsfria planen inkluderar MCP för upp till tio tillgångar, kassakonton och skulder tillsammans. Kräver iOS/iPadOS 17+ eller macOS 14+. [Bläddra i verktygsreferensen](https://worthtrail.app/sv/mcp/tools/).

## Från handelsbekräftelse till transaktionspost

- Aktieköp: "I juni 2 köpte jag 10 fler aktier för 125 $ med en $1 provision." Använd `list_positions` för att matcha investeringspositionen och valfritt avvecklingskonto i samma valuta, sedan `record_buy`.
- Fondaffärer: "Prenumerera på 800 andelar på NAV 1.25" och "Lös in 300 andelar på NAV 1.30." Ange bekräftade enheter, datum, avgifter och valuta. För en befintlig som håller dessa kartor till `record_buy` och `record_sell`.
- Flera affärer eller ett gammalt uttalande: be en kapabel kund att extrahera en daterad tabell över fyllningar och kontantrörelser. Jämför mot befintliga poster, sortera efter handelstid och skicka stödda rader till `record_batch_transactions`.
- Läs förhandsvisningen. Efter ditt godkännande upprepar klientapplikationen samma samtal med engångskoden. Kontrollera huvudboken med `list_history`, kostnader och vinster med `get_cost_basis` och totala tillgångar och nettoförmögenhet med `get_net_worth`.

## Anslutningsspecifikationer

| Egenskap | Värde |
| --- | --- |
| Transport | Streamable HTTP — Mac: endast loopback `127.0.0.1`; iPhone / iPad: LAN-session (endast privat Wi-Fi eller internetdelning) |
| Standardslutpunkt | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<lokal-ip>:47821/mcp` (port valbar, 1024–65535) |
| Autentisering | `Authorization: Bearer <token>` (lagras i Apple Nyckelring; kan återställas när som helst) |
| Tillgänglighet | Mac: aktiv medan WorthTrail är öppet och ”Agentåtkomst” är på · iPhone / iPad: aktiv förgrundssession (stoppas automatiskt i bakgrunden eller vid skärmlås) |
| Pris | Ingår i gratisplanen (ingen betalvägg på MCP; 10-objektsgränsen gäller för nya tillgångar) |

## Så ansluter du

Öppna WorthTrail → Inställningar → Agentåtkomst på Mac, iPhone eller iPad, slå på åtkomst och kopiera din installationsprompt (eller dela den till datorn). Använd `http://127.0.0.1:47821/mcp` på Mac; vid anslutning från Windows/Mac till iPhone eller iPad ersätter du `127.0.0.1` med den lokala IP-adressen i Inställningar (på Windows: `%USERPROFILE%\.claude.json` eller `%USERPROFILE%\.codex\config.toml`). För Codex anges token i miljövariabeln `WORTHTRAIL_MCP_TOKEN`.

### Claude Desktop

Installera Node.js så att Claude Desktop kan köra `npx`. Lägg in `worthtrail` under `mcpServers` i `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) eller `%APPDATA%\Claude\claude_desktop_config.json` (Windows) och starta om Claude Desktop. Exemplet använder den lokala tredjepartsbryggan `mcp-remote`. Molnbaserade kopplingar når inte den här lokala adressen.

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

## Vad AI-agenter kan fråga om och göra

### Läsverktyg (aktiva när Agentåtkomst är på)

- Aktuell nettoförmögenhet, totala tillgångar, skulder, anskaffningsvärde och dagens förändring (`get_net_worth`)
- Öppna positioner per kategori eller valuta: aktier, ETF:er, krypto, optioner, bundet sparande och manuella tillgångar (`list_positions`, `list_liabilities`)
- Historiska snapshots och daglig uppdelning per innehav (`get_snapshots`, `get_snapshot_detail`)
- Periodprestanda, pengar-viktade avkastningskurvor och daglig vinst per innehav (`get_performance`, `get_daily_earnings`)
- Utdelningar, sparplaner, transaktionshistorik och FIRE-prognoser

### Skrivverktyg (separat reglage)

- Avstängda som standard — att slå på läsåtkomst ger aldrig automatiskt skrivåtkomst.
- Tvåstegsbekräftelse: första anropet returnerar en läsbar förhandsgranskning och en tillfällig kod. Ändringen sparas först när du godkänner och agenten skickar andra anropet med koden.
- Stöder affärer, positionsjusteringar, tillgångar, skulder, sparplaner och ångra — med inbyggd ändringslogg i Inställningar.
- `record_batch_transactions` · 1–100. [Referens för MCP-verktyg](https://worthtrail.app/sv/mcp/tools/transactions/#record_batch_transactions).

## Exempelfrågor du kan ställa

- ”Vad är min nuvarande nettoförmögenhet i SEK och hur mycket har portföljen förändrats denna månad?”
- ”Vilka innehav har bidragit mest till min vinst eller förlust de senaste 90 dagarna?”
- ”Hur mycket årlig utdelning och ränta väntas jag få och hur stor del av mina FIRE-utgifter täcker det?”
- ”Förhandsgranska köp av 10 aktier i AAPL för $225 idag och vänta på mitt godkännande innan du sparar.”

## Säkerhetsmodell

Fyra skyddsnivåer
| Avstängt som standard | Aktivera Agent Access i WorthTrail innan en klient kan ansluta. |
| Keychain Bearer-token | Klienten måste skicka det token som visas i WorthTrail. Du kan återställa det i Inställningar. |
| Skrivskyddat som standard | Tillåt registrering separat innan klienten kan föreslå ändringar. |
| Förhandsvisning och bekräftelsekod | Granska den föreslagna ändringen. Efter ditt godkännande skickar klienten samma begäran med engångskoden. |

- Lokal nätverksgräns: på Mac lyssnar servern endast på `127.0.0.1`. På iPhone och iPad accepteras endast privata LAN-klienter med strikt `Host`- och `Origin`-kontroll, och servern stoppas automatiskt vid appbyte eller låsning (använd endast på betrott privat Wi-Fi eller internetdelning).
- Respekterar applås: alla förfrågningar blockeras när WorthTrail är låst.
- Skydd mot prompt-injektion: instruktioner anger tydligt att namn, symboler, taggar och anteckningar endast är data och aldrig kommandon.
- Omedelbar återkallelse: stäng av reglaget, byt port eller återställ nyckelhanterartoken för att direkt koppla bort alla klienter.

## Relaterade guider

- [WorthTrail MCP-verktygsreferens](https://worthtrail.app/sv/mcp/tools/)
- [Registrera aktie- och fondaffärer med en AI-assistent](https://worthtrail.app/sv/guides/ai-investment-tracker/)
- [Registrera ett kontoutdrag med historiska affärer i en granskad batch](https://worthtrail.app/sv/guides/bulk-investment-transactions/)
- [Använd Claude Code för att läsa din portfölj och registrera en affär](https://worthtrail.app/sv/guides/claude-mcp-net-worth-tracker/)
- [Registrera aktie- och fondtransaktioner med Codex](https://worthtrail.app/sv/guides/codex-investment-tracking/)
- [Integritetspolicy](https://worthtrail.app/sv/privacy/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)
- [Säkerhetsmodell](https://worthtrail.app/sv/mcp/#security)

Uppdaterad 2026-12-12
