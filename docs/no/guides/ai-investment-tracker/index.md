[HTML](https://worthtrail.app/no/guides/ai-investment-tracker/)

# Registrer aksje- og fondshandler med en KI-assistent

Fortell en tilkoblet assistent hva du har kjøpt eller solgt. WorthTrail finner effekten på investeringsjournalen din og returnerer en forhåndsvisning. Du bestemmer selv om du vil ta det opp. Den resulterende beholdningen ligger ved siden av kontanter, innskudd og gjeld i nettoformue.

## Start med handelsbekreftelsen

For et aksjekjøp trenger du investeringsposisjon, handelsdato og antall aksjer. Ta med fyllprisen og provisjonen for å spore kostnadene. For et aksjefond, bruk de bekreftede andelene og handelen NAV på bekreftelsen. Et beløp som debiteres fra banken din alene kan inkludere et gebyr eller dekke en ordre som fortsatt venter på tildeling.

## Fra en setning til en registrert handel

- Aktiver Agenttilgang i WorthTrail og koble til klienten din. Be den liste opp posisjoner. Match symbolet, valutaen og kontokoden. Hvis dette er en ny beholdning, etablere åpningsposisjonen først.
- For en eksisterende USD-posisjon, prøv «Ta opp mitt kjøp på 2 i juni av 10-aksjer til $125, med en provisjon på $1. Vis meg forhåndsvisningen først.» Agenten bruker `record_buy` med beholdnings-ID, mengde, pris, gebyr og dato. En tilknyttet kontantkonto må være i USD.
- Sjekk 10-andelsøkningen og gebyret. Med ordinære aksjer og knyttet oppgjør er kontantutbetalingen $1,251. Godkjenne i samtalen. Klientapplikasjonen gjentar samtalen med bekreftelseskoden. Sjekk oppføringen med `list_transactions`.

## Et kjøp av fondsandeler og innløsning

For et eksisterende CNY-fond, "Abonner på 800 bekreftede enheter på NAV 1.25, med en ¥2-avgift" kart til `record_buy`. «Løs inn 300 enheter på NAV 1.30, avgift ¥1» kart til `record_sell`. Oppgi de faktiske utførelsesdatoene. Se gjennom disse separat eller be om én batch-forhåndsvisning. Salg krever tilstrekkelige enheter på handelsdatoen.

## Ofte stilte spørsmål

### Kan assistenten min lese et skjermbilde?

Det avhenger av klientapplikasjonen og filformatet. Be den trekke ut et utkast til tabell og flagge uleselige felt. WorthTrail MCP mottar strukturerte argumenter. Appens separate skjermdumpimportør på enheten oppretter beholdninger.

### Legger den inn en direktebestilling?

Nei. Endringen oppdaterer din personlige reskontro. Sitater kan oppdateres uavhengig. En meglerpålogging og ordrerutingsforbindelse er utenfor denne arbeidsflyten.

Innfødte transaksjonsgrupper kom på Mac i 1.4.64. iPhone og iPad LAN-økter ankom i 1.4.65. Regler sjekket mot 1.4.69.

## Relaterte veiledninger

- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Registrer handlene fra en kontoutskrift samlet](https://worthtrail.app/no/guides/bulk-investment-transactions/)
- [Forstå endringer i beholdning og avkastning](https://worthtrail.app/no/guides/investment-performance/)
- [Verdipapirhandler og kontobevegelser](https://worthtrail.app/no/mcp/tools/transactions/)
- [Versjonshistorikk for porteføljen og MCP](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
