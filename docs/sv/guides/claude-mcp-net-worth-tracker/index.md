[HTML](https://worthtrail.app/sv/guides/claude-mcp-net-worth-tracker/)

# Använd Claude Code för att läsa din portfölj och registrera en affär

Kör Claude Code på samma Mac som WorthTrail, eller på en Windows-dator eller Mac på samma betrodda Wi-Fi eller Internetdelning som din iPhone eller iPad. Håll WorthTrail i förgrunden under mobilsessionen. Börja med en läsfråga som ”Vad är mina totala tillgångar och skulder?” och slå på registrering när du vill att Claude Code ska förbereda och spara poster.

## Anslut från terminalen

- Öppna Agentåtkomst på Mac. På iPhone eller iPad startar du sessionen, tillåter åtkomst till Lokalt nätverk och stannar kvar på skärmen Agentåtkomst på betrott Wi-Fi eller Internetdelning.
- Använd URL:en och tokenet som WorthTrail visar på datorn. För standardporten på Mac registrerar kommandot nedan en server på användarnivå. Ersätt URL:en med telefonens visade adress för en LAN-session.
- Öppna `/mcp` i Claude Code för att kontrollera anslutningen. Be först om `get_net_worth` och `list_positions` innan du aktiverar skrivning.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Från första läsning till bekräftad post

Prova först: ”Vilka av mina fonder har ett registrerat anskaffningsvärde?” Slå sedan på ”Tillåt agenter att registrera ändringar” och fråga: ”Förhandsgranska ett köp av 12 ytterligare andelar i detta innehav till 8,50 i dess egen valuta.” Kontrollera innehav, affärsdatum, kurs och likvidkonto. Efter godkännande skickar Claude samma parametrar tillsammans med koden. Be om innehavets transaktionslista för att kontrollera resultatet.

## Claude Desktop och fjärranslutningar

Terminalkommandot konfigurerar Claude Code. Anthropics anpassade fjärranslutningar ansluter från molnet, även när de läggs till i Desktop-chatten. En lokal HTTP-slutpunkt på din enhet kräver däremot en klientmiljö med lokal nätverksväg. Kontrollera därför vilken Claude-yta som sköter serveranslutningen innan du följer en installationsguide. [Claude Code MCP-dokumentation](https://code.claude.com/docs/en/mcp) · [Krav för Anthropic-anslutningar](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Vanliga frågor

### Min telefon visar en adress men Claude kan inte ansluta. Vad ska jag kontrollera?

Använd exakt den visade LAN-adressen och porten, håll skärmen öppen och använd aktuellt token. På en dator pekar 127.0.0.1 alltid på datorn själv.

Inbyggda transaktionsbatchar kom på Mac i 1.4.64 och LAN-sessioner på iPhone och iPad kom i 1.4.65. Regler kontrollerade mot 1.4.69.

## Relaterade guider

- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Registrera ett kontoutdrag med historiska affärer i en granskad batch](https://worthtrail.app/sv/guides/bulk-investment-transactions/)
- [Registrera aktie- och fondtransaktioner med Codex](https://worthtrail.app/sv/guides/codex-investment-tracking/)
- [Investeringstransaktioner och likvidkonton](https://worthtrail.app/sv/mcp/tools/transactions/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
