[HTML](https://worthtrail.app/da/guides/ai-investment-tracker/)

# Registrer aktie- og fondshandler med en AI-assistent

Fortæl en tilsluttet assistent, hvad du har købt eller solgt. WorthTrail finder effekten på din investeringsjournal og returnerer en forhåndsvisning. Du bestemmer selv, om du vil optage det. Den resulterende beholdning sidder sammen med dine kontanter, indskud og gæld i nettoformue.

## Start med handelsbekræftelsen

For et aktiekøb skal du bruge investeringspositionen, handelsdatoen og antallet af aktier. Inkluder påfyldningsprisen og kommission for at spore omkostningerne. For en investeringsforening skal du bruge de bekræftede andele og handel NAV på bekræftelsen. Et beløb, der debiteres fra din bank alene, kan inkludere et gebyr eller dække en ordre, der stadig afventer tildeling.

## Fra en sætning til en registreret handel

- Aktiver Agentadgang i WorthTrail og tilslut din klient. Bed den om at liste stillinger. Match symbolet, valutaen og kontomærket. Hvis dette er en ny bedrift, skal du først etablere dens åbningsposition.
- For en eksisterende USD-position, prøv "Optag mit køb på 2 i juni af 10-aktier til $125, med en $1-kommission. Vis mig forhåndsvisningen først." Agenten bruger `record_buy` med dit beholdnings-id, mængde, pris, gebyr og dato. En tilknyttet kontantkonto skal være i USD.
- Tjek stigningen på 10-andelen og gebyret. Med ordinære aktier og tilknyttet afvikling er pengeudstrømningen $1,251. Godkend i samtalen. Klientapplikationen gentager opkaldet med bekræftelseskoden. Tjek posten med `list_transactions`.

## Et køb af fondsandele og indløsning

For en eksisterende CNY fond, "Abonner på 800 bekræftede enheder på NAV 1.25, med et ¥2 gebyr" kort til `record_buy`. "Indløs 300 enheder på NAV 1.30, gebyr ¥1" kort til `record_sell`. Angiv de faktiske udførelsesdatoer. Gennemgå disse separat, eller bed om en batch-forhåndsvisning. Salg kræver tilstrækkelige enheder på handelsdatoen.

## Ofte stillede spørgsmål

### Kan min assistent læse et skærmbillede?

Det afhænger af klientapplikationen og filformatet. Bed den om at udtrække et udkast til tabel og markere ulæselige felter. WorthTrail MCP modtager strukturerede argumenter. Appens separate skærmbilledeimportør på enheden opretter beholdninger.

### Afgiver den en live ordre?

Nej. Ændringen opdaterer din personlige hovedbog. Citater kan opdateres uafhængigt. Et mægler-login og ordre-routing-forbindelse er uden for denne arbejdsgang.

Native transaktionspartier ankom til Mac i 1.4.64. iPhone og iPad LAN-sessioner ankom i 1.4.65. Regler kontrolleret mod 1.4.69.

## Relaterede vejledninger

- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Registrer handlerne fra et kontoudtog samlet](https://worthtrail.app/da/guides/bulk-investment-transactions/)
- [Forstå ændringer i beholdninger og afkast](https://worthtrail.app/da/guides/investment-performance/)
- [Værdipapirhandler og kontobevægelser](https://worthtrail.app/da/mcp/tools/transactions/)
- [Versionshistorik for porteføljen og MCP](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
