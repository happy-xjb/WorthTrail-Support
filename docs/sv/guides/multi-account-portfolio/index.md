[HTML](https://worthtrail.app/sv/guides/multi-account-portfolio/)

# Se innehav, likvida medel och skulder på flera konton

Du kan spåra flera mäklare, en fondplattform, insättningar och ett bolån tillsammans utan att koppla ihop något av dessa konton. Kontotaggar behåller var varje position hör hemma. Marknadskurser och FX kurser värderar investeringspositionerna du registrerar.

## Konfigurera en kontovy

- Skapa en tagggrupp för konton och en tagg för varje mäklarhus, bank eller fondplattform. Anteckna varje innehav och avvecklingssaldo en gång. Lägg till skulder separat.
- Tagga positioner och kontanter med motsvarande konto. Om samma ETF hålls hos två mäklare med olika kostnader, behåll två taggade positioner. I MCP, kontrollera befintliga matchningar innan du väljer att tillåta en dubblettsymbol.
- Välj din rapportvaluta. Granska tillgångar och skulder i översikten och jämför sedan kontogrupper. Överföringar mellan dina spårade kontantkonton kan registreras som en länkad överföring.

## Exempel med två mäklare

Placera en USD ETF och dess USD-saldo under Mäklare A. Tagga en CNY-fond och dess kontanter under Mäklare B. Portföljen värderas båda i din basvaluta. Lägg till din insättning och utestående lån för att se hushållets nettoförmögenhet. Använd `list_tags` och `get_allocation` med kontotagggruppen för att läsa varje grupps tillgångar, skulder och nettovärde.

## Vanliga frågor

### Kommer min mäklares nya affärer att visas automatiskt?

Du registrerar eller importerar affärerna. Automatiska prisuppdateringar ändrar värderingar. Valfri privat iCloud-synkronisering bär dina WorthTrail-data över dina enheter.

### Finns det ett separat verktyg för anslutning av mäklarkonto?

Använd kontotaggar och ID:n för innehav och kontantkonton. MCP kan lista dessa och deras tilldelning. Den loggar inte in på mäklare.

Verifierad med WorthTrail 1.4.69 för iOS/iPadOS 17+ och macOS 14+.

## Relaterade guider

- [Förstå förändringar i innehav och avkastning](https://worthtrail.app/sv/guides/investment-performance/)
- [Följ investeringar utan att koppla ett bankkonto](https://worthtrail.app/sv/guides/no-bank-login-net-worth-tracker/)
- [Registrera aktie- och fondaffärer med en AI-assistent](https://worthtrail.app/sv/guides/ai-investment-tracker/)
- [Portfölj, avkastning och snapshots](https://worthtrail.app/sv/mcp/tools/portfolio/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
