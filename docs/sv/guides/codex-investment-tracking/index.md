[HTML](https://worthtrail.app/sv/guides/codex-investment-tracking/)

# Registrera aktie- och fondaffärer med Codex

En lokal Codex-klient kan läsa WorthTrail över Streamable HTTP och förbereda transaktionsposter. Använd en dator med åtkomst till Mac loopback-slutpunkt eller till iPhone eller iPad:s aktiva privata nätverkssession.

## Konfigurera Codex på din dator

- Öppna Agentåtkomst i WorthTrail. Kopiera slutpunkten och placera dess token i miljövariabeln `WORTHTRAIL_MCP_TOKEN` som är tillgänglig för din Codex-process.
- Lägg till följande till din Codex användarkonfiguration (`~/.codex/config.toml`). För en iPhone eller iPad, använd dess visade adress istället för localhost. Spara referenser på din dator.
- Öppna en lokal Codex-session och kontrollera `codex mcp list`. Be den att lista positioner och deras valutor innan du registrerar något.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Förhandsgranska en fondinlösen

Fråga "Mata detta uttalande till min fond under Mäklare B. Förhandsgranska inlösen av 50 andelar till 1.20, avgift 0.50, i fondens valuta." Codex tillhandahåller det matchade ID:t till `record_sell`. Kontrollera utförandedatum och återstående enheter. Med inspelning aktiverad, godkänn förhandsgranskningen och be Codex att verifiera den lagrade raden.

För en lokal uttalandefil, ge klientprogrammet åtkomst endast till den relevanta filen. Be om ett utkast till tvetydiga rader innan du skickar några skrivsamtal. [Codex MCP konfiguration](https://developers.openai.com/codex/mcp/).

## Vanliga frågor

### Ger anslutning av Codex det handelsbehörighet?

Den kan fråga och, med inspelning aktiverad, uppdatera din WorthTrail reskontra. Tjänsten har inga mäklaruppgifter.

### Varför upphörde ett bekräftat samtal?

Kontrollera den aktuella sessionen och token. Begär en ny förhandsvisning, granska raderna igen och skicka den nya koden med oförändrade argument.

Inbyggda transaktionsbatcher kom till Mac i 1.4.64. iPhone och iPad LAN-sessioner anlände 1.4.65. Regler kontrollerade mot 1.4.69.

## Relaterade guider

- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Registrera aktie- och fondaffärer med en AI-assistent](https://worthtrail.app/sv/guides/ai-investment-tracker/)
- [Registrera affärerna från ett kontoutdrag i en omgång](https://worthtrail.app/sv/guides/bulk-investment-transactions/)
- [Värdepappersaffärer och kontotransaktioner](https://worthtrail.app/sv/mcp/tools/transactions/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
