[HTML](https://worthtrail.app/sv/guides/claude-mcp-net-worth-tracker/)

# Granska portföljen och registrera affärer med Claude Code

Använd Claude Code på datorn som kan nå WorthTrail. Börja med en läsning som "Vilka är mina totala tillgångar och skulder?" Aktivera inspelning när du vill att Claude ska skriva och tillämpa reskontraposter.

## Anslut från terminalen

- På Mac, öppna Agentåtkomst. På iPhone eller iPad, starta sessionen, tillåt åtkomst till lokalt nätverk och stanna kvar på skärmen Agentåtkomst på betrodd Wi-Fi eller personlig hotspot.
- På datorn använd URL:en och token som visas av WorthTrail. För standardporten för Mac registrerar kommandot nedan en server med användaromfattning. Ersätt telefonens visade URL med en LAN-session.
- I Claude Code öppna `/mcp` för att inspektera anslutningen. Be om `get_net_worth` och `list_positions` innan du aktiverar skrivning.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Från den första läsningen till en bekräftad post

Prova "Vilka av mina fonder har en registrerad kostnad?" Aktivera sedan Låt agenter registrera ändringar och fråga "Förhandsgranska ett köp av 12 fler enheter i detta innehav till 8.50 i sin egen valuta." Kontrollera investeringsposition, genomförandedatum, pris och kassakonto. Efter godkännande skickar Claude samma argument med koden. Be om investeringspositionens transaktionslista för att kontrollera resultatet.

## Claude Desktop- och fjärranslutningar

Terminalkommandot konfigurerar Claude Code. Anthropics anpassade fjärranslutningar ansluter från dess moln, inklusive när de läggs till i skrivbordschatt. En enhetslokal HTTP slutpunkt kräver en klientkörning med en lokal rutt. Kontrollera vilken Claude-yta som kör serveranslutningen innan du använder ett inställningsrecept. [Claude Code MCP dokumentation](https://code.claude.com/docs/en/mcp) · [Antropiska anslutningskrav](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Vanliga frågor

### Min telefon visar en adress men Claude kan inte ansluta. Vad ska jag kontrollera?

Använd den visade LAN-adressen och porten, håll skärmen öppen och använd den aktuella token. På en dator pekar 127.0.0.1 på själva datorn.

Inbyggda transaktionsbatcher kom till Mac i 1.4.64. iPhone och iPad LAN-sessioner anlände 1.4.65. Regler kontrollerade mot 1.4.69.

## Relaterade guider

- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Registrera affärerna från ett kontoutdrag i en omgång](https://worthtrail.app/sv/guides/bulk-investment-transactions/)
- [Registrera aktie- och fondaffärer med Codex](https://worthtrail.app/sv/guides/codex-investment-tracking/)
- [Värdepappersaffärer och kontotransaktioner](https://worthtrail.app/sv/mcp/tools/transactions/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
