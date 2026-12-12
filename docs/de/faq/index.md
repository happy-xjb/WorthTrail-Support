[HTML](https://worthtrail.app/de/faq/)

Fakten & Antworten

# Häufig gestellte Fragen

Antworten zum Nettovermögen, zu Depotbuchungen, Datenschutz und zur optionalen lokalen MCP-Verbindung.

## Wie fasse ich mehrere Depots und Bankkonten zusammen?

Kennzeichnen Sie Positionen und Guthaben nach Konto. Das Nettovermögen fasst Vermögenswerte abzüglich Verbindlichkeiten in der Basiswährung zusammen.

## Kann ich Aktien- und Fondsgeschäfte erfassen?

Ja. Erfassen Sie Stückzahl, Ausführungskurs und Gebühren, um Anschaffungskosten sowie realisierte und nicht realisierte Gewinne und Verluste zu verfolgen.

## Kann ein KI-Assistent Buchungen vorbereiten?

Ein kompatibler MCP-Client kann aus Ihren Angaben einen Buchungsentwurf erstellen und zur Prüfung vorlegen.

## Sind Stapelbuchungen möglich?

Unterstützte Käufe, Verkäufe und Kontobewegungen lassen sich in Stapeln mit bis zu 100 Zeilen prüfen und bestätigen.

## Wie trage ich ältere Geschäfte nach?

Erfassen Sie zuerst Anfangsbestände und Guthaben. Ergänzen Sie dann datierte Abrechnungen. Für aktuelle Positionen gibt es CSV- und lokalen Screenshot-Import.

## Kann ich Claude oder Codex verwenden?

Ja. Verbinden Sie einen kompatiblen Client per MCP. Rufen Sie zuerst das Depot ab und prüfen Sie den Buchungsentwurf.

## Muss ich KI-Buchungen bestätigen?

Der Zugriff ist standardmäßig lesend. Bei freigegebenen Schreibrechten folgt auf die Vorschau eine Bestätigung.

## Brauche ich einen eigenen Server?

Nein. Der MCP-Dienst ist auf dem Mac integriert. Auf iPhone und iPad ist eine Sitzung im lokalen Netzwerk möglich, solange die App im Vordergrund ist.

## Muss ich ein Bank- oder Brokerkonto mit WorthTrail verbinden?

Nein. WorthTrail wurde bewusst ohne Bank-Login und ohne Plaid entwickelt. Sie erfassen Bestände, Bargeld, Festgeld und Verbindlichkeiten direkt, während öffentliche Marktkurse und Wechselkurse automatisch aktualisiert werden.

## Wo werden meine Portfoliodaten gespeichert?

Ihre Daten werden lokal mittels Apple SwiftData auf Ihrem Gerät gespeichert. Die optionale Synchronisierung nutzt ausschließlich Ihre private Apple iCloud-Datenbank (CloudKit). Der Entwickler betreibt keinen Server, der Ihr Portfolio empfängt oder einsieht, und die App enthält weder Werbung noch Analyse-SDKs.

## Wie funktioniert die Preisgestaltung? Gibt es einen Einmalkauf?

Ja. Die kostenlose Version umfasst alle Funktionen für bis zu 10 Positionen (Vermögenswerte, Verrechnungskonten und Verbindlichkeiten zusammen). WorthTrail Pro entfernt lediglich das 10-Positionen-Limit: US$2.99/Monat, US$19.99/Jahr oder US$49.99 einmalig. US-Referenzpreise. Die App-Store-Preise können je nach Region, Wechselkurs und Steuern abweichen. Maßgeblich ist der im App Store angezeigte Preis.

## Welche Anlageklassen und Märkte werden unterstützt?

WorthTrail erfasst weltweite Aktien (USA, Europa, HK, CN, TW u. a.), ETFs, Investmentfonds, Kryptowährungen, Optionen, Festgeld und Termingeld, Bargeld, manuell bewertete Vermögenswerte (Immobilien, Gold, Anleihen, Beteiligungen) sowie Verbindlichkeiten (Immobilienkredite, Darlehen, Kreditkarten). Alle Währungen werden automatisch in Ihre Hauptwährung umgerechnet.

## Welche Marktdatenquellen nutzt WorthTrail?

Unter Einstellungen > Datenquellen können Sie Datenquellen frei aktivieren, deaktivieren und priorisieren, darunter Yahoo Finance, Webull, Binance, OKX, Sina Finance, TWSE und ExchangeRate-API. An aktivierte Anbieter werden nur die nötigen Symbole und Währungen gesendet.

## Unterstützt WorthTrail Dividenden, FIRE und Rebalancing?

Ja. WorthTrail umfasst einen Dividendenkalender mit Ex-Tagen und Nettoeinkünften nach Steuern, Dividendenwachstum und Konzentrationsanalysen, ein FIRE-Dashboard (Ziel, Deckungsgrad, Zieldatum und Reichweite bis zum Planalter), Sparpläne, Aktiensplits sowie einen Rebalancing-Rechner für Zielgewichtungen.

## Wie funktioniert der lokale MCP-Server auf Mac, iPhone und iPad?

WorthTrail enthält auf Mac, iPhone und iPad einen optionalen lokalen Streamable-HTTP-MCP-Server mit Apple-Schlüsselbund-Bearer-Token für Claude Code oder Codex. Auf dem Mac lauscht er lokal unter `http://127.0.0.1:47821/mcp`; auf iPhone und iPad läuft er als Vordergrund-LAN-Sitzung im privaten WLAN oder persönlichen Hotspot (`http://<lokale-IP>:47821/mcp`), sodass KI-Agenten auf einem Windows- oder Mac-Computer direkt verbinden können. Schreibaktionen sind standardmäßig deaktiviert und erfordern immer Vorschau + Bestätigungscode. Siehe [Lokale MCP-Anleitung](https://worthtrail.app/de/mcp/).

## Kann ich meine Daten exportieren oder lokal sichern?

Ja. Sie können passwortverschlüsselte lokale Backups exportieren (und jederzeit wiederherstellen) sowie Excel-Arbeitsmappen (`.xlsx`) und PDF-Berichte erstellen.

## Welche Plattformen werden unterstützt?

WorthTrail ist für iPhone, iPad und Mac im [Apple App Store](https://apps.apple.com/app/id6777620163) erhältlich und in 44 Sprachen lokalisiert. Android- und Web-Versionen werden derzeit nicht angeboten.

Aktualisiert am 2026-12-12
