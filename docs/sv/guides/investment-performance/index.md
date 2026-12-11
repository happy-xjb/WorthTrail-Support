[HTML](https://worthtrail.app/sv/guides/investment-performance/)

# Förstå förändringar i innehav och avkastning

WorthTrail visar vad du äger idag och hur det fungerade över tid. Öppningskostnad och prissatta affärer stödjer kostnadsbaserad rapportering. Dagliga rekord och kassaflöden stödjer resultatkalendern och resultatkurvan.

## Läs en försäljning mot det återstående innehavet

Börja med 10 aktier till en registrerad kostnad av $100 vardera. Sälj fyra för $110 vardera med en $2 försäljningsavgift. Utan andra justeringar är den realiserade vinsten $38. Sex aktier återstår. Vid en kurs på $110 är deras orealiserade vinst $60. Senare kursändringar påverkar de öppna sex aktierna.

## Hitta figurerna

- Ange öppningsenheter och kostnad, registrera sedan köp och sälj med de faktiska priserna och avgifterna. En försäljning av enbart kvantitet kan inte fastställa en realiserad vinst.
- Öppna Prestanda för att granska kostnadsuppdelningen, kalendern eller periodkurvan. Kontrollera att datumintervallet och omfattningen matchar frågan.
- Begär genom MCP om `get_cost_basis` för kostnadsberäkning av innehav och stängda resultat, eller `get_daily_earnings` för kalender P&L. Använd `get_performance` med `range: 1M` för en månadsvy.

## Separat investeringsavkastning från pengar som läggs till

En insättning höjer kontosaldot. Resultatberäkningen justerar för kapitalflöden. En förändring i nettoförmögenhet kan också innefatta skulder och valutakursförändringar. Kontrollera basvaluta, prishistorik och rapporteringsperiod vid avstämning av siffror.

## Vanliga frågor

### Varför saknas en vinst?

Innehav utan bokförd kostnad kan fortfarande ha ett marknadsvärde. Kostnadsrapporten identifierar positioner med kostnad. En periodändring kan vara otillgänglig när det inte finns tillräckligt med historik.

Verifierad med WorthTrail 1.4.69 för iOS/iPadOS 17+ och macOS 14+.

## Relaterade guider

- [Se innehav, likvida medel och skulder på flera konton](https://worthtrail.app/sv/guides/multi-account-portfolio/)
- [Registrera aktie- och fondaffärer med en AI-assistent](https://worthtrail.app/sv/guides/ai-investment-tracker/)
- [Portfölj, avkastning och snapshots](https://worthtrail.app/sv/mcp/tools/portfolio/)
- [Versionshistorik för portföljen och MCP](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
