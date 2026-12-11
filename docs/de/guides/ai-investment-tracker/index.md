[HTML](https://worthtrail.app/de/guides/ai-investment-tracker/)

# Aktien- und Fondsgeschäfte mit einem KI-Assistenten erfassen

Teilen Sie einem vernetzten Assistenten mit, was Sie gekauft oder verkauft haben. WorthTrail findet den Effekt in Ihrem Investitionsjournal und gibt eine Vorschau zurück. Sie entscheiden, ob Sie es aufnehmen möchten. Der daraus resultierende Bestand befindet sich neben Ihrem Bargeld, Ihren Einlagen und Schulden im Nettovermögen.

## Beginnen Sie mit der Handelsbestätigung

Für einen Aktienkauf benötigen Sie den Anlagebestand, das Handelsdatum und die Anzahl der Aktien. Geben Sie den Ausführungspreis und die Provision an, um die Kosten zu verfolgen. Verwenden Sie für einen Investmentfonds die bestätigten Einheiten und den Handel NAV auf der Bestätigung. Ein allein von Ihrer Bank abgebuchter Betrag kann eine Gebühr enthalten oder eine Bestellung abdecken, die noch auf die Zuteilung wartet.

## Von einem Satz bis zu einem aufgezeichneten Handel

- Aktivieren Sie Agent-Zugriff in WorthTrail und verbinden Sie Ihren Client. Bitten Sie es, Positionen aufzulisten. Passen Sie das Symbol, die Währung und das Konto-Tag an. Wenn es sich um einen neuen Bestand handelt, legen Sie zunächst dessen Eröffnungsposition fest.
- Versuchen Sie für eine bestehende USD-Position: „Zeichnen Sie meinen Kauf von 10 Aktien zu 125 $ mit einer Provision von 1 $ im Juni 2 auf. Zeigen Sie mir zuerst die Vorschau.“ Der Agent verwendet `record_buy` mit Ihrer Bestands-ID, Menge, Preis, Gebühr und Datum. Ein verknüpftes Geldkonto muss in USD sein.
- Überprüfen Sie die 10-Aktienerhöhung und die Gebühr. Bei Stammaktien und verbundener Abwicklung beträgt der Mittelabfluss 1,251. Stimmen Sie dem Gespräch zu. Die Clientanwendung wiederholt den Anruf mit dem Bestätigungscode. Überprüfen Sie den Eintrag mit `list_transactions`.

## Ein Kauf von Fondsanteilen und eine Rücknahme

Für einen bestehenden CNY-Fonds entspricht „Abonnieren von 800 bestätigten Einheiten zu NAV 1.25, mit einer Gebühr von ¥2“ `record_buy`. „Einlösen von 300 Einheiten zu NAV 1.30, Gebühr ¥1“ entspricht `record_sell`. Geben Sie die tatsächlichen Ausführungstermine an. Sehen Sie sich diese separat an oder fordern Sie eine Chargenvorschau an. Für den Verkauf sind ausreichende Einheiten am Handelstag erforderlich.

## Häufig gestellte Fragen

### Kann mein Assistent einen Screenshot lesen?

Das hängt von der Client-Anwendung und dem Dateiformat ab. Bitten Sie es, eine Entwurfstabelle zu extrahieren und nicht lesbare Felder zu kennzeichnen. WorthTrail MCP empfängt strukturierte Argumente. Der separate Screenshot-Importer der App auf dem Gerät erstellt Bestände.

### Gibt es eine Live-Bestellung auf?

Nein. Die Änderung aktualisiert Ihr persönliches Hauptbuch. Angebote können unabhängig aktualisiert werden. Ein Broker-Login und eine Order-Routing-Verbindung liegen außerhalb dieses Workflows.

Native Transaktionsstapel kamen im Jahr 1.4.64 auf dem Mac an. iPhone und iPad LAN-Sitzungen kamen in 1.4.65 an. Regeln gegen 1.4.69 geprüft.

## Weiterführende Anleitungen

- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Historische Wertpapiergeschäfte aus einer Abrechnung gesammelt erfassen](https://worthtrail.app/de/guides/bulk-investment-transactions/)
- [Wertentwicklung und Ergebnis einer Position nachvollziehen](https://worthtrail.app/de/guides/investment-performance/)
- [Wertpapiergeschäfte und Kontobuchungen](https://worthtrail.app/de/mcp/tools/transactions/)
- [Versionsverlauf für Portfolio und MCP](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
