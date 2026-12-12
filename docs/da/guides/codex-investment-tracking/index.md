[HTML](https://worthtrail.app/da/guides/codex-investment-tracking/)

# Registrer aktie- og fondstransaktioner med Codex

En lokal Codex-klient kan læse WorthTrail over Streamable HTTP og klargøre transaktionsposteringer. Brug en computer med adgang til Mac’ens loopback-endepunkt eller til den aktive lokale netværkssession på din iPhone eller iPad.

## Konfigurer Codex på din computer

- Åbn Agentadgang i WorthTrail. Kopiér endepunktet, og læg tokenet i miljøvariablen `WORTHTRAIL_MCP_TOKEN`, så din Codex-proces har adgang til det.
- Tilføj følgende til din brugerkonfiguration for Codex (`~/.codex/config.toml`). På iPhone eller iPad bruger du den viste adresse i stedet for localhost. Opbevar kun legitimationsoplysninger på din egen computer.
- Åbn en lokal Codex-session, og tjek `codex mcp list`. Bed den liste positioner og valutaer, før du registrerer noget.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Forhåndsvis en fondsindløsning

Spørg: »Match denne opgørelse med min fond hos Mægler B. Vis forhåndsvisning af indløsning af 50 andele til 1,20, gebyr 0,50, i fondens valuta.« Codex sender det matchede ID til `record_sell`. Tjek handelsdatoen og de resterende andele. Når registrering er aktiveret, godkender du forhåndsvisningen og beder Codex verificere den gemte række.

Ved en lokal opgørelsesfil bør du kun give klienten adgang til den relevante fil og bede om en kladde over tvivlsomme rækker, før der sendes skrivekald. [Codex MCP-konfiguration](https://developers.openai.com/codex/mcp/).

## Ofte stillede spørgsmål

### Giver tilslutning af Codex adgang til at handle for mig?

Den kan forespørge og, hvis registrering er aktiveret, opdatere din WorthTrail-journal. Tjenesten opbevarer ingen mægleroplysninger.

### Hvorfor udløb et bekræftet kald?

Tjek den aktive session og det aktuelle token. Bed om en ny forhåndsvisning, gennemgå rækkerne igen, og send den nye kode med uændrede parametre.

Indbyggede transaktionsbatches kom på Mac i 1.4.64, og LAN-sessioner på iPhone og iPad kom i 1.4.65. Regler kontrolleret mod 1.4.69.

## Relaterede guides

- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Registrer aktie- og fondshandler med en AI-assistent](https://worthtrail.app/da/guides/ai-investment-tracker/)
- [Indtast et kontoudtog med historiske handler i én gennemgået batch](https://worthtrail.app/da/guides/bulk-investment-transactions/)
- [Investeringstransaktioner og kontantkonti](https://worthtrail.app/da/mcp/tools/transactions/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
