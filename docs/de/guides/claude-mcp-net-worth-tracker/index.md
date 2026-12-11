[HTML](https://worthtrail.app/de/guides/claude-mcp-net-worth-tracker/)

# Portfolio mit Claude Code abfragen und Geschäfte erfassen

Verwenden Sie Claude Code auf dem Computer, der WorthTrail erreichen kann. Beginnen Sie mit einer Lektüre wie „Wie hoch sind meine Gesamtaktiva und -verbindlichkeiten?“ Aktivieren Sie die Aufzeichnung, wenn Sie möchten, dass Claude Hauptbucheinträge erstellt und angewendet werden.

## Vom Terminal aus verbinden

- Öffnen Sie auf dem Mac Agent-Zugriff. Starten Sie bei iPhone oder iPad die Sitzung, erlauben Sie den Zugriff auf das lokale Netzwerk und bleiben Sie auf dem Agent-Zugriff-Bildschirm bei vertrauenswürdigem WLAN oder persönlichem Hotspot.
- Verwenden Sie auf dem Computer die von WorthTrail angezeigte URL und das Token. Für den Standard-Mac-Port registriert der folgende Befehl einen benutzerbezogenen Server. Ersetzen Sie die auf dem Telefon angezeigte URL durch eine LAN-Sitzung.
- Öffnen Sie in Claude Code `/mcp`, um die Verbindung zu überprüfen. Fragen Sie nach `get_net_worth` und `list_positions`, bevor Sie Schreibvorgänge aktivieren.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Von der ersten Lektüre bis zum bestätigten Eintrag

Versuchen Sie es mit „Für welchen meiner Fonds sind Kosten erfasst?“ Aktivieren Sie dann Agents Änderungen erfassen lassen und fragen Sie „Vorschau eines Kaufs von 12 weiteren Einheiten in diesem Bestand zu 8.50 in seiner eigenen Währung“. Überprüfen Sie die Anlageposition, das Ausführungsdatum, den Preis und das Geldkonto. Nach der Genehmigung sendet Claude dieselben Argumente mit dem Code. Fordern Sie die Transaktionsliste der Anlageposition an, um das Ergebnis zu überprüfen.

## Claude Desktop- und Remote-Anschlüsse

Der Terminalbefehl konfiguriert Claude Code. Die benutzerdefinierten Remote-Konnektoren von Anthropic stellen eine Verbindung über die Cloud her, auch wenn sie im Desktop-Chat hinzugefügt werden. Ein gerätelokaler HTTP-Endpunkt erfordert eine Client-Laufzeit mit einer lokalen Route. Überprüfen Sie, auf welcher Claude Oberfläche die Serververbindung ausgeführt wird, bevor Sie ein Setup-Rezept verwenden. [Claude Code MCP Dokumentation](https://code.claude.com/docs/en/mcp) · [Anthropic-Anschlussanforderungen](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Häufig gestellte Fragen

### Mein Telefon zeigt eine Adresse an, aber Claude kann keine Verbindung herstellen. Was soll ich prüfen?

Verwenden Sie die angezeigte LAN-Adresse und den Port, lassen Sie den Bildschirm geöffnet und verwenden Sie den aktuellen Token. Auf einem Computer zeigt 127.0.0.1 auf den Computer selbst.

Native Transaktionsstapel kamen im Jahr 1.4.64 auf dem Mac an. iPhone und iPad LAN-Sitzungen kamen in 1.4.65 an. Regeln gegen 1.4.69 geprüft.

## Weiterführende Anleitungen

- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Historische Wertpapiergeschäfte aus einer Abrechnung gesammelt erfassen](https://worthtrail.app/de/guides/bulk-investment-transactions/)
- [Aktien- und Fondsgeschäfte mit Codex erfassen](https://worthtrail.app/de/guides/codex-investment-tracking/)
- [Wertpapiergeschäfte und Kontobuchungen](https://worthtrail.app/de/mcp/tools/transactions/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
