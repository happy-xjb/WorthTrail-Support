[HTML](https://worthtrail.app/de/guides/investment-performance/)

# Wertentwicklung und Ergebnis einer Position nachvollziehen

WorthTrail zeigt, was Sie heute besitzen und wie es sich im Laufe der Zeit entwickelt hat. Eröffnungskosten- und Preisgeschäfte unterstützen die kostenbasierte Berichterstattung. Tägliche Aufzeichnungen und Cashflows unterstützen den Ertragskalender und die Leistungskurve.

## Lesen Sie einen Verkauf gegen den verbleibenden Bestand

Beginnen Sie mit 10 Aktien zu einem aufgezeichneten Preis von 100 USD pro Stück. Verkaufen Sie vier Stück für jeweils 110 mit einer Verkaufsgebühr von 2. Ohne weitere Anpassungen beträgt der realisierte Gewinn 38. Es verbleiben sechs Aktien. Bei einem Kurs von 110 beträgt ihr nicht realisierter Gewinn 60. Spätere Kursänderungen wirken sich auf die offenen sechs Aktien aus.

## Finden Sie die Figuren

- Geben Sie die Eröffnungseinheiten und Kosten ein und erfassen Sie dann Käufe und Verkäufe mit den tatsächlichen Preisen und Gebühren. Ein reiner Mengenverkauf kann keinen realisierten Gewinn begründen.
- Öffnen Sie „Leistung“, um die Kostenaufschlüsselung, den Kalender oder die Periodenkurve zu überprüfen. Überprüfen Sie, ob der Datumsbereich und der Umfang mit der Frage übereinstimmen.
- Über MCP fragen Sie nach `get_cost_basis` für kalkulierte Bestände und geschlossene Ergebnisse oder `get_daily_earnings` für Kalender P&L. Verwenden Sie `get_performance` mit `range: 1M` für eine Monatsansicht.

## Getrennte Anlagerendite vom hinzugefügten Geld

Durch eine Einzahlung erhöht sich der Kontostand. Die Ertragsberechnung berücksichtigt Kapitalströme. Eine Veränderung des Nettovermögens kann auch Verbindlichkeiten und Wechselkursschwankungen umfassen. Überprüfen Sie beim Abgleich der Zahlen die Basiswährung, den Preisverlauf und den Berichtszeitraum.

## Häufig gestellte Fragen

### Warum fehlt ein Gewinn?

Bestände ohne erfasste Anschaffungskosten können dennoch einen Marktwert haben. Der Kostenbericht identifiziert Positionen mit Kosten. Eine Periodenänderung kann nicht verfügbar sein, wenn nicht genügend Verlauf vorhanden ist.

Verifiziert mit WorthTrail 1.4.69 für iOS/iPadOS 17+ und macOS 14+.

## Weiterführende Anleitungen

- [Positionen, Guthaben und Schulden über mehrere Konten hinweg verfolgen](https://worthtrail.app/de/guides/multi-account-portfolio/)
- [Aktien- und Fondsgeschäfte mit einem KI-Assistenten erfassen](https://worthtrail.app/de/guides/ai-investment-tracker/)
- [Portfolio, Wertentwicklung und Snapshots](https://worthtrail.app/de/mcp/tools/portfolio/)
- [Versionsverlauf für Portfolio und MCP](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
