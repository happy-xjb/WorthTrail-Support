[HTML](https://worthtrail.app/sv/guides/codex-investment-tracking/)

# Registrera aktie- och fondtransaktioner med Codex

En lokal Codex-klient kan läsa WorthTrail över Streamable HTTP och förbereda transaktionsposter. Använd en dator med åtkomst till Macens loopback-slutpunkt eller till den aktiva lokala nätverkssessionen på din iPhone eller iPad.

## Konfigurera Codex på din dator

- Öppna Agentåtkomst i WorthTrail. Kopiera slutpunkten och lägg tokenet i miljövariabeln `WORTHTRAIL_MCP_TOKEN` som är tillgänglig för din Codex-process.
- Lägg till följande i din användarkonfiguration för Codex (`~/.codex/config.toml`). För iPhone eller iPad använder du adressen som visas på enheten i stället för localhost. Förvara inloggningsuppgifter endast på din egen dator.
- Öppna en lokal Codex-session och kontrollera `codex mcp list`. Be den lista innehav och deras valutor innan du registrerar något.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Förhandsgranska en fondinlösen

Fråga: ”Matcha det här utdraget mot min fond hos Mäklare B. Förhandsgranska inlösen av 50 andelar till 1,20, avgift 0,50, i fondens valuta.” Codex skickar det matchade ID:t till `record_sell`. Kontrollera affärsdatum och återstående andelar. Med registrering påslagen godkänner du förhandsgranskningen och ber Codex verifiera den sparade raden.

För en lokal utdragsfil bör du endast ge klienten åtkomst till just den filen och be om ett utkast över oklara rader innan skrivande anrop skickas. [Codex MCP-konfiguration](https://developers.openai.com/codex/mcp/).

## Vanliga frågor

### Ger anslutningen Codex rätt att handla?

Den kan läsa och, med registrering aktiverad, uppdatera din WorthTrail-journal. Tjänsten lagrar inga inloggningsuppgifter till mäklare.

### Varför gick ett bekräftat anrop ut?

Kontrollera den aktiva sessionen och aktuellt token. Begär en ny förhandsgranskning, granska raderna igen och skicka den nya koden med oförändrade parametrar.

Inbyggda transaktionsbatchar kom på Mac i 1.4.64 och LAN-sessioner på iPhone och iPad kom i 1.4.65. Regler kontrollerade mot 1.4.69.

## Relaterade guider

- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Registrera aktie- och fondaffärer med en AI-assistent](https://worthtrail.app/sv/guides/ai-investment-tracker/)
- [Registrera ett kontoutdrag med historiska affärer i en granskad batch](https://worthtrail.app/sv/guides/bulk-investment-transactions/)
- [Investeringstransaktioner och likvidkonton](https://worthtrail.app/sv/mcp/tools/transactions/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
