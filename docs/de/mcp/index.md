[HTML](https://worthtrail.app/de/mcp/)

Model Context Protocol · iPhone, iPad & Mac · Nur lokal

# Bestände abfragen und Wertpapiergeschäfte erfassen

Mit Schreibzugriff kann der Assistent Käufe und Verkäufe von Aktien und Fonds erfassen. Prüfen Sie die Vorschau für bis zu 100 Buchungen und bestätigen Sie den gesamten Stapel. Belege liest der gewählte KI-Client. WorthTrail für iPhone, iPad und Mac enthält einen lokalen MCP-Server (Model Context Protocol) über Streamable HTTP. Verbinden Sie Claude Code Codex oder andere kompatible Clients—lokal auf dem Mac oder von einem Windows-/Mac-Rechner über Ihr privates WLAN bzw. den persönlichen Hotspot mit WorthTrail auf iPhone oder iPad.
[WorthTrail laden](https://apps.apple.com/app/id6777620163) [FAQ lesen](https://worthtrail.app/de/faq/)

## Was fährt wo?

Die Client-Anwendung interpretiert Ihre Wörter und extrahiert Zeilen aus Screenshots oder Dateien, sofern sie das Format unterstützt. MCP erhält strukturierte Nummern, Daten und Bestands-IDs. Der Mac akzeptiert Loopback-Verbindungen. Ein Computer in der Nähe kann iPhone oder iPad (1.4.65+) über vertrauenswürdiges WLAN oder einen persönlichen Hotspot erreichen, während der Agent-Zugriff-Bildschirm geöffnet ist. Claude Code und lokale Codex unterstützen HTTP mit einem Bearer-Token. In der Cloud gehostete Claude-Remote-Connectoren können diesen privaten Endpunkt nicht direkt erreichen.

Das Hauptbuch wird auf Ihrem Gerät mit optionaler privater iCloud-Synchronisierung gespeichert. Ihr Kunde kann Ergebnisse an seinen Modellanbieter weitergeben. Der kostenlose Plan beinhaltet MCP für bis zu zehn Vermögenswerte, Verrechnungskonten und Verbindlichkeiten zusammen. Erfordert iOS/iPadOS 17+ oder macOS 14+. [Durchsuchen Sie die Werkzeugreferenz](https://worthtrail.app/de/mcp/tools/).

## Von der Handelsbestätigung bis zum Transaktionsprotokoll

- Aktienkauf: „Am 2 Juni habe ich 10 weitere Aktien für 125 $ mit einer Provision von 1 $ gekauft.“ Verwenden Sie `list_positions`, um die Anlageposition mit einem beliebigen Abrechnungskonto in derselben Währung abzugleichen, und dann `record_buy`.
- Fondshandel: „Zeichnen Sie 800 Anteile zu NAV 1.25“ und „Lösen Sie 300 Anteile zu NAV 1.30 ein.“ Geben Sie die bestätigten Einheiten, Daten, Gebühren und Währung an. Für eine bestehende halten Sie diese Karte an `record_buy` und `record_sell`.
- Mehrere Geschäfte oder eine alte Abrechnung: Bitten Sie einen kompetenten Kunden, eine datierte Tabelle mit Ausführungen und Bargeldbewegungen zu extrahieren. Vergleichen Sie mit vorhandenen Einträgen, sortieren Sie nach Handelszeit und senden Sie unterstützte Zeilen an `record_batch_transactions`.
- Lesen Sie die Vorschau. Nach Ihrer Genehmigung wiederholt die Clientanwendung denselben Aufruf mit dem Einmalcode. Überprüfen Sie das Hauptbuch mit `list_history`, Kosten und Gewinne mit `get_cost_basis` und Gesamtvermögen und Nettovermögen mit `get_net_worth`.

## Verbindungsspezifikationen

| Eigenschaft | Wert |
| --- | --- |
| Transport | Streamable HTTP — Mac: nur Loopback `127.0.0.1`; iPhone / iPad: LAN-Sitzung (nur privates WLAN oder persönlicher Hotspot) |
| Standard-Endpunkt | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<lokale-IP>:47821/mcp` (Port konfigurierbar, 1024–65535) |
| Authentifizierung | `Authorization: Bearer <token>` (im Apple-Schlüsselbund gespeichert; jederzeit zurücksetzbar) |
| Verfügbarkeit | Mac: aktiv solange WorthTrail geöffnet und „Agent-Zugriff“ aktiviert ist · iPhone / iPad: aktive Vordergrund-Sitzung (stoppt im Hintergrund oder bei Sperre automatisch) |
| Preis | Im kostenlosen Tarif enthalten (keine Paywall für MCP; das 10-Positionen-Limit gilt weiterhin für neue Einträge) |

## So verbinden Sie Ihren Client

Öffnen Sie WorthTrail → Einstellungen → Agent-Zugriff auf Mac, iPhone oder iPad, aktivieren Sie den Zugriff und kopieren Sie den Einrichtungs-Prompt (oder teilen Sie ihn an Ihren Computer). Auf dem Mac verwenden Sie `http://127.0.0.1:47821/mcp`; für iPhone/iPad ersetzen Sie `127.0.0.1` durch die in den Einstellungen angezeigte lokale IP (unter Windows: `%USERPROFILE%\.claude.json` bzw. `%USERPROFILE%\.codex\config.toml`). Codex liest das Token aus der Umgebungsvariablen `WORTHTRAIL_MCP_TOKEN`.

### Claude Desktop

Installiere Node.js, damit Claude Desktop `npx` ausführen kann. Füge den Eintrag `worthtrail` unter `mcpServers` in `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) oder `%APPDATA%\Claude\claude_desktop_config.json` (Windows) ein und starte Claude Desktop neu. Dieses Beispiel nutzt die lokale Drittanbieter-Bridge `mcp-remote`. Der Cloud-Connector kann diese lokale Adresse nicht erreichen.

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

## Was KI-Agenten abfragen und ausführen können

### Lese-Tools (aktiv bei eingeschaltetem Agent-Zugriff)

- Aktuelles Nettovermögen, Gesamtvermögen, Verbindlichkeiten, Anschaffungskosten und Tagesveränderung (`get_net_worth`)
- Offene Positionen nach Kategorie oder Währung inkl. Aktien, ETFs, Krypto, Optionen, Festgeld und benutzerdefinierter Werte (`list_positions`, `list_liabilities`)
- Historische Snapshots und tägliche Bestandsaufschlüsselung (`get_snapshots`, `get_snapshot_detail`)
- Zeitraum-Wertentwicklung, geldgewichtete Renditekurven und Tagesgewinne je Position (`get_performance`, `get_daily_earnings`)
- Dividenden, Sparpläne, Transaktionshistorie und FIRE-Prognosen

### Schreib-Tools (separater Opt-in-Schalter)

- Standardmäßig deaktiviert – das Aktivieren von Lesezugriff schaltet niemals automatisch Schreibrechte frei.
- Zweistufige Bestätigung: Der erste Aufruf liefert eine lesbare Vorschau samt kurzlebigem Bestätigungscode. Erst nach Ihrer Freigabe führt der zweite Aufruf mit diesem Code die Änderung aus.
- Unterstützt Käufe/Verkäufe, Bestandsanpassungen, Vermögenswerte, Verbindlichkeiten, Sparpläne und Rückgängigmachen – mit integriertem Änderungsprotokoll.
- `record_batch_transactions` · 1–100. [MCP-Werkzeugreferenz](https://worthtrail.app/de/mcp/tools/transactions/#record_batch_transactions).

## Beispielfragen für Ihren KI-Assistenten

- „Wie hoch ist mein aktuelles Nettovermögen in EUR und wie stark hat sich mein Portfolio diesen Monat verändert?“
- „Welche Positionen haben in den letzten 90 Tagen am stärksten zu meinem Gewinn oder Verlust beigetragen?“
- „Wie viel jährliche Dividenden und Festgeldzinsen erwarte ich und welchen Anteil meiner FIRE-Ausgaben decken sie?“
- „Erstelle eine Vorschau für den Kauf von 10 AAPL-Aktien zu $225 heute und warte vor dem Speichern auf meine Freigabe.“

## Sicherheitsmodell

Vier Schutzmechanismen
| Standardmäßig deaktiviert | Aktiviere den Agent-Zugriff in WorthTrail, bevor sich ein Client verbinden kann. |
| Keychain-Bearer-Token | Der Client muss das in WorthTrail angezeigte Token senden. Es lässt sich in den Einstellungen zurücksetzen. |
| Standardmäßig schreibgeschützt | Erlaube Buchungen separat, bevor ein Client Änderungen vorschlagen darf. |
| Vorschau und Bestätigungscode | Prüfe die vorgeschlagene Änderung. Erst nach deiner Freigabe sendet der Client dieselbe Anfrage mit Einmalcode. |

- Lokale Netzwerkgrenze: Auf dem Mac ausschließlich auf `127.0.0.1` gebunden. Auf iPhone und iPad werden nur private LAN-Clients mit strenger `Host`- und `Origin`-Prüfung zugelassen; beim App-Wechsel oder Sperren stoppt der Server automatisch (nur im vertrauenswürdigen privaten WLAN oder Hotspot nutzen).
- App-Sperre wird respektiert: Ist WorthTrail gesperrt, werden alle Anfragen blockiert.
- Schutz vor Prompt-Injection: Tool-Hinweise weisen Agenten an, Benutzernamen, Symbole, Etiketten und Notizen strikt als Daten und niemals als Befehle zu behandeln.
- Sofortiger Widerruf: Schalter deaktivieren, Port ändern oder Schlüsselbund-Token zurücksetzen trennt sofort alle Clients.

## Weiterführende Anleitungen

- [WorthTrail MCP-Tool-Referenz](https://worthtrail.app/de/mcp/tools/)
- [Aktien- und Fondskäufe mit einem KI-Assistenten erfassen](https://worthtrail.app/de/guides/ai-investment-tracker/)
- [Historische Abrechnungen in einem geprüften Stapel erfassen](https://worthtrail.app/de/guides/bulk-investment-transactions/)
- [Mit Claude Code das Portfolio abfragen und Transaktionen erfassen](https://worthtrail.app/de/guides/claude-mcp-net-worth-tracker/)
- [Aktien- und Fondstransaktionen mit Codex erfassen](https://worthtrail.app/de/guides/codex-investment-tracking/)
- [Datenschutzrichtlinie](https://worthtrail.app/de/privacy/)
- [Versionsverlauf](https://worthtrail.app/de/changelog/)
- [Sicherheitsmodell](https://worthtrail.app/de/mcp/#security)

Aktualisiert am 2026-12-12
