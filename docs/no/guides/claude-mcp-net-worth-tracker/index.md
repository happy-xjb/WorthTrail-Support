[HTML](https://worthtrail.app/no/guides/claude-mcp-net-worth-tracker/)

# Bruk Claude Code til å lese porteføljen og registrere en handel

Kjør Claude Code på Mac-en som har WorthTrail, eller på en Windows-PC eller Mac på samme betrodde Wi-Fi eller Delt internett som iPhone eller iPad. Hold WorthTrail i forgrunnen under mobiløkten. Start med en lesespørring som «Hva er mine samlede eiendeler og min samlede gjeld?», og aktiver registrering når Claude Code skal forberede og føre posteringer.

## Koble til fra terminalen

- Åpne Agenttilgang på Mac. På iPhone eller iPad starter du økten, gir tilgang til Lokalt nettverk og blir stående på skjermen Agenttilgang på betrodd Wi-Fi eller Delt internett.
- På datamaskinen bruker du URL-en og tokenet WorthTrail viser. For standardporten på Mac registrerer kommandoen under en server på brukernivå. Bytt ut URL-en med adressen fra telefonen ved en LAN-økt.
- Åpne `/mcp` i Claude Code for å sjekke tilkoblingen. Be først om `get_net_worth` og `list_positions` før du slår på skriving.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Fra første oppslag til bekreftet postering

Prøv først: «Hvilke av fondene mine har registrert kostpris?» Slå deretter på «Tillat agenter å registrere endringer» og spør: «Vis forhåndsvisning av kjøp av 12 ekstra andeler i denne beholdningen til 8,50 i egen valuta.» Kontroller beholdning, utførelsesdato, kurs og kontantkonto. Etter godkjenning sender Claude de samme parameterne med koden. Be om beholdningens transaksjonsliste for å kontrollere resultatet.

## Claude Desktop og eksterne koblinger

Terminalkommandoen konfigurerer Claude Code. Anthropics egendefinerte fjernkoblinger kobler seg til fra skyen, også når de legges til i Desktop-chat. Et lokalt HTTP-endepunkt på enheten krever en klientkjøretid med lokal nettverksrute. Sjekk derfor hvilken Claude-flate som oppretter servertilkoblingen før du følger en oppskrift. [Claude Code MCP-dokumentasjon](https://code.claude.com/docs/en/mcp) · [Krav til Anthropic-koblinger](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Ofte stilte spørsmål

### Telefonen min viser en adresse, men Claude får ikke koblet til. Hva bør jeg sjekke?

Bruk nøyaktig den viste LAN-adressen og porten, hold skjermen åpen og bruk det aktive tokenet. På en datamaskin peker 127.0.0.1 alltid til datamaskinen selv.

Innebygde transaksjonsbatcher kom på Mac i 1.4.64, og LAN-økter på iPhone og iPad kom i 1.4.65. Regler kontrollert mot 1.4.69.

## Relaterte guider

- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Legg inn en oversikt over historiske handler i én kontrollert batch](https://worthtrail.app/no/guides/bulk-investment-transactions/)
- [Registrer aksje- og fondstransaksjoner med Codex](https://worthtrail.app/no/guides/codex-investment-tracking/)
- [Investeringstransaksjoner og kontantkontoer](https://worthtrail.app/no/mcp/tools/transactions/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
