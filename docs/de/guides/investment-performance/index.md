[HTML](https://worthtrail.app/de/guides/investment-performance/)

# Verstehen, wie sich Ihre Bestände und Renditen entwickelt haben

WorthTrail zeigt, was Sie heute besitzen und wie sich Ihr Portfolio über die Zeit entwickelt hat. Erfasste Einstandskosten und bepreiste Transaktionen bilden die Grundlage für die Kostenbasis-Auswertung; tägliche Verläufe und Cashflows speisen GuV-Kalender und Performancekurve.

## Einen Teilverkauf gegenüber dem Restbestand nachvollziehen

Angenommen, Sie starten mit 10 Aktien zu einem erfassten Einstandskurs von je 100 $ und verkaufen vier Stück zu je 110 $ bei 2 $ Verkaufsgebühr. Ohne weitere Anpassungen beträgt der realisierte Gewinn 38 $. Es verbleiben sechs Aktien; bei einem Kurs von 110 $ liegt deren nicht realisierter Buchgewinn bei 60 $. Künftige Kursbewegungen wirken sich nur noch auf die sechs offenen Aktien aus.

## Die Kennzahlen abrufen

- Erfassen Sie Anfangsbestand und Einstandskosten und buchen Sie anschließende Käufe und Verkäufe mit den tatsächlichen Kursen und Gebühren. Ein reiner Stückzahlverkauf ohne Preis kann keinen realisierten Gewinn ermitteln.
- Öffnen Sie den Bereich Wertentwicklung, um Kostenaufschlüsselung, GuV-Kalender oder Renditekurve zu prüfen. Achten Sie darauf, dass Zeitraum und Auswahl zu Ihrer Fragestellung passen.
- Über MCP rufen Sie mit `get_cost_basis` alle Positionen mit Kostenbasis sowie geschlossene Ergebnisse ab, oder mit `get_daily_earnings` die kalendarische GuV. Mit `get_performance` und `range: 1M` erhalten Sie die Monatsansicht.

## Anlagerendite von Einzahlungen trennen

Eine Einzahlung erhöht zwar den Kontostand, die Ertragsberechnung bereinigt jedoch um Kapitalflüsse. Veränderungen des Nettovermögens können zudem Verbindlichkeiten und Wechselkurseffekte enthalten. Prüfen Sie beim Abgleich stets Basiswährung, Kurshistorie und Berichtszeitraum.

## Häufig gestellte Fragen

### Warum wird für eine Position kein Gewinn angezeigt?

Positionen ohne hinterlegte Einstandskosten haben zwar einen Marktwert, erscheinen im Kostenbericht jedoch nur mit erfasster Kostenbasis. Zudem kann eine Periodenveränderung fehlen, wenn noch nicht genügend historische Daten vorliegen.

Geprüft mit WorthTrail 1.4.69 für iOS/iPadOS 17+ und macOS 14+.

## Weiterführende Anleitungen

- [Depots, Verrechnungskonten und Verbindlichkeiten gebündelt überblicken](https://worthtrail.app/de/guides/multi-account-portfolio/)
- [Aktien- und Fondskäufe mit einem KI-Assistenten erfassen](https://worthtrail.app/de/guides/ai-investment-tracker/)
- [Portfolio, Wertentwicklung und Snapshots](https://worthtrail.app/de/mcp/tools/portfolio/)
- [Versionsverlauf](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
