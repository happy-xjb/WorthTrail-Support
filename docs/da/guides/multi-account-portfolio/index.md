[HTML](https://worthtrail.app/da/guides/multi-account-portfolio/)

# Se beholdninger hos flere mæglere samlet med kontanter og gæld

Du kan følge flere mæglere, en fondsplatform, tidsindskud og et boliglån samlet uden at koble nogen af kontiene op. Kontotags holder styr på, hvor hver position hører hjemme, mens markedskurser og valutakurser værdiansætter dine registrerede aktiver.

## Opsæt en kontovisning

- Opret en taggruppe til konti og ét tag til hver mægler, bank eller fondsplatform. Registrer hver beholdning og kontantkonto én gang, og tilføj gæld separat.
- Tag positioner og kontantkonti med den tilhørende konto. Har du den samme ETF hos to mæglere med forskellig GAK, beholder du to separat taggede positioner. I MCP bør du tjekke eksisterende matches, før du tillader et duplikeret symbol.
- Vælg din rapporteringsvaluta. Gennemgå aktiver og gæld i overblikket, og sammenlign derefter kontogrupperne. Overførsler mellem dine registrerede kontantkonti kan bogføres som én samlet overførsel.

## Eksempel med to mæglere

Placér en USD-ETF og dens USD-kontantkonto under Mægler A, og tag en CNY-fond med tilhørende kontantsaldo under Mægler B. Porteføljen værdiansætter begge i din basisvaluta. Tilføj dit tidsindskud og din restgæld for at se husstandens samlede nettoformue. Brug `list_tags` og `get_allocation` med kontotaggruppen for at aflæse aktiver, gæld og nettoværdi pr. gruppe.

## Ofte stillede spørgsmål

### Vises nye handler fra min mægler automatisk?

Du registrerer eller importerer selv handlerne, mens automatiske kursopdateringer opdaterer værdiansættelsen. Valgfri privat iCloud-synkronisering holder dine WorthTrail-data synkroniseret på tværs af dine egne enheder.

### Findes der et særskilt værktøj til at forbinde en mæglerkonto?

Brug kontotags samt ID’erne på dine beholdninger og kontantkonti. MCP kan liste disse og deres fordeling, men logger aldrig ind hos mæglere.

Verificeret med WorthTrail 1.4.69 til iOS/iPadOS 17+ og macOS 14+.

## Relaterede guides

- [Forstå, hvad der ændrede dine beholdninger og dit afkast](https://worthtrail.app/da/guides/investment-performance/)
- [Før en personlig investeringsjournal uden at forbinde din bank](https://worthtrail.app/da/guides/no-bank-login-net-worth-tracker/)
- [Registrer aktie- og fondshandler med en AI-assistent](https://worthtrail.app/da/guides/ai-investment-tracker/)
- [Portefølje, afkast og snapshots](https://worthtrail.app/da/mcp/tools/portfolio/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
