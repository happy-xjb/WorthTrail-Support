[HTML](https://worthtrail.app/de/guides/claude-mcp-net-worth-tracker/)

# Mit Claude Code das Portfolio abfragen und Transaktionen erfassen

Starten Sie Claude Code direkt auf dem Mac, auf dem WorthTrail läuft, oder auf einem Windows-PC bzw. Mac im selben vertrauenswürdigen WLAN oder Persönlichen Hotspot wie Ihr iPhone oder iPad. Lassen Sie WorthTrail während der mobilen Sitzung im Vordergrund geöffnet. Beginnen Sie mit einer Leseabfrage wie „Wie hoch sind meine gesamten Vermögenswerte und Verbindlichkeiten?“ und aktivieren Sie die Schreibfreigabe erst, wenn Claude Code Buchungen vorbereiten und übernehmen soll.

## Über das Terminal verbinden

- Öffnen Sie auf dem Mac den Bereich Agent-Zugriff. Auf iPhone oder iPad starten Sie die Sitzung, erlauben den Zugriff auf das lokale Netzwerk und bleiben im vertrauenswürdigen WLAN oder Persönlichen Hotspot auf dem Bildschirm „Agent-Zugriff“.
- Verwenden Sie auf dem Computer die von WorthTrail angezeigte URL samt Token. Für den Standardport auf dem Mac registriert der folgende Befehl den Server benutzerweit. Für eine LAN-Sitzung ersetzen Sie die Adresse durch die auf dem iPhone oder iPad angezeigte URL.
- Prüfen Sie die Verbindung in Claude Code über `/mcp`. Fragen Sie zuerst `get_net_worth` und `list_positions` ab, bevor Sie Schreibvorgänge aktivieren.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Von der ersten Abfrage zur bestätigten Buchung

Testen Sie zunächst: „Für welche meiner Fonds sind Einstandskosten hinterlegt?“ Aktivieren Sie anschließend „Änderungen durch Agenten zulassen“ und bitten Sie Claude: „Zeig mir eine Vorschau für den Kauf von 12 weiteren Anteilen dieser Position zu 8,50 in der Positionswährung.“ Prüfen Sie Position, Ausführungsdatum, Kurs und Verrechnungskonto. Nach Ihrer Freigabe sendet Claude dieselben Parameter zusammen mit dem Bestätigungscode. Lassen Sie sich anschließend den Transaktionsverlauf der Position anzeigen, um das Ergebnis zu prüfen.

## Claude Desktop und Remote-Konnektoren

Der Terminalbefehl konfiguriert Claude Code. Anthropics Remote-Konnektoren verbinden sich hingegen aus der Cloud – auch dann, wenn sie im Desktop-Chat eingerichtet werden. Ein lokaler HTTP-Endpunkt auf Ihrem Gerät erfordert jedoch eine Client-Laufzeitumgebung mit lokaler Netzwerkroute. Prüfen Sie daher vor der Einrichtung, welche Claude-Oberfläche die Serververbindung herstellt. [Claude Code MCP-Dokumentation](https://code.claude.com/docs/en/mcp) · [Anforderungen für Anthropic-Konnektoren](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Häufig gestellte Fragen

### Mein iPhone zeigt eine Adresse an, aber Claude kann keine Verbindung herstellen. Was soll ich prüfen?

Verwenden Sie exakt die angezeigte LAN-Adresse samt Port, lassen Sie den Bildschirm geöffnet und nutzen Sie das aktuelle Token. Auf einem Computer verweist 127.0.0.1 immer auf den Computer selbst.

Native Transaktions-Batches wurden auf dem Mac mit 1.4.64 eingeführt, LAN-Sitzungen auf iPhone und iPad mit 1.4.65. Regeln geprüft für 1.4.69.

## Weiterführende Anleitungen

- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Historische Abrechnungen in einem geprüften Stapel erfassen](https://worthtrail.app/de/guides/bulk-investment-transactions/)
- [Aktien- und Fondstransaktionen mit Codex erfassen](https://worthtrail.app/de/guides/codex-investment-tracking/)
- [Wertpapiergeschäfte und Verrechnungskonten](https://worthtrail.app/de/mcp/tools/transactions/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
