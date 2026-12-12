[HTML](https://worthtrail.app/no/guides/codex-investment-tracking/)

# Registrer aksje- og fondstransaksjoner med Codex

En lokal Codex-klient kan lese WorthTrail over Streamable HTTP og klargjøre transaksjonsposteringer. Bruk en datamaskin med tilgang til Mac-ens loopback-endepunkt eller til den aktive private nettverksøkten på iPhone eller iPad.

## Konfigurer Codex på datamaskinen din

- Åpne Agenttilgang i WorthTrail. Kopier endepunktet og legg tokenet i miljøvariabelen `WORTHTRAIL_MCP_TOKEN` som er tilgjengelig for Codex-prosessen.
- Legg til følgende i brukerkonfigurasjonen for Codex (`~/.codex/config.toml`). For iPhone eller iPad bruker du adressen som vises på enheten i stedet for localhost. Oppbevar legitimasjon kun på egen datamaskin.
- Start en lokal Codex-økt og kontroller `codex mcp list`. Be den liste opp posisjoner og valutaer før du registrerer noe.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Forhåndsvis en fondsinnløsning

Spør: «Match denne utskriften med fondet mitt hos Megler B. Vis forhåndsvisning av innløsning av 50 andeler til 1,20, gebyr 0,50, i fondets valuta.» Codex sender den matchede ID-en til `record_sell`. Kontroller utførelsesdato og gjenværende andeler. Med registrering aktivert godkjenner du forhåndsvisningen og ber Codex bekrefte den lagrede raden.

For en lokal utskriftsfil bør du bare gi klienten tilgang til den aktuelle filen og be om et utkast over uklare rader før skrivekall sendes. [Codex MCP-konfigurasjon](https://developers.openai.com/codex/mcp/).

## Ofte stilte spørsmål

### Gir tilkobling av Codex fullmakt til å handle?

Den kan lese og, når registrering er slått på, oppdatere WorthTrail-journalen din. Tjenesten lagrer ingen meglerinnlogging.

### Hvorfor utløp et bekreftet kall?

Sjekk aktiv økt og gjeldende token. Be om en ny forhåndsvisning, kontroller radene på nytt og send den nye koden med uendrede parametere.

Innebygde transaksjonsbatcher kom på Mac i 1.4.64, og LAN-økter på iPhone og iPad kom i 1.4.65. Regler kontrollert mot 1.4.69.

## Relaterte guider

- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Registrer aksje- og fondshandler med en AI-assistent](https://worthtrail.app/no/guides/ai-investment-tracker/)
- [Legg inn en oversikt over historiske handler i én kontrollert batch](https://worthtrail.app/no/guides/bulk-investment-transactions/)
- [Investeringstransaksjoner og kontantkontoer](https://worthtrail.app/no/mcp/tools/transactions/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
