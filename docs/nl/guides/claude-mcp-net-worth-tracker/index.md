[HTML](https://worthtrail.app/nl/guides/claude-mcp-net-worth-tracker/)

# De portefeuille opvragen en een transactie boeken met Claude Code

Gebruik Claude Code op de computer die WorthTrail kan bereiken. Begin met een vraag als 'Wat zijn mijn totale bezittingen en schulden?' Schakel opnemen in wanneer u Claude grootboekposten wilt opstellen en vereffenen.

## Maak verbinding vanaf de terminal

- Op Mac open je Agenttoegang. Op iPhone of iPad start u de sessie, staat u toegang tot het lokale netwerk toe en blijft u op het scherm Agenttoegang op vertrouwde Wi-Fi of persoonlijke hotspot.
- Gebruik op de computer de URL en het token weergegeven door WorthTrail. Voor de standaard Mac-poort registreert de onderstaande opdracht een gebruikersgerichte server. Vervang de weergegeven URL van de telefoon voor een LAN-sessie.
- Open in Claude Code `/mcp` om de verbinding te inspecteren. Vraag om `get_net_worth` en `list_positions` voordat u schrijven inschakelt.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Van de eerste lezing tot een bevestigde inzending

Probeer 'Welke van mijn fondsen heeft geregistreerde kosten?' Schakel vervolgens Agents wijzigingen laten vastleggen in en vraag 'Bekijk een voorbeeld van een aankoop van 12 extra eenheden in deze holding tegen 8.50 in zijn eigen valuta.' Controleer de investeringspositie, uitvoeringsdatum, prijs en geldrekening. Na goedkeuring verzendt Claude dezelfde argumenten met de code. Vraag naar de transactielijst van de investeringspositie om het resultaat te controleren.

## Claude Desktop- en externe connectoren

Het terminalcommando configureert Claude Code. De aangepaste externe connectoren van Anthropic maken verbinding vanuit de cloud, ook wanneer ze worden toegevoegd in Desktop-chat. Voor een apparaat-lokaal HTTP eindpunt is een clientruntime met een lokale route vereist. Controleer welk Claude oppervlak de serververbinding uitvoert voordat u een installatierecept gebruikt. [Claude Code MCP documentatie](https://code.claude.com/docs/en/mcp) · [Vereisten voor antropische connectoren](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Veelgestelde vragen

### Mijn telefoon toont een adres, maar Claude kan geen verbinding maken. Wat moet ik controleren?

Gebruik het weergegeven LAN-adres en de weergegeven poort, houd het scherm open en gebruik de huidige token. Op een computer verwijst 127.0.0.1 naar de computer zelf.

Native transactiebatches zijn in 1.4.64 op de Mac aangekomen. iPhone en iPad LAN-sessies zijn aangekomen in 1.4.65. Regels gecontroleerd aan de hand van 1.4.69.

## Gerelateerde handleidingen

- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Transacties uit een rekeningoverzicht in één keer invoeren](https://worthtrail.app/nl/guides/bulk-investment-transactions/)
- [Aandelen- en fondstransacties boeken met Codex](https://worthtrail.app/nl/guides/codex-investment-tracking/)
- [Beleggingstransacties en geldmutaties](https://worthtrail.app/nl/mcp/tools/transactions/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
