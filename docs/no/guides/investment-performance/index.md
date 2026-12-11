[HTML](https://worthtrail.app/no/guides/investment-performance/)

# Forstå endringer i beholdning og avkastning

WorthTrail viser hva du eier i dag og hvordan det presterte over tid. Åpningskostnad og prissatte handler støtter kostnadsbasert rapportering. Daglige poster og kontantstrømmer støtter inntjeningskalenderen og resultatkurven.

## Les et salg mot den gjenværende beholdningen

Start med 10 aksjer til en registrert pris på $100 hver. Selg fire for $110 hver med en $2 salgsavgift. Uten andre justeringer er den realiserte gevinsten $38. Seks aksjer gjenstår. Ved en kurs på $110 er deres urealiserte gevinst $60. Senere kursendringer påvirker de seks åpne aksjene.

## Finn figurene

- Angi åpningsenhetene og kostnadene, og registrer deretter kjøp og salg med de faktiske prisene og gebyrene. Et mengdesalg kan ikke etablere en realisert gevinst.
- Åpne Ytelse for å se kostnadsoversikten, kalenderen eller periodekurven. Sjekk at datoperioden og omfanget samsvarer med spørsmålet.
- Gjennom MCP be om `get_cost_basis` for kostnadsberegnet beholdning og lukkede resultater, eller `get_daily_earnings` for kalender P&L. Bruk `get_performance` med `range: 1M` for en månedlig visning.

## Separat investeringsavkastning fra penger lagt til

Et innskudd øker kontosaldoen. Inntjeningsberegningen justerer for kapitalstrømmer. En endring i nettoformuen kan også inkludere forpliktelser og valutakursbevegelser. Sjekk basisvaluta, prishistorikk og rapporteringsperiode ved avstemming av tall.

## Ofte stilte spørsmål

### Hvorfor mangler en gevinst?

Beholdninger uten bokført kostnad kan fortsatt ha markedsverdi. Kostnadsrapporten identifiserer posisjoner med kostnad. En periodeendring kan være utilgjengelig når det ikke er tilstrekkelig historikk.

Verifisert med WorthTrail 1.4.69 for iOS/iPadOS 17+ og macOS 14+.

## Relaterte veiledninger

- [Se beholdninger, kontosaldoer og gjeld på tvers av kontoer](https://worthtrail.app/no/guides/multi-account-portfolio/)
- [Registrer aksje- og fondshandler med en KI-assistent](https://worthtrail.app/no/guides/ai-investment-tracker/)
- [Portefølje, avkastning og øyeblikksbilder](https://worthtrail.app/no/mcp/tools/portfolio/)
- [Versjonshistorikk for porteføljen og MCP](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
