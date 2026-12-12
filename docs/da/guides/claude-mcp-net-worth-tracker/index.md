[HTML](https://worthtrail.app/da/guides/claude-mcp-net-worth-tracker/)

# Brug Claude Code til at læse din portefølje og registrere en handel

Kør Claude Code på den Mac, der kører WorthTrail, eller på en Windows-pc eller Mac på samme betroede Wi-Fi eller Internetdeling som din iPhone eller iPad. Hold WorthTrail i forgrunden under mobilsessionen. Start med en læseforespørgsel som »Hvad er mine samlede aktiver og min samlede gæld?«, og slå registrering til, når Claude Code må forberede og bogføre posteringer.

## Forbind fra terminalen

- Åbn Agentadgang på Mac. På iPhone eller iPad starter du sessionen, tillader adgang til Lokalt netværk og bliver på skærmen Agentadgang på et betroet Wi-Fi eller Internetdeling.
- Brug den URL og det token, WorthTrail viser, på computeren. Til standardporten på Mac registrerer kommandoen nedenfor en server på brugerniveau. Erstat URL’en med den viste adresse fra telefonen ved en LAN-session.
- Åbn `/mcp` i Claude Code for at tjekke forbindelsen. Bed først om `get_net_worth` og `list_positions`, før du aktiverer skrivning.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Fra første opslag til bekræftet registrering

Prøv først: »Hvilke af mine fonde har en registreret anskaffelsespris?« Slå derefter »Tillad agenter at registrere ændringer« til, og spørg: »Vis en forhåndsvisning af køb af 12 ekstra andele i denne beholdning til 8,50 i dens egen valuta.« Tjek beholdning, handelsdato, kurs og kontantkonto. Efter godkendelse sender Claude de samme parametre med koden. Bed om beholdningens transaktionsliste for at kontrollere resultatet.

## Claude Desktop og fjerntilslutninger

Terminalkommandoen konfigurerer Claude Code. Anthropics brugerdefinerede fjernforbindelser forbinder fra skyen – også når de tilføjes i Desktop-chatten. Et lokalt HTTP-endepunkt på din enhed kræver en klient-runtime med lokal netværksrute. Tjek derfor, hvilken Claude-flade der opretter serverforbindelsen, før du følger en opsætningsguide. [Claude Code MCP-dokumentation](https://code.claude.com/docs/en/mcp) · [Krav til Anthropic-forbindelser](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Ofte stillede spørgsmål

### Min telefon viser en adresse, men Claude kan ikke forbinde. Hvad skal jeg tjekke?

Brug nøjagtig den viste LAN-adresse og port, hold skærmen åben, og brug det aktuelle token. På en computer peger 127.0.0.1 altid på computeren selv.

Indbyggede transaktionsbatches kom på Mac i 1.4.64, og LAN-sessioner på iPhone og iPad kom i 1.4.65. Regler kontrolleret mod 1.4.69.

## Relaterede guides

- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Indtast et kontoudtog med historiske handler i én gennemgået batch](https://worthtrail.app/da/guides/bulk-investment-transactions/)
- [Registrer aktie- og fondstransaktioner med Codex](https://worthtrail.app/da/guides/codex-investment-tracking/)
- [Investeringstransaktioner og kontantkonti](https://worthtrail.app/da/mcp/tools/transactions/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
