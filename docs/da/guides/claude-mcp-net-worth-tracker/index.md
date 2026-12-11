[HTML](https://worthtrail.app/da/guides/claude-mcp-net-worth-tracker/)

# Se porteføljen og registrer handler med Claude Code

Brug Claude Code på den computer, der kan nå WorthTrail. Start med en læsning som "Hvad er mine samlede aktiver og passiver?" Aktiver registrering, når du vil have Claude til at udarbejde og anvende finansposteringer.

## Tilslut fra terminalen

- På Mac skal du åbne Agentadgang. På iPhone eller iPad, start sessionen, tillad adgang til lokalt netværk og forbliv på skærmen Agentadgang på betroet Wi-Fi eller personligt hotspot.
- På computeren skal du bruge URL'en og tokenet vist med WorthTrail. For standard Mac-porten registrerer kommandoen nedenfor en brugerdefineret server. Erstat telefonens viste URL med en LAN-session.
- I Claude Code åbnes `/mcp` for at inspicere forbindelsen. Bed om `get_net_worth` og `list_positions`, før du aktiverer skrivning.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Fra første læsning til en bekræftet indtastning

Prøv "Hvilke af mine midler har en registreret pris?" Aktiver derefter Lad agenter registrere ændringer og spørg "Se forhåndsvisning af et køb af 12 flere enheder i denne beholdning til 8.50 i sin egen valuta." Tjek investeringsposition, udførelsesdato, pris og kassekonto. Efter godkendelse sender Claude de samme argumenter med koden. Bed om investeringspositionens transaktionsliste for at kontrollere resultatet.

## Claude Desktop og fjernbetjeningsstik

Terminalkommandoen konfigurerer Claude Code. Anthropics brugerdefinerede fjernforbindelser forbinder fra sin sky, også når de tilføjes i Desktop-chat. Et enhedslokalt HTTP-slutpunkt kræver en klientkørselstid med en lokal rute. Tjek hvilken Claude overflade der kører serverforbindelsen, før du bruger en opsætningsopskrift. [Claude Code MCP dokumentation](https://code.claude.com/docs/en/mcp) · [Antropiske konnektorkrav](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Ofte stillede spørgsmål

### Min telefon viser en adresse, men Claude kan ikke oprette forbindelse. Hvad skal jeg tjekke?

Brug den viste LAN-adresse og port, hold skærmen åben og brug den aktuelle token. På en computer peger 127.0.0.1 på selve computeren.

Native transaktionspartier ankom til Mac i 1.4.64. iPhone og iPad LAN-sessioner ankom i 1.4.65. Regler kontrolleret mod 1.4.69.

## Relaterede vejledninger

- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Registrer handlerne fra et kontoudtog samlet](https://worthtrail.app/da/guides/bulk-investment-transactions/)
- [Registrer aktie- og fondshandler med Codex](https://worthtrail.app/da/guides/codex-investment-tracking/)
- [Værdipapirhandler og kontobevægelser](https://worthtrail.app/da/mcp/tools/transactions/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-12
