[HTML](https://worthtrail.app/de/guides/codex-investment-tracking/)

# Aktien- und Fondstransaktionen mit Codex erfassen

Ein lokaler Codex-Client kann WorthTrail über Streamable HTTP auslesen und Buchungsvorschläge erstellen. Nutzen Sie dafür einen Computer mit Zugriff auf den Mac-Loopback-Endpunkt oder auf die aktive lokale Netzwerksitzung Ihres iPhones oder iPads.

## Codex auf Ihrem Computer einrichten

- Öffnen Sie in WorthTrail den Bereich Agent-Zugriff. Kopieren Sie den Endpunkt und hinterlegen Sie das Token in der Umgebungsvariable `WORTHTRAIL_MCP_TOKEN` für Ihren Codex-Prozess.
- Fügen Sie folgenden Abschnitt in Ihre Codex-Benutzerkonfiguration (`~/.codex/config.toml`) ein. Für iPhone oder iPad verwenden Sie die dort angezeigte Adresse statt localhost. Bewahren Sie Zugangsdaten ausschließlich lokal auf Ihrem Computer auf.
- Starten Sie eine lokale Codex-Sitzung und prüfen Sie die Verbindung mit `codex mcp list`. Lassen Sie sich zunächst alle Positionen samt Währungen auflisten, bevor Sie Änderungen erfassen.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Eine Fondsrückgabe in der Vorschau prüfen

Fragen Sie beispielsweise: „Ordne diese Abrechnung meinem Fonds bei Broker B zu. Zeige eine Vorschau für die Rückgabe von 50 Anteilen zu 1,20 mit 0,50 Gebühr in der Fondswährung.“ Codex übergibt die zugeordnete ID an `record_sell`. Prüfen Sie Ausführungsdatum und verbleibende Anteile. Bei aktivierter Schreibfreigabe bestätigen Sie die Vorschau und lassen Codex den gespeicherten Eintrag kontrollieren.

Bei einer lokalen Abrechnungsdatei sollten Sie dem Client nur Zugriff auf genau diese Datei gewähren und mehrdeutige Zeilen zuerst als Entwurf prüfen lassen, bevor Schreibaufrufe erfolgen. [Codex MCP-Konfiguration](https://developers.openai.com/codex/mcp/).

## Häufig gestellte Fragen

### Erhält Codex durch die Verbindung Handelsbefugnis?

Codex kann Ihr WorthTrail-Journal abfragen und – bei aktivierter Schreibfreigabe – aktualisieren. Der Dienst speichert keinerlei Broker-Zugangsdaten.

### Warum ist ein Bestätigungsaufruf abgelaufen?

Prüfen Sie die laufende Sitzung und das aktuelle Token. Fordern Sie eine neue Vorschau an, kontrollieren Sie die Zeilen erneut und senden Sie den neuen Code mit unveränderten Parametern.

Native Transaktions-Batches wurden auf dem Mac mit 1.4.64 eingeführt, LAN-Sitzungen auf iPhone und iPad mit 1.4.65. Regeln geprüft für 1.4.69.

## Weiterführende Anleitungen

- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Aktien- und Fondskäufe mit einem KI-Assistenten erfassen](https://worthtrail.app/de/guides/ai-investment-tracker/)
- [Historische Abrechnungen in einem geprüften Stapel erfassen](https://worthtrail.app/de/guides/bulk-investment-transactions/)
- [Wertpapiergeschäfte und Verrechnungskonten](https://worthtrail.app/de/mcp/tools/transactions/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
