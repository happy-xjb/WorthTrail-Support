[HTML](https://worthtrail.app/nl/guides/ai-investment-tracker/)

# Aandelen- en fondstransacties vastleggen met een AI-assistent

Vertel een gekoppelde assistent wat je hebt gekocht of verkocht. WorthTrail berekent het effect op je beleggingslogboek en toont een voorvertoning. Jij beslist of de transactie wordt vastgelegd. De bijgewerkte positie verschijnt naast je geldrekeningen, spaardeposito's en schulden in je nettovermogen.

## Begin bij het transactieoverzicht

Voor een aandelenaankoop heb je de positie, transactiedatum en het aantal stukken nodig. Neem ook de uitvoeringskoers en transactiekosten mee om je aankoopwaarde bij te houden. Gebruik voor een beleggingsfonds de bevestigde participaties en de uitvoerings-NAV op de bevestiging. Alleen een afgeschreven bankbedrag kan al kosten bevatten of horen bij een order die nog wordt toegewezen.

## Van één zin naar een vastgelegde transactie

- Schakel Agenttoegang in WorthTrail in en verbind je client. Laat de assistent je posities opvragen en controleer symbool, valuta en rekeningtag. Gaat het om een nieuwe belegging, leg dan eerst de beginpositie aan.
- Voor een bestaande USD-positie kun je vragen: „Leg mijn aankoop van 2 juni vast: 10 aandelen tegen $125, met $1 transactiekosten. Laat eerst de voorvertoning zien.” De agent roept `record_buy` aan met je positie-ID, aantal, koers, kosten en datum. Een gekoppelde geldrekening moet in USD luiden.
- Controleer de toename van 10 aandelen en de kosten. Bij gewone aandelen met gekoppelde afwikkeling bedraagt de uitgaande geldstroom $1.251. Keur de boeking goed in het gesprek, waarna de client de aanroep herhaalt met de bevestigingscode. Controleer de boeking met `list_transactions`.

## Aankoop en verkoop van een beleggingsfonds

Voor een bestaand CNY-fonds wordt „Koop 800 bevestigde participaties tegen een NAV van 1,25 met ¥2 kosten” omgezet naar `record_buy`. „Verkoop 300 participaties tegen een NAV van 1,30, kosten ¥1” wordt `record_sell`. Geef steeds de werkelijke uitvoeringsdatum op. Je kunt beide los controleren of één gezamenlijke batchvoorvertoning opvragen. Voor een verkoop moet je op de transactiedatum voldoende participaties in bezit hebben.

## Veelgestelde vragen

### Kan mijn assistent een schermafbeelding uitlezen?

Dat hangt af van de client en het bestandsformaat. Laat de assistent een concepttabel maken en onleesbare velden markeren. WorthTrail MCP ontvangt gestructureerde parameters. Voor het rechtstreeks aanmaken van posities heeft de app een eigen lokale schermafbeelding-import op het apparaat.

### Wordt er een echte beursorder geplaatst?

Nee. De wijziging werkt uitsluitend je persoonlijke logboek bij. Koersen worden onafhankelijk ververst. Brokerinloggegevens en orderroutering vallen buiten deze werkwijze.

Native transactiebatches verschenen op de Mac in 1.4.64; LAN-sessies op iPhone en iPad volgden in 1.4.65. Regels gecontroleerd voor 1.4.69.

## Gerelateerde gidsen

- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Een afschrift met historische transacties in één gecontroleerde batch vastleggen](https://worthtrail.app/nl/guides/bulk-investment-transactions/)
- [Begrijp wat je posities en rendement heeft veranderd](https://worthtrail.app/nl/guides/investment-performance/)
- [Beleggingstransacties en geldrekeningen](https://worthtrail.app/nl/mcp/tools/transactions/)
- [Versiegeschiedenis](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
