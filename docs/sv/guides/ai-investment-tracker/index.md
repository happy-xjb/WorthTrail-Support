[HTML](https://worthtrail.app/sv/guides/ai-investment-tracker/)

# Registrera aktie- och fondaffärer med en AI-assistent

Berätta för en ansluten assistent vad du köpt eller sålt. WorthTrail hittar effekten på din investeringsjournal och ger en förhandsvisning. Du bestämmer om du vill spela in det. Det resulterande innehavet ligger vid sidan av dina kontanter, insättningar och skulder i nettoförmögenhet.

## Börja med handelsbekräftelsen

För ett aktieköp behöver du investeringsposition, handelsdatum och antal aktier. Inkludera fyllnadspriset och provision för att spåra kostnaden. För en värdepappersfond, använd de bekräftade andelarna och handeln NAV på bekräftelsen. Ett belopp som debiteras enbart från din bank kan inkludera en avgift eller täcka en order som fortfarande väntar på tilldelning.

## Från en mening till en registrerad handel

- Aktivera Agentåtkomst i WorthTrail och anslut din klient. Be den att lista positioner. Matcha symbolen, valutan och kontotaggen. Om detta är ett nytt innehav, fastställa dess öppningsposition först.
- För en befintlig USD position, prova "Spela in min juni 2 köp av 10 aktier till $125, med en $1 provision. Visa mig förhandsvisningen först." Agenten använder `record_buy` med ditt innehavs-ID, kvantitet, pris, avgift och datum. Ett länkat kontantkonto måste finnas på USD.
- Kolla 10-andelsökningen och avgiften. Med stamaktier och kopplad avräkning är kassautflödet $1,251. Godkänn i samtalet. Klientapplikationen upprepar samtalet med bekräftelsekoden. Kontrollera posten med `list_transactions`.

## Ett köp av fondandelar och inlösen

För en befintlig CNY-fond, "Prenumerera på 800 bekräftade andelar på NAV 1.25, med en ¥2 avgift" mappar till `record_buy`. "Lös in 300 enheter på NAV 1.30, avgift ¥1" kartor till `record_sell`. Ange de faktiska utförandedatumen. Granska dessa separat eller be om en gruppförhandsvisning. Försäljning kräver tillräckligt med enheter på handelsdagen.

## Vanliga frågor

### Kan min assistent läsa en skärmdump?

Det beror på klientapplikationen och filformatet. Be den extrahera ett utkast till tabell och flagga oläsbara fält. WorthTrail MCP tar emot strukturerade argument. Appens separata skärmdumpsimportör på enheten skapar innehav.

### Gör det en liveorder?

Nej. Ändringen uppdaterar din personliga reskontra. Citat kan uppdateras oberoende. En mäklarinloggning och orderdirigeringsanslutning ligger utanför detta arbetsflöde.

Inbyggda transaktionsbatcher kom till Mac i 1.4.64. iPhone och iPad LAN-sessioner anlände 1.4.65. Regler kontrollerade mot 1.4.69.

## Relaterade guider

- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Registrera affärerna från ett kontoutdrag i en omgång](https://worthtrail.app/sv/guides/bulk-investment-transactions/)
- [Förstå förändringar i innehav och avkastning](https://worthtrail.app/sv/guides/investment-performance/)
- [Värdepappersaffärer och kontotransaktioner](https://worthtrail.app/sv/mcp/tools/transactions/)
- [Versionshistorik för portföljen och MCP](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
