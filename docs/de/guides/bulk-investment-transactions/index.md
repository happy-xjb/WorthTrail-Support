[HTML](https://worthtrail.app/de/guides/bulk-investment-transactions/)

# Historische Wertpapiergeschäfte aus einer Abrechnung gesammelt erfassen

Ein Assistent kann eine von Ihnen geteilte Anweisung lesen, Zeilen vorbereiten und das native Batch-Tool von WorthTrail aufrufen. Eine Genehmigung umfasst 1–100 Zeilen. Verwenden Sie die CSV- und Screenshot-Importprogramme auf dem Gerät, wenn Sie eine Liste der aktuellen Bestände haben.

## Wählen Sie den richtigen Ausgangspunkt

Ein Bestand CSV oder Screenshot zeigt Ihnen Positionen, Mengen und Kosten zu einem bestimmten Zeitpunkt. Verwenden Sie Sammelimport, um Spalten zuzuordnen oder die lokal anerkannten Bestände zu überprüfen. Eine Handelsbestätigung oder ein Broker-Statement enthält ausgeführte Geschäfte mit Daten und Geldbewegungen. Geben Sie diese Datei an eine Clientanwendung weiter, die sie lesen kann, und fordern Sie eine datierte Tabelle an. WorthTrail MCP akzeptiert Transaktionsobjekte. Es gibt kein Argument zum Hochladen der Anweisungsdatei.

## Erstellen Sie das Hauptbuch in der Reihenfolge des Datums neu

- Beginnen Sie mit den Anfangsbeständen und Bargeldbeständen, die tatsächlich vor der ersten Reihe gehalten wurden. Ordnen Sie Währungen und Konto-Tags zu. Überprüfen Sie den vorhandenen Verlauf auf bereits eingegebene Zeilen. Eine Momentaufnahme der aktuellen Bestände plus die gleichen historischen Käufe würden die Einheiten doppelt zählen.
- Lassen Sie die Kundenanwendung nach Handelszeit sortieren und Einheiten, Ausführungspreis, Gebühren, Währung und Abrechnungskonto anzeigen. Halten Sie unerkannte Zeilen beiseite. Lassen Sie eine separate Provisionszeile weg, wenn die gleiche Gebühr bereits für einen Trade gilt.
- Senden Sie bis zu 100 Zeilen an `record_batch_transactions`. Es versteht `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` und `cash_transfer`. Für Dividenden werden separate Dividenden- oder Abstimmungstools verwendet.
- Vergleichen Sie die Vorschau mit dem Kontoauszug, genehmigen Sie den gesamten Stapel und überprüfen Sie die Bestände und den Abschlussbarbetrag. Für mehr als 100 Zeilen sind mehrere Genehmigungen erforderlich. Verwenden Sie kleinere aufeinanderfolgende Chargen, wenn eine Zeile von einer früheren Änderung abhängt, die noch aufgezeichnet werden muss.

## Ausgearbeitetes Beispiel

In einer Abrechnung wird ein Kauf von fünf ETF Einheiten zu 80 USD, eine separate Depotgebühr von 2 USD und Barzinsen von 4 USD aufgeführt. Auf einem bestehenden Bestands- und Matching-Geldkonto werden diese zu einem Kaufpreis von 400, einer Bargebühr und Barzinsen abgerechnet. Der erwartete Bargeldwechsel beträgt −$398. Die Clientanwendung übermittelt die Zeilen in der von Ihnen überprüften Reihenfolge.

## Fehler und sichere Wiederholungsversuche

Eine abgelehnte Vorschau identifiziert Zeilenindizes und gibt keinen Code zurück. Korrigieren Sie die Zeilen und zeigen Sie die Vorschau erneut an. Bei einem Commit-Fehler stellt der Batch-Handler den vorherigen Portfolio-Status wieder her. Ein akzeptierter Stapel verfügt über eine Änderungs-ID zum Rückgängigmachen. Ein Timeout kann einen erfolgreichen Commit verbergen. Überprüfen Sie die Agentenänderungen und den Transaktionsverlauf, bevor Sie sie erneut übermitteln. Für dieses Tool gibt es keine allgemeine Garantie für den Duplikatschlüssel oder die Haltbarkeit bei Abstürzen über mehrere Chargen hinweg.

## Häufig gestellte Fragen

### Kann ich Trades eingeben, die mehrere Jahre zurückliegen?

Ja, innerhalb der Datumsregeln des Hauptbuchs. Ein Handel kann nicht vor dem Eröffnungsdatum der Anlageposition erfolgen. Rekonstruieren Sie die Eröffnungsposition, überprüfen Sie die Daten und gleichen Sie jeden Abrechnungszeitraum ab, bevor Sie fortfahren.

### Deckt eine Bestätigung die gesamte Datei ab?

Es deckt genau einen eingereichten Stapel mit denselben Argumenten ab. Für eine Datei können mehrere Stapel oder andere Tools erforderlich sein, jeweils mit einer eigenen Vorschau.

Native Transaktionsstapel kamen im Jahr 1.4.64 auf dem Mac an. iPhone und iPad LAN-Sitzungen kamen in 1.4.65 an. Regeln gegen 1.4.69 geprüft.

## Weiterführende Anleitungen

- [Aktien- und Fondsgeschäfte mit einem KI-Assistenten erfassen](https://worthtrail.app/de/guides/ai-investment-tracker/)
- [Wertpapiergeschäfte und Kontobuchungen](https://worthtrail.app/de/mcp/tools/transactions/)
- [Dividenden und Abgleich mit der Abrechnung](https://worthtrail.app/de/mcp/tools/income/)
- [Portfolio mit Claude Code abfragen und Geschäfte erfassen](https://worthtrail.app/de/guides/claude-mcp-net-worth-tracker/)
- [Aktien- und Fondsgeschäfte mit Codex erfassen](https://worthtrail.app/de/guides/codex-investment-tracking/)
- [Versionsverlauf für Portfolio und MCP](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
