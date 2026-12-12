[HTML](https://worthtrail.app/nl/guides/codex-investment-tracking/)

# Aandelen- en fondstransacties vastleggen met Codex

Een lokale Codex-client kan WorthTrail uitlezen via Streamable HTTP en transactieboekingen voorbereiden. Gebruik een computer met toegang tot het Mac-loopback-eindpunt of tot de actieve lokale netwerksessie op je iPhone of iPad.

## Codex op je computer configureren

- Open Agenttoegang in WorthTrail. Kopieer het eindpunt en zet het token in de omgevingsvariabele `WORTHTRAIL_MCP_TOKEN` zodat je Codex-proces erbij kan.
- Voeg het onderstaande blok toe aan je Codex-gebruikersconfiguratie (`~/.codex/config.toml`). Gebruik voor een iPhone of iPad het daar getoonde adres in plaats van localhost. Bewaar toegangsgegevens op je eigen computer.
- Start een lokale Codex-sessie en controleer `codex mcp list`. Laat eerst alle posities en hun valuta's opvragen voordat je iets vastlegt.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Voorvertoning van een fondsverkoop

Vraag bijvoorbeeld: „Koppel dit afschrift aan mijn fonds bij Broker B. Toon een voorvertoning voor de verkoop van 50 participaties tegen 1,20, kosten 0,50, in de valuta van het fonds.” Codex geeft de gekoppelde ID door aan `record_sell`. Controleer de uitvoeringsdatum en de resterende participaties. Met vastleggen ingeschakeld keur je de voorvertoning goed en laat je Codex de opgeslagen regel controleren.

Geef de client bij een lokaal afschriftbestand alleen toegang tot dat specifieke bestand en vraag eerst om een concept van onduidelijke regels voordat je schrijfopdrachten verstuurt. [Codex MCP-configuratie](https://developers.openai.com/codex/mcp/).

## Veelgestelde vragen

### Krijgt Codex hiermee handelsbevoegdheid?

Codex kan je WorthTrail-logboek opvragen en, als vastleggen is ingeschakeld, bijwerken. De dienst beschikt niet over inloggegevens van je broker.

### Waarom is een bevestigde aanroep verlopen?

Controleer de actieve sessie en het huidige token. Vraag een nieuwe voorvertoning op, controleer de regels opnieuw en verstuur de nieuwe code met ongewijzigde parameters.

Native transactiebatches verschenen op de Mac in 1.4.64; LAN-sessies op iPhone en iPad volgden in 1.4.65. Regels gecontroleerd voor 1.4.69.

## Gerelateerde gidsen

- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Aandelen- en fondstransacties vastleggen met een AI-assistent](https://worthtrail.app/nl/guides/ai-investment-tracker/)
- [Een afschrift met historische transacties in één gecontroleerde batch vastleggen](https://worthtrail.app/nl/guides/bulk-investment-transactions/)
- [Beleggingstransacties en geldrekeningen](https://worthtrail.app/nl/mcp/tools/transactions/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
