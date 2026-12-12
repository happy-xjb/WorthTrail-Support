[HTML](https://worthtrail.app/nl/guides/investment-performance/)

# Begrijp wat je posities en rendement heeft veranderd

WorthTrail laat zien wat je vandaag bezit en hoe je portefeuille zich door de tijd heen ontwikkelde. Begin-aankoopwaarden en geprijsde transacties voeden de kostenbasisrapportage; dagelijkse cijfers en kasstromen ondersteunen de resultatenkalender en rendementsgrafiek.

## Een verkoop afzetten tegen het resterende bezit

Stel: je begint met 10 aandelen met een vastgelegde aankoopkoers van $100 per stuk. Je verkoopt er vier tegen $110 per stuk met $2 verkoopkosten. Zonder verdere correcties is de gerealiseerde winst $38. Er blijven zes aandelen over; tegen een koers van $110 is hun ongerealiseerde winst $60. Latere koersschommelingen werken alleen door op de zes openstaande aandelen.

## De cijfers terugvinden

- Voer de beginhoeveelheid en aankoopwaarde in en leg aankopen en verkopen vast met de werkelijke koersen en kosten. Een verkoop met alleen een aantal levert geen gerealiseerde winst op.
- Open Prestaties om de kostenverdeling, resultatenkalender of rendementsgrafiek te bekijken. Controleer of periode en selectie aansluiten op je vraag.
- Vraag via MCP `get_cost_basis` op voor posities met aankoopwaarde en afgesloten resultaten, of `get_daily_earnings` voor de kalender-P&L. Gebruik `get_performance` met `range: 1M` voor een maandoverzicht.

## Beleggingsrendement scheiden van eigen inleg

Een storting verhoogt het rekeningsaldo, maar de rendementsberekening corrigeert voor kapitaalstromen. Een verandering in je nettovermogen kan daarnaast schulden en wisselkoerseffecten bevatten. Controleer bij het aansluiten van cijfers altijd de basisvaluta, koershistorie en rapportageperiode.

## Veelgestelde vragen

### Waarom ontbreekt een winstcijfer?

Posities zonder vastgelegde aankoopwaarde hebben wel een marktwaarde, maar alleen posities met kostenbasis verschijnen in het kostenrapport. Een periodeverandering kan ontbreken als er nog onvoldoende historie is.

Gecontroleerd met WorthTrail 1.4.69 voor iOS/iPadOS 17+ en macOS 14+.

## Gerelateerde gidsen

- [Bekijk beleggingen bij verschillende brokers naast spaargeld en schulden](https://worthtrail.app/nl/guides/multi-account-portfolio/)
- [Aandelen- en fondstransacties vastleggen met een AI-assistent](https://worthtrail.app/nl/guides/ai-investment-tracker/)
- [Portefeuille, prestaties en snapshots](https://worthtrail.app/nl/mcp/tools/portfolio/)
- [Versiegeschiedenis](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
