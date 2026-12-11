[HTML](https://worthtrail.app/no/guides/codex-investment-tracking/)

# Registrer aksje- og fondshandler med Codex

En lokal Codex-klient kan lese WorthTrail over Streamable HTTP og forberede transaksjonsoppføringer. Bruk en datamaskin med tilgang til Mac loopback-endepunktet eller til iPhone eller iPads aktive private nettverksøkt.

## Konfigurer Codex på datamaskinen

- Åpne Agenttilgang i WorthTrail. Kopier endepunktet og plasser dets token i miljøvariabelen `WORTHTRAIL_MCP_TOKEN` som er tilgjengelig for Codex-prosessen din.
- Legg til følgende til Codex brukerkonfigurasjon (`~/.codex/config.toml`). For en iPhone eller iPad, bruk dens viste adresse i stedet for localhost. Behold legitimasjonen på datamaskinen.
- Åpne en lokal Codex-økt og sjekk `codex mcp list`. Be den om å liste posisjoner og deres valutaer før du registrerer noe.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Forhåndsvis en fondsinnløsning

Spør "Match denne erklæringen til mitt fond under megler B. Forhåndsvis innløsning av 50-enheter til 1.20, gebyr 0.50, i fondets valuta." Codex leverer den matchede ID-en til `record_sell`. Sjekk utførelsesdatoen og gjenværende enheter. Med opptak aktivert, godkjenne forhåndsvisningen og be Codex om å bekrefte den lagrede raden.

For en lokal erklæringsfil, gi klientapplikasjonen tilgang bare til den relevante filen. Be om et utkast til tvetydige rader før du sender noen skriveanrop. [Codex MCP konfigurasjon](https://developers.openai.com/codex/mcp/).

## Ofte stilte spørsmål

### Gir tilkobling av Codex den handelsautoritet?

Den kan spørre og, med opptak aktivert, oppdatere WorthTrail hovedbok. Tjenesten har ingen legitimasjon for meglerhandel.

### Hvorfor utløp en bekreftet samtale?

Sjekk gjeldende økt og token. Be om en ny forhåndsvisning, se gjennom radene på nytt og send den nye koden med uendrede argumenter.

Innfødte transaksjonsgrupper kom på Mac i 1.4.64. iPhone og iPad LAN-økter ankom i 1.4.65. Regler sjekket mot 1.4.69.

## Relaterte veiledninger

- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Registrer aksje- og fondshandler med en KI-assistent](https://worthtrail.app/no/guides/ai-investment-tracker/)
- [Registrer handlene fra en kontoutskrift samlet](https://worthtrail.app/no/guides/bulk-investment-transactions/)
- [Verdipapirhandler og kontobevegelser](https://worthtrail.app/no/mcp/tools/transactions/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
