[HTML](https://worthtrail.app/de/guides/codex-investment-tracking/)

# Aktien- und Fondsgeschäfte mit Codex erfassen

Ein lokaler Codex-Client kann WorthTrail über Streamable HTTP lesen und Transaktionseinträge vorbereiten. Verwenden Sie einen Computer mit Zugriff auf den Mac-Loopback-Endpunkt oder auf die aktive private Netzwerksitzung des iPhone oder iPad.

## Konfigurieren Sie Codex auf Ihrem Computer

- Öffnen Sie Agent-Zugriff in WorthTrail. Kopieren Sie den Endpunkt und platzieren Sie sein Token in der Umgebungsvariablen `WORTHTRAIL_MCP_TOKEN`, die für Ihren Codex-Prozess verfügbar ist.
- Fügen Sie Folgendes zu Ihrer Codex Benutzerkonfiguration (`~/.codex/config.toml`) hinzu. Verwenden Sie für ein iPhone oder iPad die angezeigte Adresse anstelle von localhost. Behalten Sie die Anmeldeinformationen auf Ihrem Computer.
- Öffnen Sie eine lokale Codex-Sitzung und aktivieren Sie `codex mcp list`. Bitten Sie es, Positionen und deren Währungen aufzulisten, bevor Sie etwas aufzeichnen.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Sehen Sie sich eine Vorschau einer Fondsrücknahme an

Fragen Sie: „Ordnen Sie diese Abrechnung meinem Fonds unter Broker B zu. Vorschau der Rücknahme von 50 Anteilen zu 1.20, Gebühr 0.50, in der Währung des Fonds.“ Codex liefert die passende ID an `record_sell`. Überprüfen Sie das Ausführungsdatum und die verbleibenden Einheiten. Genehmigen Sie bei aktivierter Aufzeichnung die Vorschau und bitten Sie Codex, die gespeicherte Zeile zu überprüfen.

Gewähren Sie der Clientanwendung bei einer lokalen Kontoauszugsdatei nur Zugriff auf die relevante Datei. Bitten Sie um einen Entwurf mehrdeutiger Zeilen, bevor Sie Schreibaufrufe senden. [Codex MCP Konfiguration](https://developers.openai.com/codex/mcp/).

## Häufig gestellte Fragen

### Verleiht die Verbindung mit Codex ihm Handelsberechtigung?

Es kann Ihr WorthTrail-Hauptbuch abfragen und bei aktivierter Aufzeichnung aktualisieren. Der Dienst verfügt über keine Broker-Handelsberechtigungen.

### Warum ist ein bestätigter Anruf abgelaufen?

Überprüfen Sie die aktuelle Sitzung und das aktuelle Token. Fordern Sie eine neue Vorschau an, überprüfen Sie die Zeilen erneut und senden Sie den neuen Code mit unveränderten Argumenten.

Native Transaktionsstapel kamen im Jahr 1.4.64 auf dem Mac an. iPhone und iPad LAN-Sitzungen kamen in 1.4.65 an. Regeln gegen 1.4.69 geprüft.

## Weiterführende Anleitungen

- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Aktien- und Fondsgeschäfte mit einem KI-Assistenten erfassen](https://worthtrail.app/de/guides/ai-investment-tracker/)
- [Historische Wertpapiergeschäfte aus einer Abrechnung gesammelt erfassen](https://worthtrail.app/de/guides/bulk-investment-transactions/)
- [Wertpapiergeschäfte und Kontobuchungen](https://worthtrail.app/de/mcp/tools/transactions/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
