[HTML](https://worthtrail.app/no/guides/ai-investment-tracker/)

# Registrer aksje- og fondshandler med en AI-assistent

Fortell en tilkoblet assistent hva du har kjøpt eller solgt. WorthTrail beregner effekten på investeringsjournalen din og returnerer en forhåndsvisning. Du bestemmer selv om den skal lagres. Den oppdaterte beholdningen inngår sammen med kontantkontoer, tidsinnskudd og gjeld i nettoformuen din.

## Start med sluttseddelen

For et aksjekjøp trenger du beholdningen, handelsdatoen og antall aksjer. Ta med utførelseskurs og kurtasje for å følge anskaffelseskosten. For et aksje- eller rentefond bruker du bekreftet antall andeler og handelskurs (NAV) fra bekreftelsen. Et rent banktrekk kan allerede inkludere gebyrer eller gjelde en ordre som fortsatt venter på tildeling.

## Fra én setning til en registrert handel

- Slå på Agenttilgang i WorthTrail og koble til klienten din. Be den liste opp posisjonene dine og sjekk symbol, valuta og kontotagg. Hvis det er en ny beholdning, oppretter du åpningsposisjonen først.
- For en eksisterende USD-posisjon kan du prøve: «Registrer kjøpet mitt 2. juni av 10 aksjer til 125 $, med 1 $ i kurtasje. Vis meg forhåndsvisningen først.» Agenten kaller `record_buy` med beholdnings-ID, antall, kurs, gebyr og dato. En tilknyttet kontantkonto må være i USD.
- Kontroller økningen på 10 aksjer og gebyret. Med ordinære aksjer og tilknyttet oppgjør er kontantutgangen 1 251 $. Godkjenn i samtalen, så gjentar klienten kallet med bekreftelseskoden. Kontroller posteringen med `list_transactions`.

## Tegning og innløsning av fond

For et eksisterende CNY-fond tilsvarer «Tegn 800 bekreftede andeler til NAV 1,25 med 2 ¥ i gebyr» kallet `record_buy`. «Innløs 300 andeler til NAV 1,30, gebyr 1 ¥» tilsvarer `record_sell`. Oppgi de faktiske utførelsesdatoene. Du kan kontrollere dem hver for seg eller be om én samlet batchforhåndsvisning. Salg krever tilstrekkelig med andeler på handelsdatoen.

## Ofte stilte spørsmål

### Kan assistenten min lese et skjermbilde?

Det avhenger av klienten og filformatet. Be den trekke ut en utkasttabell og markere uleselige felt. WorthTrail MCP mottar strukturerte parametere, mens appens egen lokale skjermbildeimport på enheten oppretter beholdninger direkte.

### Sender den en ekte børsordre?

Nei. Endringen oppdaterer kun din personlige journal. Markedskurser oppdateres uavhengig. Meglerinnlogging og ordreruting inngår ikke i denne arbeidsflyten.

Innebygde transaksjonsbatcher kom på Mac i 1.4.64, og LAN-økter på iPhone og iPad kom i 1.4.65. Regler kontrollert mot 1.4.69.

## Relaterte guider

- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Legg inn en oversikt over historiske handler i én kontrollert batch](https://worthtrail.app/no/guides/bulk-investment-transactions/)
- [Forstå hva som endret beholdningene og avkastningen din](https://worthtrail.app/no/guides/investment-performance/)
- [Investeringstransaksjoner og kontantkontoer](https://worthtrail.app/no/mcp/tools/transactions/)
- [Versjonshistorikk](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
