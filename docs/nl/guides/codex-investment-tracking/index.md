[HTML](https://worthtrail.app/nl/guides/codex-investment-tracking/)

# Aandelen- en fondstransacties boeken met Codex

Een lokale Codex-client kan WorthTrail over Streamable HTTP lezen en transactie-invoer voorbereiden. Gebruik een computer met toegang tot het Mac-loopback-eindpunt of tot de actieve privénetwerksessie van iPhone of iPad.

## Configureer Codex op uw computer

- Open Agenttoegang in WorthTrail. Kopieer het eindpunt en plaats het token ervan in de omgevingsvariabele `WORTHTRAIL_MCP_TOKEN` die beschikbaar is voor uw Codex proces.
- Voeg het volgende toe aan uw Codex gebruikersconfiguratie (`~/.codex/config.toml`). Voor een iPhone of iPad gebruikt u het weergegeven adres in plaats van localhost. Bewaar de inloggegevens op uw computer.
- Open een lokale Codex sessie en vink `codex mcp list` aan. Vraag het om posities en hun valuta op te sommen voordat u iets opneemt.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Bekijk een voorbeeld van een terugbetaling van een fonds

Vraag 'Verbind deze verklaring met mijn fonds onder Broker B. Bekijk een voorbeeld van de terugbetaling van 50 eenheden tegen 1.20, vergoeding 0.50, in de valuta van het fonds.' Codex levert de overeenkomende ID aan `record_sell`. Controleer de uitvoeringsdatum en resterende eenheden. Zorg ervoor dat opnemen is ingeschakeld, keur het voorbeeld goed en vraag Codex om de opgeslagen rij te verifiëren.

Voor een lokaal overzichtsbestand verleent u de clienttoepassing alleen toegang tot het relevante bestand. Vraag om een concept van dubbelzinnige rijen voordat u schrijfoproepen verzendt. [Codex MCP configuratie](https://developers.openai.com/codex/mcp/).

## Veelgestelde vragen

### Geeft het verbinden van Codex handelsautoriteit?

Het kan uw WorthTrail grootboek opvragen en, als opnemen is ingeschakeld, bijwerken. De service heeft geen inloggegevens voor makelaardij.

### Waarom is een bevestigd gesprek verlopen?

Controleer de huidige sessie en het token. Vraag een nieuwe preview aan, bekijk de rijen opnieuw en verzend de nieuwe code met ongewijzigde argumenten.

Native transactiebatches zijn in 1.4.64 op de Mac aangekomen. iPhone en iPad LAN-sessies zijn aangekomen in 1.4.65. Regels gecontroleerd aan de hand van 1.4.69.

## Gerelateerde handleidingen

- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Aandelen- en fondstransacties vastleggen met een AI-assistent](https://worthtrail.app/nl/guides/ai-investment-tracker/)
- [Transacties uit een rekeningoverzicht in één keer invoeren](https://worthtrail.app/nl/guides/bulk-investment-transactions/)
- [Beleggingstransacties en geldmutaties](https://worthtrail.app/nl/mcp/tools/transactions/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-12
