[HTML](https://worthtrail.app/da/guides/investment-performance/)

# Forstå, hvad der ændrede dine beholdninger og dit afkast

WorthTrail viser, hvad du ejer i dag, og hvordan det har udviklet sig over tid. Åbningskostpris og prissatte handler danner grundlag for kostprisrapportering, mens daglige opgørelser og kapitalstrømme driver Afkastkalenderen og afkastkurven.

## Forstå et delsalg i forhold til restbeholdningen

Start med 10 aktier til en registreret anskaffelsespris på 100 $ pr. stk. Sælg fire til 110 $ pr. stk. med 2 $ i salgsgebyr. Uden andre reguleringer er den realiserede gevinst 38 $. Der er seks aktier tilbage; ved en kurs på 110 $ er deres urealiserede gevinst 60 $. Efterfølgende kursudsving påvirker kun de seks åbne aktier.

## Find tallene

- Indtast åbningsantal og anskaffelsespris, og registrer køb og salg med de faktiske kurser og gebyrer. Et salg uden pris (kun antal) kan ikke beregne en realiseret gevinst.
- Åbn Afkast for at gennemgå kostprisoversigt, Afkastkalender eller periodekurve. Tjek, at datointerval og afgrænsning passer til dit spørgsmål.
- Via MCP kan du hente `get_cost_basis` for positioner med kostpris og lukkede resultater, eller `get_daily_earnings` for kalenderafkast. Brug `get_performance` med `range: 1M` for en månedsvisning.

## Adskil investeringsafkast fra nye indbetalinger

En indbetaling øger kontosaldoen, men afkastberegningen korrigerer for kapitalstrømme. En ændring i nettoformuen kan også afspejle gæld og valutakursudsving. Kontroller altid basisvaluta, kurshistorik og rapporteringsperiode ved afstemning.

## Ofte stillede spørgsmål

### Hvorfor mangler et gevinsttal?

Beholdninger uden registreret anskaffelsespris kan stadig have en markedsværdi, men kostprisrapporten medtager kun positioner med kostpris. En periodeændring kan også mangle, hvis der endnu ikke er tilstrækkelig historik.

Verificeret med WorthTrail 1.4.69 til iOS/iPadOS 17+ og macOS 14+.

## Relaterede guides

- [Se beholdninger hos flere mæglere samlet med kontanter og gæld](https://worthtrail.app/da/guides/multi-account-portfolio/)
- [Registrer aktie- og fondshandler med en AI-assistent](https://worthtrail.app/da/guides/ai-investment-tracker/)
- [Portefølje, afkast og snapshots](https://worthtrail.app/da/mcp/tools/portfolio/)
- [Versionshistorik](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
