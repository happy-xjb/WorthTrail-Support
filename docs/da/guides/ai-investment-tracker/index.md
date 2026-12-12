[HTML](https://worthtrail.app/da/guides/ai-investment-tracker/)

# Registrer aktie- og fondshandler med en AI-assistent

Fortæl en forbundet assistent, hvad du har købt eller solgt. WorthTrail beregner effekten på din investeringsjournal og viser en forhåndsvisning. Du bestemmer selv, om den skal gemmes. Den opdaterede beholdning indgår side om side med dine kontantkonti, tidsindskud og din gæld i nettoformuen.

## Start med handelsnotaen

Til et aktiekøb skal du bruge beholdningen, handelsdatoen og antallet af aktier. Medtag handelskurs og kurtage for at følge anskaffelsesprisen (GAK). Til en investeringsfond bruger du det bekræftede antal andele og handelskursen (NAV) fra bekræftelsen. Et rent kontotræk fra banken kan allerede indeholde gebyrer eller dække en ordre, der endnu ikke er afviklet.

## Fra én sætning til en registreret handel

- Slå Agentadgang til i WorthTrail, og forbind din klient. Bed den liste dine positioner, og afstem symbol, valuta og kontotag. Er der tale om en ny beholdning, opretter du først åbningspositionen.
- For en eksisterende USD-position kan du skrive: »Registrer mit køb den 2. juni af 10 aktier til 125 $ med 1 $ i kurtage. Vis mig forhåndsvisningen først.« Agenten kalder `record_buy` med beholdnings-ID, antal, kurs, gebyr og dato. En tilknyttet kontantkonto skal være i USD.
- Tjek stigningen på 10 aktier og gebyret. Ved almindelige aktier med tilknyttet afregning er trækbeløbet 1.251 $. Godkend i samtalen, hvorefter klienten gentager kaldet med bekræftelseskoden. Kontroller posteringen med `list_transactions`.

## Tegning og indløsning af en fond

For en eksisterende CNY-fond svarer »Tegn 800 bekræftede andele til NAV 1,25 med 2 ¥ i gebyr« til `record_buy`. »Indløs 300 andele til NAV 1,30, gebyr 1 ¥« svarer til `record_sell`. Angiv de faktiske handelsdatoer. Du kan gennemgå dem enkeltvis eller bede om én samlet batch-forhåndsvisning. Salg kræver tilstrækkeligt med andele på handelsdatoen.

## Ofte stillede spørgsmål

### Kan min assistent aflæse et skærmbillede?

Det afhænger af klienten og filformatet. Bed den udtrække en kladdetabel og markere utydelige felter. WorthTrail MCP modtager strukturerede parametre, mens appens egen lokale skærmbillede-import på enheden opretter beholdninger direkte.

### Lægger den en rigtig ordre på børsen?

Nej. Ændringen opdaterer udelukkende din personlige journal. Markedskurser opdateres uafhængigt. Mæglerlogin og ordreafgivelse er ikke en del af dette flow.

Indbyggede transaktionsbatches kom på Mac i 1.4.64, og LAN-sessioner på iPhone og iPad kom i 1.4.65. Regler kontrolleret mod 1.4.69.

## Relaterede guides

- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Indtast et kontoudtog med historiske handler i én gennemgået batch](https://worthtrail.app/da/guides/bulk-investment-transactions/)
- [Forstå, hvad der ændrede dine beholdninger og dit afkast](https://worthtrail.app/da/guides/investment-performance/)
- [Investeringstransaktioner og kontantkonti](https://worthtrail.app/da/mcp/tools/transactions/)
- [Versionshistorik](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
