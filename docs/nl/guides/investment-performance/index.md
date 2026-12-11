[HTML](https://worthtrail.app/nl/guides/investment-performance/)

# Veranderingen in posities en rendement verklaren

WorthTrail laat zien wat u vandaag bezit en hoe het in de loop van de tijd heeft gepresteerd. Openingskosten en geprijsde transacties ondersteunen rapportage op basis van kosten. Dagelijkse gegevens en kasstromen ondersteunen de winstkalender en prestatiecurve.

## Lees een verkoop tegen het resterende belang

Begin met 10 aandelen tegen een geregistreerde kostprijs van $100 elk. Verkoop er vier voor $110 elk met een verkoopvergoeding van $2. Zonder andere aanpassingen bedraagt de gerealiseerde winst $38. Er blijven zes aandelen over. Bij een koers van $110 bedraagt hun ongerealiseerde winst $60. Latere koerswijzigingen zijn van invloed op de open zes aandelen.

## Zoek de cijfers

- Voer de openingseenheden en kosten in en registreer vervolgens de aankopen en verkopen met de werkelijke prijzen en vergoedingen. Een verkoop op basis van alleen kwantiteit kan geen gerealiseerde winst opleveren.
- Open Prestaties om de kostenspecificatie, kalender- of periodecurve te bekijken. Controleer of het datumbereik en het bereik overeenkomen met de vraag.
- Vraag via MCP naar `get_cost_basis` voor begroot holdings en gesloten resultaten, of `get_daily_earnings` voor kalender P&L. Gebruik `get_performance` met `range: 1M` voor een maandoverzicht.

## Afzonderlijk beleggingsrendement van toegevoegd geld

Een storting verhoogt het rekeningsaldo. Bij de winstberekening wordt rekening gehouden met kapitaalstromen. Een verandering in het vermogen kan ook verplichtingen en wisselkoersschommelingen omvatten. Controleer de basisvaluta, prijsgeschiedenis en rapportageperiode bij het afstemmen van cijfers.

## Veelgestelde vragen

### Waarom ontbreekt er een winst?

Bezittingen zonder geregistreerde kosten kunnen nog steeds een marktwaarde hebben. Het kostenrapport identificeert posities met kosten. Een periodewijziging kan niet beschikbaar zijn als er onvoldoende historie is.

Geverifieerd met WorthTrail 1.4.69 voor iOS/iPadOS 17+ en macOS 14+.

## Gerelateerde handleidingen

- [Posities, geldsaldi en schulden over meerdere rekeningen bekijken](https://worthtrail.app/nl/guides/multi-account-portfolio/)
- [Aandelen- en fondstransacties vastleggen met een AI-assistent](https://worthtrail.app/nl/guides/ai-investment-tracker/)
- [Portefeuille, rendement en snapshots](https://worthtrail.app/nl/mcp/tools/portfolio/)
- [Versiegeschiedenis van de portefeuille en MCP](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
