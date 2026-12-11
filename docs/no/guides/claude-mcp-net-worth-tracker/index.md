[HTML](https://worthtrail.app/no/guides/claude-mcp-net-worth-tracker/)

# Les porteføljen og bokfør en handel med Claude Code

Bruk Claude Code på datamaskinen som kan nå WorthTrail. Start med en lesning som "Hva er mine totale eiendeler og gjeld?" Aktiver opptak når du vil at Claude skal utarbeide og bruke hovedbokoppføringer.

## Koble til fra terminalen

- På Mac åpner du Agenttilgang. På iPhone eller iPad, start økten, tillat tilgang til lokalt nettverk og forbli på Agenttilgang-skjermen på klarert Wi-Fi eller personlig hotspot.
- På datamaskinen bruker du URL-en og tokenet som vises med WorthTrail. For standard Mac-port registrerer kommandoen nedenfor en brukerdefinert server. Bytt ut telefonens viste URL med en LAN-økt.
- I Claude Code åpne `/mcp` for å inspisere forbindelsen. Be om `get_net_worth` og `list_positions` før du aktiverer skriving.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Fra første lesing til bekreftet oppføring

Prøv "Hvilke av mine midler har en registrert kostnad?" Aktiver deretter La agenter registrere endringer og spør "Forhåndsvis et kjøp av 12 flere enheter i denne beholdningen til 8.50 i sin egen valuta." Sjekk investeringsposisjon, utførelsesdato, pris og kontantkonto. Etter godkjenning sender Claude de samme argumentene med koden. Be om investeringsposisjonens transaksjonsliste for å sjekke resultatet.

## Claude Desktop og eksterne kontakter

Terminalkommandoen konfigurerer Claude Code. Anthropics eksterne tilpassede koblinger kobles fra skyen, inkludert når de legges til i Desktop-chat. Et enhetslokalt HTTP-endepunkt krever en klientkjøringstid med en lokal rute. Sjekk hvilken Claude overflate som kjører servertilkoblingen før du bruker en oppsettoppskrift. [Claude Code MCP dokumentasjon](https://code.claude.com/docs/en/mcp) · [Antropiske koblingskrav](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Ofte stilte spørsmål

### Telefonen min viser en adresse, men Claude kan ikke koble til. Hva bør jeg sjekke?

Bruk den viste LAN-adressen og porten, hold skjermen åpen og bruk gjeldende token. På en datamaskin peker 127.0.0.1 på selve datamaskinen.

Innfødte transaksjonsgrupper kom på Mac i 1.4.64. iPhone og iPad LAN-økter ankom i 1.4.65. Regler sjekket mot 1.4.69.

## Relaterte veiledninger

- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Registrer handlene fra en kontoutskrift samlet](https://worthtrail.app/no/guides/bulk-investment-transactions/)
- [Registrer aksje- og fondshandler med Codex](https://worthtrail.app/no/guides/codex-investment-tracking/)
- [Verdipapirhandler og kontobevegelser](https://worthtrail.app/no/mcp/tools/transactions/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
