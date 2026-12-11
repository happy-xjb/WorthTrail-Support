[HTML](https://worthtrail.app/da/guides/multi-account-portfolio/)

# Få overblik over beholdninger, kontosaldi og gæld på tværs af konti

Du kan spore flere mæglere, en fondsplatform, indskud og et realkreditlån sammen uden at forbinde nogen af disse konti. Kontotags bevarer, hvor hver position hører hjemme. Markedskurser og FX kurser værdsætter de investeringspositioner, du registrerer.

## Konfigurer en kontovisning

- Opret en taggruppe til konti og et tag for hver mægler-, bank- eller fondsplatform. Registrer hver beholdning og afregningssaldo én gang. Tilføj forpligtelser separat.
- Tag positioner og kontanter med den tilsvarende konto. Hvis den samme ETF holdes hos to mæglere med forskellige omkostninger, behold to mærkede positioner. I MCP skal du kontrollere eksisterende matches, før du vælger at tillade et dubletsymbol.
- Vælg din rapporteringsvaluta. Gennemgå aktiver og passiver i oversigten, og sammenlign derefter kontogrupper. Overførsler mellem dine sporede kontantkonti kan registreres som én forbundet overførsel.

## Eksempel med to mæglere

Placer en USD ETF og dens USD-saldo under Broker A. Tag en CNY-fond og dens kontanter under Broker B. Porteføljen værdier begge i din basisvaluta. Tilføj dit indskud og udestående lån for at se husstandens nettoformue. Brug `list_tags` og `get_allocation` med kontomærkegruppen til at læse hver gruppes aktiver, passiver og nettoværdi.

## Ofte stillede spørgsmål

### Vil min mæglers nye handler vises automatisk?

Du registrerer eller importerer handlerne. Automatiske prisopdateringer ændrer værdiansættelser. Valgfri privat iCloud-synkronisering bærer dine WorthTrail-data på tværs af dine enheder.

### Er der et separat mæglerkontotilslutningsværktøj?

Brug kontomærker og ID'er for beholdninger og kontantkonti. MCP kan liste disse og deres tildeling. Den logger ikke på mæglere.

Verificeret med WorthTrail 1.4.69 for iOS/iPadOS 17+ og macOS 14+.

## Relaterede vejledninger

- [Forstå ændringer i beholdninger og afkast](https://worthtrail.app/da/guides/investment-performance/)
- [Før regnskab med investeringer uden at forbinde banken](https://worthtrail.app/da/guides/no-bank-login-net-worth-tracker/)
- [Registrer aktie- og fondshandler med en AI-assistent](https://worthtrail.app/da/guides/ai-investment-tracker/)
- [Portefølje, afkast og snapshots](https://worthtrail.app/da/mcp/tools/portfolio/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
