[HTML](https://worthtrail.app/da/guides/codex-investment-tracking/)

# Registrer aktie- og fondshandler med Codex

En lokal Codex-klient kan læse WorthTrail over Streamable HTTP og forberede transaktionsposter. Brug en computer med adgang til Mac loopback-slutpunktet eller til iPhone eller iPads aktive private netværkssession.

## Konfigurer Codex på din computer

- Åbn Agentadgang i WorthTrail. Kopier slutpunktet og placer dets token i miljøvariablen `WORTHTRAIL_MCP_TOKEN`, der er tilgængelig for din Codex-proces.
- Tilføj følgende til din Codex brugerkonfiguration (`~/.codex/config.toml`). For en iPhone eller iPad skal du bruge dens viste adresse i stedet for localhost. Gem legitimationsoplysninger på din computer.
- Åbn en lokal Codex-session, og tjek `codex mcp list`. Bed den om at liste positioner og deres valutaer, før du registrerer noget.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Forhåndsvisning af en fondindløsning

Spørg "Match denne erklæring til min fond under Broker B. Forhåndsvis indløsning af 50 enheder til 1.20, gebyr 0.50, i fondens valuta." Codex leverer det matchede ID til `record_sell`. Tjek udførelsesdatoen og resterende enheder. Med optagelse aktiveret, godkend forhåndsvisningen og bed Codex om at bekræfte den gemte række.

For en lokal erklæringsfil skal du kun give klientapplikationen adgang til den relevante fil. Bed om et udkast til tvetydige rækker, før du sender nogen skriveopkald. [Codex MCP konfiguration](https://developers.openai.com/codex/mcp/).

## Ofte stillede spørgsmål

### Giver tilslutning af Codex det handelsautoritet?

Den kan forespørge og, med registrering aktiveret, opdatere din WorthTrail hovedbog. Tjenesten har ingen mæglerhandelsoplysninger.

### Hvorfor udløb et bekræftet opkald?

Tjek den aktuelle session og token. Anmod om en ny forhåndsvisning, gennemgå rækkerne igen og send den nye kode med uændrede argumenter.

Native transaktionspartier ankom til Mac i 1.4.64. iPhone og iPad LAN-sessioner ankom i 1.4.65. Regler kontrolleret mod 1.4.69.

## Relaterede vejledninger

- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Registrer aktie- og fondshandler med en AI-assistent](https://worthtrail.app/da/guides/ai-investment-tracker/)
- [Registrer handlerne fra et kontoudtog samlet](https://worthtrail.app/da/guides/bulk-investment-transactions/)
- [Værdipapirhandler og kontobevægelser](https://worthtrail.app/da/mcp/tools/transactions/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-12
