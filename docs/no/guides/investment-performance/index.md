[HTML](https://worthtrail.app/no/guides/investment-performance/)

# Forstå hva som endret beholdningene og avkastningen din

WorthTrail viser hva du eier i dag og hvordan det har utviklet seg over tid. Åpningskostpris og prisede handler gir grunnlag for kostprisrapportering, mens daglige tall og kontantstrømmer driver P&L-kalenderen og avkastningskurven.

## Forstå et salg mot gjenværende beholdning

Start med 10 aksjer til en registrert kostpris på 100 $ per stykk. Selg fire til 110 $ per stykk med 2 $ i salgsgebyr. Uten andre justeringer er realisert gevinst 38 $. Seks aksjer gjenstår; ved en kurs på 110 $ er deres urealiserte gevinst 60 $. Senere kursendringer påvirker kun de seks åpne aksjene.

## Finn tallene

- Legg inn åpningsantall og kostpris, og registrer kjøp og salg med faktiske kurser og gebyrer. Et salg med bare antall uten pris kan ikke beregne realisert gevinst.
- Åpne Avkastning for å se kostnadsfordeling, P&L-kalender eller periodekurve. Kontroller at datointervall og utvalg samsvarer med spørsmålet ditt.
- Via MCP ber du om `get_cost_basis` for beholdninger med kostpris og lukkede resultater, eller `get_daily_earnings` for kalender-P&L. Bruk `get_performance` med `range: 1M` for månedsvisning.

## Skill investeringsavkastning fra nye innskudd

Et innskudd øker kontosaldoen, men avkastningsberegningen justerer for kapitalstrømmer. En endring i nettoformuen kan også inkludere gjeld og valutakursendringer. Kontroller alltid basisvaluta, kurshistorikk og rapporteringsperiode når du avstemmer tall.

## Ofte stilte spørsmål

### Hvorfor mangler en gevinst?

Beholdninger uten registrert kostpris har likevel markedsverdi, men kostprisrapporten viser bare posisjoner med kostpris. En periodeendring kan også være utilgjengelig hvis historikken er for kort.

Verifisert med WorthTrail 1.4.69 for iOS/iPadOS 17+ og macOS 14+.

## Relaterte guider

- [Se beholdninger hos flere meglere samlet med kontanter og gjeld](https://worthtrail.app/no/guides/multi-account-portfolio/)
- [Registrer aksje- og fondshandler med en AI-assistent](https://worthtrail.app/no/guides/ai-investment-tracker/)
- [Portefølje, avkastning og snapshots](https://worthtrail.app/no/mcp/tools/portfolio/)
- [Versjonshistorikk](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
