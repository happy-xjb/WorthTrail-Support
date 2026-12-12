[HTML](https://worthtrail.app/de/guides/bulk-investment-transactions/)

# Historische Abrechnungen in einem geprüften Stapel erfassen

Ein Assistent kann eine von Ihnen bereitgestellte Abrechnung auslesen, Buchungszeilen vorbereiten und das native Sammeltool von WorthTrail aufrufen. Eine Bestätigung deckt 1 bis 100 Zeilen ab. Wenn Sie lediglich eine Liste Ihrer aktuellen Bestände importieren möchten, nutzen Sie den CSV- oder lokalen Screenshot-Import.

## Den richtigen Einstieg wählen

Eine Bestands-CSV oder ein Screenshot bildet Positionen, Stückzahlen und Einstandskosten zu einem bestimmten Stichtag ab. Nutzen Sie dafür den Sammelimport, um Spalten zuzuordnen oder die lokal erkannten Positionen zu prüfen. Eine Wertpapierabrechnung oder ein Depotauszug enthält dagegen datierte Ausführungen und Kontobewegungen. Übergeben Sie diese Datei an einen Client, der sie lesen kann, und lassen Sie eine datierte Tabelle erstellen. WorthTrail MCP nimmt strukturierte Transaktionsobjekte entgegen und verfügt über keinen direkten Datei-Upload für Abrechnungen.

## Das Journal chronologisch aufbauen

- Beginnen Sie mit den tatsächlichen Anfangsbeständen und Kontoguthaben vor der ersten Buchungszeile. Gleichen Sie Währungen und Kontotags ab und prüfen Sie, ob Einträge bereits im Verlauf vorhanden sind. Ein aktueller Bestandssnapshot plus dieselben historischen Käufe würde Stückzahlen doppelt zählen.
- Lassen Sie den Client die Zeilen nach Handelszeit sortieren und Stückzahl, Ausführungskurs, Gebühren, Währung sowie Verrechnungskonto ausweisen. Stellen Sie nicht eindeutig erkannte Zeilen zurück und verzichten Sie auf eine separate Gebührenzeile, wenn die Ordergebühr bereits Teil des Kaufs oder Verkaufs ist.
- Übergeben Sie bis zu 100 Zeilen an `record_batch_transactions`. Unterstützt werden `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` und `cash_transfer`. Dividenden werden über die eigenen Dividenden- oder Abgleich-Tools erfasst.
- Vergleichen Sie die Vorschau mit der Abrechnung, bestätigen Sie den gesamten Stapel und prüfen Sie anschließend Bestände und Endguthaben. Mehr als 100 Zeilen erfordern mehrere Bestätigungen. Teilen Sie die Buchungen in kleinere aufeinanderfolgende Stapel auf, wenn eine Zeile auf einer noch nicht gespeicherten vorherigen Änderung aufbaut.

## Praxisbeispiel

Ein Auszug weist den Kauf von fünf ETF-Anteilen zu je 80 $, eine separate Depotgebühr von 2 $ sowie 4 $ Kontozinsen aus. Auf einer bestehenden Position und dem passenden Verrechnungskonto entstehen daraus ein Kauf über 400 $, eine Kontogebühr und eine Zinsgutschrift. Die erwartete Kontoveränderung beträgt −398 $. Der Client übermittelt die Zeilen in der von Ihnen geprüften Reihenfolge.

## Fehler und sichere Wiederholungen

Eine abgelehnte Vorschau nennt die betroffenen Zeilenindizes und gibt keinen Bestätigungscode zurück. Korrigieren Sie die Angaben und fordern Sie eine neue Vorschau an. Tritt beim Speichern ein Fehler auf, stellt der Batch-Handler den vorherigen Portfoliozustand wieder her. Ein bestätigter Stapel erhält eine einzelne Änderungs-ID, über die er geschlossen rückgängig gemacht werden kann. Da ein Timeout eine erfolgreiche Buchung verdecken kann, prüfen Sie vor einem erneuten Senden immer das Änderungsprotokoll und den Transaktionsverlauf. Das Tool bietet keinen generellen Dublettenschutz und keine Transaktionsgarantie über mehrere getrennte Stapel hinweg.

## Häufig gestellte Fragen

### Kann ich auch Transaktionen erfassen, die mehrere Jahre zurückliegen?

Ja, im Rahmen der Datumsregeln des Journals. Eine Transaktion darf nicht vor dem Eröffnungsdatum der jeweiligen Position liegen. Erfassen Sie zuerst den Anfangsbestand, prüfen Sie alle Daten und gleichen Sie jeden Abrechnungszeitraum ab, bevor Sie fortfahren.

### Gilt eine einzige Bestätigung für die gesamte Datei?

Sie gilt genau für einen übermittelten Stapel mit identischen Parametern. Eine umfangreiche Datei kann mehrere Stapel oder weitere Tools erfordern – jeweils mit eigener Vorschau.

Native Transaktions-Batches wurden auf dem Mac mit 1.4.64 eingeführt, LAN-Sitzungen auf iPhone und iPad mit 1.4.65. Regeln geprüft für 1.4.69.

## Weiterführende Anleitungen

- [Aktien- und Fondskäufe mit einem KI-Assistenten erfassen](https://worthtrail.app/de/guides/ai-investment-tracker/)
- [Wertpapiergeschäfte und Verrechnungskonten](https://worthtrail.app/de/mcp/tools/transactions/)
- [Dividenden und Abrechnungsabgleich](https://worthtrail.app/de/mcp/tools/income/)
- [Mit Claude Code das Portfolio abfragen und Transaktionen erfassen](https://worthtrail.app/de/guides/claude-mcp-net-worth-tracker/)
- [Aktien- und Fondstransaktionen mit Codex erfassen](https://worthtrail.app/de/guides/codex-investment-tracking/)
- [Versionsverlauf](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
