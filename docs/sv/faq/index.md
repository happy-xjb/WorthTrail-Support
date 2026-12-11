[HTML](https://worthtrail.app/sv/faq/)

Fakta & svar

# Vanliga frågor

Svar om nettoförmögenhet, registrering av värdepappersaffärer, integritet och lokal MCP-anslutning.

## Hur samlar jag innehav från flera institut?

Märk innehav och likvida medel efter konto. Förmögenhetsöversikten drar av skulder och räknar om till din basvaluta.

## Kan jag registrera köp och försäljningar av aktier och fonder?

Ja. Ange antal, avslutskurs och avgifter för att följa inköpsvärde samt realiserad och orealiserad vinst eller förlust.

## Kan en AI-assistent förbereda en transaktion?

En kompatibel MCP-klient kan förbereda en transaktion och visa ett underlag som du får granska.

## Kan jag registrera flera transaktioner samtidigt?

Du kan granska och bekräfta högst 100 köp, försäljningar eller likvidtransaktioner som stöds i ett steg.

## Hur registrerar jag äldre affärer?

Börja med ingående innehav och saldon. Lägg därefter till transaktionerna i datumordning. Dagens innehav kan importeras via CSV eller en skärmdump som behandlas på enheten.

## Fungerar det med Claude eller Codex?

Anslut en kompatibel klient via MCP. Läs först av portföljen och kontrollera transaktionen som föreslås.

## Måste jag bekräfta ändringar från AI?

Åtkomsten är skrivskyddad från början. Med skrivrättigheter godkänner du ändringen efter att ha granskat förhandsvisningen.

## Måste jag driva en egen server?

Tjänsten finns inbyggd på Mac. På iPhone och iPad kan du starta en session i det lokala nätverket medan appen är i förgrunden.

## Kräver WorthTrail att man kopplar ett bank- eller mäklarkonto?

Nej. WorthTrail är medvetet byggt utan bankinloggning och utan Plaid. Du lägger in innehav, kontanter, bundet sparande och skulder direkt, medan marknadskurser och växelkurser uppdateras automatiskt.

## Var lagras min portföljdata?

Din data lagras lokalt på din enhet via Apple SwiftData. Valfri synkning mellan enheter sker enbart via din privata Apple iCloud-databas (CloudKit). Utvecklaren driver ingen server som tar emot din portfölj och appen saknar reklam och analys-SDK:er.

## Hur fungerar priserna? Finns engångsköp?

Ja. Gratisversionen inkluderar alla funktioner upp till 10 poster (tillgångar, kontanter och skulder sammanlagt). WorthTrail Pro tar enbart bort gränsen på 10 poster: US$2.99/mån, US$19.99/år eller US$49.99 engångsköp. Amerikanska referenspriser. App Store-priser kan variera mellan regioner på grund av växelkurser och skatter. Priset som visas i App Store gäller.

## Vilka tillgångsslag och marknader stöds?

WorthTrail spårar globala aktier (USA, Norden, Europa, HK, CN, TW m.fl.), ETF:er, fonder, kryptovalutor, optioner, bundet sparande, kontanter, manuellt värderade tillgångar (bostad, guld, obligationer) och skulder (bolån, lån). Alla valutor räknas automatiskt om till din huvudvaluta.

## Vilka datakällor använder WorthTrail?

Du kan aktivera, inaktivera och ändra ordning på källor under Inställningar > Datakällor och status, inklusive Yahoo Finance, Webull, Binance, OKX, Sina Finance, TWSE och ExchangeRate-API. Endast nödvändiga symboler och valutor skickas till aktiverade källor.

## Stöder WorthTrail utdelningar, FIRE och ombalansering?

Ja. WorthTrail innehåller en utdelningskalender med x-dagar och inkomst efter skatt, utdelningstillväxt och koncentration, anpassningsbar FIRE-översikt, sparplaner, split-justeringar och en ombalanseringskalkylator.

## Hur fungerar den lokala MCP-servern på Mac, iPhone och iPad?

WorthTrail har på Mac, iPhone och iPad en valfri lokal Streamable HTTP MCP-server skyddad med Bearer-token i Apple Nyckelring för Claude Code eller Codex. På Mac lyssnar den på `http://127.0.0.1:47821/mcp`; på iPhone och iPad körs den som en förgrundssession på privat Wi-Fi eller internetdelning (`http://<lokal-ip>:47821/mcp`) så att en Windows- eller Mac-dator i närheten kan ansluta direkt. Skrivning är avstängd som standard och kräver alltid förhandsgranskning och bekräftelsekod. Se [guiden för lokal MCP](https://worthtrail.app/sv/mcp/).

## Kan jag exportera data eller ta lokala säkerhetskopior?

Ja. Du kan exportera lösenordsskyddade, krypterade lokala säkerhetskopior (och återställa när som helst) samt Excel-filer (`.xlsx`) och PDF-rapporter.

## Vilka plattformar stöds?

WorthTrail finns för iPhone, iPad och Mac i [Apple App Store](https://apps.apple.com/app/id6777620163) på över 45 språk. Android- och webbversion finns inte i dagsläget.

Uppdaterad 2026-12-12
