[HTML](https://worthtrail.app/no/guides/multi-account-portfolio/)

# Se beholdninger hos flere meglere samlet med kontanter og gjeld

Du kan følge flere meglere, en fondsplattform, tidsinnskudd og boliglån samlet uten å koble til noen kontoer. Kontotagger tar vare på hvor hver posisjon hører hjemme, mens markedskurser og valutakurser verdsetter beholdningene dine.

## Sett opp en kontovisning

- Opprett en tagg-gruppe for kontoer og én tagg for hver megler, bank eller fondsplattform. Registrer hver beholdning og kontantkonto én gang, og legg inn gjeld separat.
- Tagg posisjoner og kontantkontoer med riktig konto. Har du den samme ETF-en hos to meglere med ulik kostpris, beholder du to separat taggede posisjoner. I MCP bør du sjekke eksisterende treff før du tillater et duplisert symbol.
- Velg rapporteringsvaluta. Gå gjennom eiendeler og gjeld i oversikten, og sammenlign deretter kontogruppene. Overføringer mellom kontantkontoene dine kan føres som én samlet overføring.

## Eksempel med to meglere

Legg en USD-ETF og tilhørende USD-kontantkonto under Megler A, og tagg et CNY-fond med kontantsaldo under Megler B. Porteføljen verdsetter begge i basisvalutaen din. Legg til tidsinnskuddet og restgjelden din for å se husholdningens samlede nettoformue. Bruk `list_tags` og `get_allocation` med kontotagg-gruppen for å lese av eiendeler, gjeld og nettoverdi per gruppe.

## Ofte stilte spørsmål

### Kommer nye handler fra megleren min inn automatisk?

Du registrerer eller importerer handlene selv, mens automatiske kursoppdateringer oppdaterer verdsettelsen. Valgfri privat iCloud-synkronisering holder WorthTrail-dataene dine synkronisert mellom egne enheter.

### Finnes det et eget verktøy for å koble til en meglerkonto?

Bruk kontotagger og ID-ene til beholdningene og kontantkontoene dine. MCP kan liste opp disse og fordelingen deres, men logger aldri inn hos meglere.

Verifisert med WorthTrail 1.4.69 for iOS/iPadOS 17+ og macOS 14+.

## Relaterte guider

- [Forstå hva som endret beholdningene og avkastningen din](https://worthtrail.app/no/guides/investment-performance/)
- [Før en personlig investeringsjournal uten å koble til banken](https://worthtrail.app/no/guides/no-bank-login-net-worth-tracker/)
- [Registrer aksje- og fondshandler med en AI-assistent](https://worthtrail.app/no/guides/ai-investment-tracker/)
- [Portefølje, avkastning og snapshots](https://worthtrail.app/no/mcp/tools/portfolio/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
