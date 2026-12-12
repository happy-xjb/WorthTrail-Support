[HTML](https://worthtrail.app/sv/guides/ai-investment-tracker/)

# Registrera aktie- och fondaffärer med en AI-assistent

Berätta för en ansluten assistent vad du har köpt eller sålt. WorthTrail beräknar effekten i din investeringsjournal och visar en förhandsgranskning. Du bestämmer själv om den ska sparas. Det uppdaterade innehavet syns sida vid sida med dina likvidkonton, fasträntekonton och skulder i nettoförmögenheten.

## Börja med avräkningsnotan

För ett aktieköp behöver du innehavet, affärsdatumet och antalet aktier. Ta med avslutskurs och courtage för att följa anskaffningsvärdet (GAV). För en fond använder du bekräftat antal andelar och handelskurs (NAV) från bekräftelsen. Ett rent bankuttag kan redan innehålla avgifter eller avse en order som ännu inte tilldelats.

## Från en mening till en registrerad affär

- Slå på Agentåtkomst i WorthTrail och anslut din klient. Be den lista dina innehav och stäm av ticker, valuta och kontotagg. Gäller det ett nytt innehav skapar du först ingångspositionen.
- För ett befintligt USD-innehav kan du prova: ”Registrera mitt köp den 2 juni av 10 aktier till 125 $, med 1 $ i courtage. Visa förhandsgranskningen först.” Agenten anropar `record_buy` med innehavs-ID, antal, kurs, avgift och datum. Ett kopplat likvidkonto måste vara i USD.
- Kontrollera ökningen med 10 aktier och avgiften. För vanliga aktier med kopplad likvid blir utflödet 1 251 $. Godkänn i konversationen, så upprepar klienten anropet med bekräftelsekoden. Kontrollera posten med `list_transactions`.

## Köp och inlösen av en fond

För en befintlig CNY-fond motsvarar ”Köp 800 bekräftade andelar till NAV 1,25 med 2 ¥ i avgift” anropet `record_buy`. ”Lös in 300 andelar till NAV 1,30, avgift 1 ¥” motsvarar `record_sell`. Ange de faktiska affärsdatumen. Du kan granska dem var för sig eller be om en samlad batchförhandsgranskning. Försäljning kräver tillräckligt antal andelar på affärsdagen.

## Vanliga frågor

### Kan min assistent läsa en skärmbild?

Det beror på klienten och filformatet. Be den extrahera en utkasttabell och markera svårlästa fält. WorthTrail MCP tar emot strukturerade parametrar, medan appens egen lokala skärmbildsimport på enheten skapar innehav direkt.

### Lägger den en riktig börsorder?

Nej. Ändringen uppdaterar enbart din personliga journal. Marknadskurser uppdateras fristående. Mäklare-inloggning och orderläggning ingår inte i detta arbetsflöde.

Inbyggda transaktionsbatchar kom på Mac i 1.4.64 och LAN-sessioner på iPhone och iPad kom i 1.4.65. Regler kontrollerade mot 1.4.69.

## Relaterade guider

- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Registrera ett kontoutdrag med historiska affärer i en granskad batch](https://worthtrail.app/sv/guides/bulk-investment-transactions/)
- [Förstå vad som förändrade dina innehav och din avkastning](https://worthtrail.app/sv/guides/investment-performance/)
- [Investeringstransaktioner och likvidkonton](https://worthtrail.app/sv/mcp/tools/transactions/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
