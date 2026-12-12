[HTML](https://worthtrail.app/sv/guides/multi-account-portfolio/)

# Se innehav hos flera mäklare tillsammans med likvider och skulder

Du kan följa flera nätmäklare, en fondplattform, fasträntekonton och bolån på ett och samma ställe utan att koppla in något konto. Kontotaggar bevarar var varje innehav hör hemma, medan marknadskurser och växelkurser värderar dina tillgångar automatiskt.

## Skapa en kontovy

- Skapa en taggrupp för konton och en tagg för varje mäklare, bank eller fondplattform. Registrera varje innehav och likvidkonto en gång och lägg till skulder separat.
- Tagga innehav och likvidkonton med motsvarande konto. Har du samma ETF hos två mäklare med olika anskaffningsvärde behåller du två separat taggade innehav. Kontrollera befintliga träffar i MCP innan du tillåter en dubblettticker.
- Välj rapporteringsvaluta. Granska tillgångar och skulder i översikten och jämför sedan kontogrupperna. Överföringar mellan dina följda likvidkonton kan bokföras som en sammanlänkad överföring.

## Exempel med två mäklare

Placera en USD-ETF och dess USD-likvidkonto under Mäklare A, och tagga en CNY-fond med tillhörande likvidsaldo under Mäklare B. Portföljen värderar båda i din basvaluta. Lägg till ditt fasträntekonto och återstående låneskuld för att se hushållets nettoförmögenhet. Använd `list_tags` och `get_allocation` med kontotaggruppen för att läsa av tillgångar, skulder och nettovärde per grupp.

## Vanliga frågor

### Dyker nya affärer från min mäklare upp automatiskt?

Du registrerar eller importerar affärerna själv, medan automatiska kursuppdateringar uppdaterar värderingen. Valfri privat iCloud-synkronisering håller dina WorthTrail-data uppdaterade mellan dina egna enheter.

### Finns det ett separat verktyg för att ansluta ett värdepapperskonto?

Använd kontotaggar samt ID:n för dina innehav och likvidkonton. MCP kan lista dessa och deras fördelning, men loggar aldrig in hos mäklare.

Verifierad med WorthTrail 1.4.69 för iOS/iPadOS 17+ och macOS 14+.

## Relaterade guider

- [Förstå vad som förändrade dina innehav och din avkastning](https://worthtrail.app/sv/guides/investment-performance/)
- [För en personlig investeringsjournal utan att koppla in din bank](https://worthtrail.app/sv/guides/no-bank-login-net-worth-tracker/)
- [Registrera aktie- och fondaffärer med en AI-assistent](https://worthtrail.app/sv/guides/ai-investment-tracker/)
- [Portfölj, utveckling och snapshots](https://worthtrail.app/sv/mcp/tools/portfolio/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
