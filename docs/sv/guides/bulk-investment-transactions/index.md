[HTML](https://worthtrail.app/sv/guides/bulk-investment-transactions/)

# Registrera ett kontoutdrag med historiska affärer i en granskad batch

En assistent kan läsa ett kontoutdrag du delar, förbereda raderna och anropa WorthTrails inbyggda batchverktyg. Ett godkännande täcker 1–100 rader. Använd CSV- eller lokal skärmbildsimport när du bara har en lista över nuvarande innehav.

## Välj rätt utgångspunkt

En innehavs-CSV eller skärmbild visar innehav, antal och anskaffningsvärden vid ett visst tillfälle. Använd Massimport för att mappa kolumner eller granska de lokalt identifierade innehaven. En avräkningsnota eller ett mäklarutdrag innehåller däremot daterade avslut och likvidrörelser. Ge filen till en klient som kan läsa den och be om en daterad tabell. WorthTrail MCP tar emot transaktionsobjekt och har ingen direkt filuppladdning för utdrag.

## Bygg upp journalen i datumordning

- Börja med de faktiska ingångsinnehaven och likvidsaldot före första raden. Stäm av valutor och kontotaggar och kontrollera befintlig historik så att redan införda rader inte dubbleras. En aktuell innehavssnapshot plus samma historiska köp dubbelräknar andelar.
- Låt klienten sortera efter affärstidpunkt och visa antal, avslutskurs, avgifter, valuta och likvidkonto. Lägg oidentifierade rader åt sidan och utelämna en separat courtagerad om samma avgift redan ingår i affären.
- Skicka upp till 100 rader till `record_batch_transactions`, som stödjer `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` och `cash_transfer`. Utdelningar registreras med de särskilda utdelnings- eller avstämningsverktygen.
- Jämför förhandsgranskningen med utdraget, godkänn hela batchen och kontrollera innehav samt utgående likvidsaldo. Fler än 100 rader kräver flera godkännanden. Använd mindre efterföljande batchar om en rad beror på en tidigare ändring som ännu inte sparats.

## Räkneexempel

Ett utdrag visar köp av fem ETF-andelar à 80 $, en separat förvaringsavgift på 2 $ och 4 $ i kontoränta. På ett befintligt innehav och tillhörande likvidkonto blir detta ett köp avräknat för 400 $, en kontoavgift och ränteintäkt. Förväntad likvidförändring är −398 $. Klienten skickar in raderna i den ordning du granskat.

## Fel och säkra omförsök

En avvisad förhandsgranskning anger radindexen och returnerar ingen kod. Rätta raderna och begär en ny förhandsgranskning. Vid fel under lagring återställer batchhanteraren portföljens tidigare tillstånd. En godkänd batch får ett gemensamt ändrings-ID så att den kan ångras som en enhet. Eftersom en timeout kan dölja en lyckad lagring bör du alltid kontrollera agentändringar och transaktionshistorik innan du skickar igen. Verktyget saknar generell dubblettnyckel och kraschgaranti mellan separata batchar.

## Vanliga frågor

### Kan jag lägga in affärer från flera år tillbaka?

Ja, inom journalens datumregler. En affär kan inte ligga före innehavets öppningsdatum. Återskapa ingångspositionen, kontrollera datumen och stäm av varje utdragsperiod innan du går vidare.

### Täcker en bekräftelse hela filen?

Den täcker exakt en inskickad batch med oförändrade parametrar. En större fil kan kräva flera batchar eller andra verktyg, var och en med sin egen förhandsgranskning.

Inbyggda transaktionsbatchar kom på Mac i 1.4.64 och LAN-sessioner på iPhone och iPad kom i 1.4.65. Regler kontrollerade mot 1.4.69.

## Relaterade guider

- [Registrera aktie- och fondaffärer med en AI-assistent](https://worthtrail.app/sv/guides/ai-investment-tracker/)
- [Investeringstransaktioner och likvidkonton](https://worthtrail.app/sv/mcp/tools/transactions/)
- [Utdelningar och utdragsavstämning](https://worthtrail.app/sv/mcp/tools/income/)
- [Använd Claude Code för att läsa din portfölj och registrera en affär](https://worthtrail.app/sv/guides/claude-mcp-net-worth-tracker/)
- [Registrera aktie- och fondtransaktioner med Codex](https://worthtrail.app/sv/guides/codex-investment-tracking/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
