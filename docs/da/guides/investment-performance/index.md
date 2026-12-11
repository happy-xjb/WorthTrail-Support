[HTML](https://worthtrail.app/da/guides/investment-performance/)

# Forstå ændringer i beholdninger og afkast

WorthTrail viser, hvad du ejer i dag, og hvordan det klarede sig over tid. Åbningsomkostninger og prissatte handler understøtter omkostningsbaseret rapportering. Daglige rekorder og pengestrømme understøtter indtjeningskalenderen og præstationskurven.

## Læs et salg mod den resterende beholdning

Start med 10 aktier til en registreret pris på $100 hver. Sælg fire for $110 hver med et $2 salgsgebyr. Uden andre justeringer er den realiserede gevinst $38. Seks aktier er tilbage. Ved en kurs på $110 er deres urealiserede gevinst $60. Senere kursændringer påvirker de åbne seks aktier.

## Find figurerne

- Indtast åbningsenhederne og omkostningerne, og notér derefter køb og salg med de faktiske priser og gebyrer. Et kvantumssalg kan ikke etablere en realiseret gevinst.
- Åbn Performance for at gennemgå omkostningsopdelingen, kalenderen eller periodekurven. Tjek, at datointervallet og omfanget matcher spørgsmålet.
- Gennem MCP spørg om `get_cost_basis` for omkostningsberegnet beholdninger og lukkede resultater, eller `get_daily_earnings` for kalender P&L. Brug `get_performance` med `range: 1M` for en månedlig visning.

## Adskil investeringsafkast fra tilføjede penge

Et indskud hæver saldoen på kontoen. Indtjeningsberegningen justerer for kapitalstrømme. En ændring i nettoformuen kan også omfatte forpligtelser og valutakursbevægelser. Tjek basisvaluta, prishistorik og rapporteringsperiode ved afstemning af tal.

## Ofte stillede spørgsmål

### Hvorfor mangler der en gevinst?

Beholdninger uden en bogført omkostning kan stadig have en markedsværdi. Omkostningsrapporten identificerer positioner med omkostninger. En periodeændring kan være utilgængelig, når der ikke er tilstrækkelig historie.

Verificeret med WorthTrail 1.4.69 for iOS/iPadOS 17+ og macOS 14+.

## Relaterede vejledninger

- [Få overblik over beholdninger, kontosaldi og gæld på tværs af konti](https://worthtrail.app/da/guides/multi-account-portfolio/)
- [Registrer aktie- og fondshandler med en AI-assistent](https://worthtrail.app/da/guides/ai-investment-tracker/)
- [Portefølje, afkast og snapshots](https://worthtrail.app/da/mcp/tools/portfolio/)
- [Versionshistorik for porteføljen og MCP](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
