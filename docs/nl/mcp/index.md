[HTML](https://worthtrail.app/nl/mcp/)

Model Context Protocol · iPhone, iPad & Mac · Alleen lokaal

# Vermogen opvragen en beleggingstransacties vastleggen

Met schrijfrechten kan de assistent transacties in aandelen en beleggingsfondsen vastleggen. Controleer het overzicht van maximaal 100 boekingen en bevestig de hele reeks. De gekozen AI-client leest de afschriften. WorthTrail op iPhone, iPad en Mac bevat een ingebouwde lokale MCP-server (Model Context Protocol) via Streamable HTTP. Verbind Claude Code Codex of andere compatibele clients — lokaal op Mac of vanaf een Windows-/Mac-computer via je privé-wifi of persoonlijke hotspot naar WorthTrail op iPhone of iPad.
[Download WorthTrail](https://apps.apple.com/app/id6777620163) [Lees de FAQ](https://worthtrail.app/nl/faq/)

## Wat loopt waar?

De clientapplicatie interpreteert uw woorden en haalt, als deze het formaat ondersteunt, rijen uit schermafbeeldingen of bestanden. MCP ontvangt gestructureerde nummers, datums en holding-ID's. Mac accepteert loopback-verbindingen. Een computer in de buurt kan iPhone of iPad (1.4.65+) bereiken op vertrouwde Wi-Fi of persoonlijke hotspot terwijl het scherm Agenttoegang geopend is. Claude Code en lokaal Codex ondersteunen HTTP met een Bearer token. In de cloud gehoste Claude externe connectoren kunnen dit privé-eindpunt niet rechtstreeks bereiken.

Het grootboek wordt op uw apparaat opgeslagen met optionele privé-iCloud-synchronisatie. Uw klant kan resultaten doorgeven aan zijn modelaanbieder. Het gratis abonnement omvat MCP voor maximaal tien activa, geldrekeningen en passiva samen. Vereist iOS/iPadOS 17+ of macOS 14+. [Blader door de gereedschapsreferentie](https://worthtrail.app/nl/mcp/tools/).

## Van handelsbevestiging tot transactierecord

- Aankoop van aandelen: “Op 2 juni kocht ik 10 extra aandelen voor $125 met een commissie van $1.” Gebruik `list_positions` om de investeringspositie en een vereffeningsrekening in dezelfde valuta te matchen, en vervolgens `record_buy`.
- Fondshandel: "Abonneer u op 800 eenheden tegen NAV 1.25" en "Wissel 300 eenheden in tegen NAV 1.30." Geef de bevestigde eenheden, data, kosten en valuta op. Voor een bestaande holding wijzen deze op `record_buy` en `record_sell`.
- Verschillende transacties of een oude verklaring: vraag een bekwame klant om een gedateerde tabel met vullingen en geldbewegingen te extraheren. Vergelijk met bestaande vermeldingen, sorteer op handelstijd en stuur ondersteunde rijen naar `record_batch_transactions`.
- Lees het voorproefje. Na uw goedkeuring herhaalt de clientapplicatie dezelfde oproep met de eenmalige code. Controleer het grootboek met `list_history`, kosten en winsten met `get_cost_basis`, en totale activa en vermogenssaldo met `get_net_worth`.

## Verbindingsspecificaties

| Eigenschap | Waarde |
| --- | --- |
| Transport | Streamable HTTP — Mac: alleen loopback `127.0.0.1`; iPhone / iPad: LAN-sessie (alleen privé-wifi of persoonlijke hotspot) |
| Standaard endpoint | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<lokaal-ip>:47821/mcp` (poort instelbaar, 1024–65535) |
| Authenticatie | `Authorization: Bearer <token>` (opgeslagen in Apple Sleutelhanger; altijd te resetten) |
| Beschikbaarheid | Mac: actief zolang WorthTrail open is en ‘Agenttoegang’ aan staat · iPhone / iPad: actieve voorgrondsessie (stopt automatisch op de achtergrond of bij vergrendeling) |
| Prijs | Inbegrepen in het gratis plan (geen betaalmuur voor MCP; de limiet van 10 items geldt voor nieuwe bezittingen) |

## Verbinding maken

Open WorthTrail → Instellingen → Agenttoegang op Mac, iPhone of iPad, zet toegang aan en kopieer je installatieprompt (of deel deze naar je computer). Gebruik op Mac `http://127.0.0.1:47821/mcp`; vervang voor iPhone/iPad `127.0.0.1` door het lokale IP-adres in Instellingen (op Windows: `%USERPROFILE%\.claude.json` of `%USERPROFILE%\.codex\config.toml`). Stel voor Codex het token in via de omgevingsvariabele `WORTHTRAIL_MCP_TOKEN`.

### Claude Desktop

Installeer Node.js zodat Claude Desktop `npx` kan uitvoeren. Voeg `worthtrail` toe onder `mcpServers` in `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) of `%APPDATA%\Claude\claude_desktop_config.json` (Windows) en herstart Claude Desktop. Dit voorbeeld gebruikt de lokale third-party bridge `mcp-remote`. De cloudconnector kan dit lokale adres niet bereiken.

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

## Wat AI-agents kunnen opvragen en doen

### Leestools (actief zodra Agenttoegang aan staat)

- Huidig nettovermogen, totale bezittingen, schulden, aankoopwaarde en dagverandering (`get_net_worth`)
- Open posities per categorie of valuta: aandelen, ETF's, crypto, opties, deposito's en handmatige bezittingen (`list_positions`, `list_liabilities`)
- Historische snapshots en dagelijkse uitsplitsing per positie (`get_snapshots`, `get_snapshot_detail`)
- Periodeprestaties, geldgewogen rendementscurves en dagresultaten per belegging (`get_performance`, `get_daily_earnings`)
- Dividenden, beleggingsplannen, transactiegeschiedenis en FIRE-prognoses

### Schrijftools (aparte schakelaar)

- Standaard uitgeschakeld — leestoegang aanzetten schakelt schrijven nooit automatisch in.
- Tweestapsbevestiging: de eerste aanroep geeft een leesbaar voorbeeld en een tijdelijke bevestigingscode terug. De wijziging wordt pas doorgevoerd na uw akkoord via de tweede aanroep met die code.
- Ondersteunt transacties, positiewijzigingen, bezittingen, schulden, plannen en ongedaan maken — met ingebouwd wijzigingslogboek.
- `record_batch_transactions` · 1–100. [Overzicht van MCP-tools](https://worthtrail.app/nl/mcp/tools/transactions/#record_batch_transactions).

## Voorbeeldvragen

- “Wat is mijn huidige nettovermogen in EUR en hoeveel is mijn portefeuille deze maand veranderd?”
- “Welke posities droegen de afgelopen 90 dagen het meest bij aan mijn winst of verlies?”
- “Hoeveel jaarlijkse dividenden en depositorente verwacht ik en welk deel van mijn FIRE-uitgaven dekt dit?”
- “Maak een voorbeeld voor het toevoegen van 10 aandelen AAPL tegen $225 vandaag en wacht op mijn akkoord.”

## Beveiligingsmodel

Vier waarborgen
| Standaard uitgeschakeld | Schakel Agent Access in WorthTrail in voordat een client verbinding kan maken. |
| Sleutelhanger Bearer-token | De client moet het token uit WorthTrail meesturen. Je kunt het op elk moment resetten in Instellingen. |
| Standaard alleen-lezen | Sta vastleggen apart toe voordat de client wijzigingen mag voorstellen. |
| Voorbeeld en bevestigingscode | Controleer de voorgestelde wijziging. Na jouw goedkeuring stuurt de client hetzelfde verzoek met de eenmalige code. |

- Lokale netwerkgrens: op Mac uitsluitend op `127.0.0.1`. Op iPhone en iPad worden alleen privé-LAN-clients met strikte `Host`- en `Origin`-controle geaccepteerd en stopt de server automatisch op de achtergrond of bij vergrendeling (gebruik alleen op vertrouwde privé-wifi of persoonlijke hotspot).
- Respecteert app-vergrendeling: verzoeken worden geblokkeerd wanneer WorthTrail vergrendeld is.
- Bescherming tegen prompt-injectie: toolinstructies verplichten agents om namen, symbolen, labels en notities strikt als gegevens te behandelen, nooit als opdrachten.
- Direct intrekken: zet de schakelaar uit, wijzig de poort of reset het sleutelhangertoken om alle clients direct te verbreken.

## Gerelateerde gidsen

- [WorthTrail MCP-toolreferentie](https://worthtrail.app/nl/mcp/tools/)
- [Aandelen- en fondstransacties vastleggen met een AI-assistent](https://worthtrail.app/nl/guides/ai-investment-tracker/)
- [Een afschrift met historische transacties in één gecontroleerde batch vastleggen](https://worthtrail.app/nl/guides/bulk-investment-transactions/)
- [Gebruik Claude Code om je portefeuille uit te lezen en transacties vast te leggen](https://worthtrail.app/nl/guides/claude-mcp-net-worth-tracker/)
- [Aandelen- en fondstransacties vastleggen met Codex](https://worthtrail.app/nl/guides/codex-investment-tracking/)
- [Privacybeleid](https://worthtrail.app/nl/privacy/)
- [Versiegeschiedenis](https://worthtrail.app/nl/changelog/)
- [Beveiligingsmodel](https://worthtrail.app/nl/mcp/#security)

Bijgewerkt op 2026-12-12
