[HTML](https://worthtrail.app/sv/guides/investment-performance/)

# Förstå vad som förändrade dina innehav och din avkastning

WorthTrail visar vad du äger i dag och hur det har utvecklats över tid. Ingående anskaffningsvärde och prissatta affärer ligger till grund för kostnadsrapporteringen, medan dagliga värden och kapitalflöden driver Resultatkalendern och avkastningskurvan.

## Läsa en försäljning mot återstående innehav

Börja med 10 aktier till ett registrerat anskaffningsvärde på 100 $ styck. Sälj fyra för 110 $ styck med 2 $ i försäljningsavgift. Utan övriga justeringar är den realiserade vinsten 38 $. Sex aktier återstår; vid kursen 110 $ är deras orealiserade vinst 60 $. Senare kursrörelser påverkar endast de sex öppna aktierna.

## Hitta siffrorna

- Ange ingående antal och anskaffningsvärde och registrera köp och försäljningar med faktiska kurser och avgifter. En försäljning med enbart antal utan kurs kan inte beräkna realiserad vinst.
- Öppna Utveckling för att granska kostnadsfördelning, Resultatkalender eller periodkurva. Kontrollera att datumintervall och urval stämmer med din fråga.
- Via MCP begär du `get_cost_basis` för kostnadsförda innehav och stängda resultat, eller `get_daily_earnings` för kalenderresultat. Använd `get_performance` med `range: 1M` för en månadsvy.

## Skilj investeringsavkastning från egna insättningar

En insättning höjer kontosaldot, men resultatberäkningen justerar för kapitalflöden. En förändring i nettoförmögenheten kan även spegla skulder och växelkursrörelser. Kontrollera alltid basvaluta, kurshistorik och rapportperiod vid avstämning.

## Vanliga frågor

### Varför saknas en vinstsiffra?

Innehav utan registrerat anskaffningsvärde har ändå ett marknadsvärde, men kostnadsrapporten omfattar bara innehav med anskaffningsvärde. En periodförändring kan också saknas när historiken ännu inte räcker till.

Verifierad med WorthTrail 1.4.69 för iOS/iPadOS 17+ och macOS 14+.

## Relaterade guider

- [Se innehav hos flera mäklare tillsammans med likvider och skulder](https://worthtrail.app/sv/guides/multi-account-portfolio/)
- [Registrera aktie- och fondaffärer med en AI-assistent](https://worthtrail.app/sv/guides/ai-investment-tracker/)
- [Portfölj, utveckling och snapshots](https://worthtrail.app/sv/mcp/tools/portfolio/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
