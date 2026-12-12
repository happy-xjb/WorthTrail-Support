[HTML](https://worthtrail.app/de/guides/ai-investment-tracker/)

# Aktien- und Fondskäufe mit einem KI-Assistenten erfassen

Sagen Sie einem verbundenen Assistenten, was Sie gekauft oder verkauft haben. WorthTrail berechnet die Auswirkung auf Ihr Anlagejournal und liefert eine Vorschau. Sie entscheiden, ob die Buchung übernommen wird. Die aktualisierte Position erscheint neben Ihren Verrechnungskonten, Festgeldern und Verbindlichkeiten im Nettovermögen.

## Mit der Abrechnung beginnen

Für einen Aktienkauf benötigen Sie die Position, das Handelsdatum und die Stückzahl. Geben Sie Ausführungskurs und Ordergebühr an, um den Einstandskurs nachzuverfolgen. Bei einem Investmentfonds verwenden Sie die bestätigten Anteile und den Rücknahme- bzw. Ausgabekurs (NAV) laut Abrechnung. Ein reiner Bankabbuchungsbetrag kann bereits Gebühren enthalten oder zu einer noch offenen Order gehören.

## Von einem Satz zur gebuchten Transaktion

- Aktivieren Sie den Agent-Zugriff in WorthTrail und verbinden Sie Ihren Client. Lassen Sie sich zunächst die Positionen auflisten und gleichen Sie Symbol, Währung und Kontotag ab. Handelt es sich um eine neue Position, legen Sie zuerst den Anfangsbestand an.
- Für eine bestehende USD-Position können Sie beispielsweise schreiben: „Erfasse meinen Kauf vom 2. Juni über 10 Aktien zu 125 $ mit 1 $ Gebühr. Zeig mir zuerst die Vorschau.“ Der Agent ruft `record_buy` mit Positions-ID, Stückzahl, Kurs, Gebühr und Datum auf. Ein verknüpftes Verrechnungskonto muss in USD geführt werden.
- Prüfen Sie den Zugang von 10 Aktien und die Gebühr. Bei Stammaktien mit verknüpfter Abrechnung beträgt der Mittelabfluss 1.251 $. Bestätigen Sie den Vorgang im Chat – der Client sendet den Aufruf anschließend mit dem Bestätigungscode erneut. Kontrollieren Sie die Buchung mit `list_transactions`.

## Fondskauf und Fondsrückgabe

Bei einem bestehenden CNY-Fonds entspricht „Kaufe 800 bestätigte Anteile zum NAV von 1,25 mit 2 ¥ Gebühr“ dem Tool `record_buy`. „Verkaufe 300 Anteile zum NAV von 1,30 mit 1 ¥ Gebühr“ entspricht `record_sell`. Geben Sie jeweils das tatsächliche Ausführungsdatum an. Sie können beide Buchungen einzeln prüfen oder eine gemeinsame Sammelvorschau anfordern. Für einen Verkauf müssen am Handelstag ausreichend Anteile vorhanden sein.

## Häufig gestellte Fragen

### Kann mein Assistent einen Screenshot auslesen?

Das hängt vom verwendeten Client und Dateiformat ab. Lassen Sie ihn eine Entwurfstabelle extrahieren und unleserliche Felder markieren. WorthTrail MCP verarbeitet strukturierte Parameter. Für das direkte Anlegen von Beständen aus Screenshots bietet die App einen eigenen lokalen Screenshot-Import direkt auf dem Gerät.

### Wird dadurch eine echte Börsenorder ausgelöst?

Nein. Die Änderung aktualisiert ausschließlich Ihr persönliches Anlagejournal. Marktpreise aktualisieren sich unabhängig davon. Broker-Logins und Orderweiterleitung sind nicht Teil dieses Ablaufs.

Native Transaktions-Batches wurden auf dem Mac mit 1.4.64 eingeführt, LAN-Sitzungen auf iPhone und iPad mit 1.4.65. Regeln geprüft für 1.4.69.

## Weiterführende Anleitungen

- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Historische Abrechnungen in einem geprüften Stapel erfassen](https://worthtrail.app/de/guides/bulk-investment-transactions/)
- [Verstehen, wie sich Ihre Bestände und Renditen entwickelt haben](https://worthtrail.app/de/guides/investment-performance/)
- [Wertpapiergeschäfte und Verrechnungskonten](https://worthtrail.app/de/mcp/tools/transactions/)
- [Versionsverlauf](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
