[HTML](https://worthtrail.app/sv/guides/bulk-investment-transactions/)

# Registrera affärerna från ett kontoutdrag i en omgång

En assistent kan läsa ett uttalande som du delar, förbereda rader och anropa WorthTrails inbyggda batchverktyg. Ett godkännande omfattar 1–100 rader. Använd importörerna CSV och skärmdumpar på enheten när du har en lista över aktuella innehav.

## Välj rätt utgångspunkt

En innehav CSV eller skärmdump ger dig positioner, kvantiteter och kostnader vid en tidpunkt. Använd Massimport för att kartlägga kolumner eller granska lokalt erkända innehav. En handelsbekräftelse eller mäklaruttalande har utfört affärer med datum och kontantrörelser. Ge den filen till ett klientprogram som kan läsa den och be om en daterad tabell. WorthTrail MCP accepterar transaktionsobjekt. Den har inget argument för uppladdning av en uttalandefil.

## Bygg om reskontran i datumordning

- Börja med de öppningsinnehav och kontanter som faktiskt hölls före den första raden. Matcha valutor och kontotaggar. Kontrollera befintlig historik för rader som redan har angetts. En ögonblicksbild av nuvarande innehav plus samma historiska köp skulle dubbelräkna enheter.
- Låt klientapplikationen sortera efter handelstid och visa enheter, utförandepris, avgifter, valuta och avräkningskonto. Håll okända rader åt sidan. Utelämna en separat provisionsrad om samma avgift redan finns på en handel.
- Skicka upp till 100 rader till `record_batch_transactions`. Den förstår `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` och `cash_transfer`. Utdelningar använder separata utdelnings- eller avstämningsverktyg.
- Jämför förhandsgranskningen med uttalandet, godkänn hela partiet och kontrollera innehav och avsluta kontanter. Fler än 100 rader behöver flera godkännanden. Använd mindre på varandra följande partier om en rad beror på en tidigare ändring som ännu inte har registrerats.

## Arbetat exempel

Ett uttalande listar ett köp av fem ETF enheter för $80, en separat $2 depåavgift och $4 kontantränta. På ett befintligt innehav och matchande kontantkonto blir dessa ett köp avräknat för $400, en kontantavgift och kontantränta. Den förväntade kontantväxlingen är −$398. Klientapplikationen skickar in raderna i den ordning du markerat.

## Fel och säkra återförsök

En avvisad förhandsgranskning identifierar radindex och returnerar ingen kod. Korrigera raderna och förhandsgranska igen. Vid ett commit-fel återställer batchhanteraren det tidigare portföljtillståndet. En godkänd batch har ett ändrings-ID för ångra. En timeout kan dölja en framgångsrik commit. Kontrollera agentändringar och transaktionshistorik innan du skickar in igen. Det här verktyget har ingen generell dubblettnyckel eller garanti för kraschhållbarhet över separata batcher.

## Vanliga frågor

### Kan jag göra affärer från flera år sedan?

Ja, inom reskontrans datumregler. En handel kan inte föregå investeringspositionens öppningsdatum. Rekonstruera öppningspositionen, kontrollera datum och stämma av varje uttalandeperiod innan du fortsätter.

### Täcker en bekräftelse hela filen?

Den täcker exakt en inlämnad batch med samma argument. En fil kan kräva flera batcher eller andra verktyg, var och en med sin egen förhandsvisning.

Inbyggda transaktionsbatcher kom till Mac i 1.4.64. iPhone och iPad LAN-sessioner anlände 1.4.65. Regler kontrollerade mot 1.4.69.

## Relaterade guider

- [Registrera aktie- och fondaffärer med en AI-assistent](https://worthtrail.app/sv/guides/ai-investment-tracker/)
- [Värdepappersaffärer och kontotransaktioner](https://worthtrail.app/sv/mcp/tools/transactions/)
- [Utdelningar och avstämning av kontoutdrag](https://worthtrail.app/sv/mcp/tools/income/)
- [Granska portföljen och registrera affärer med Claude Code](https://worthtrail.app/sv/guides/claude-mcp-net-worth-tracker/)
- [Registrera aktie- och fondaffärer med Codex](https://worthtrail.app/sv/guides/codex-investment-tracking/)
- [Versionshistorik för portföljen och MCP](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
