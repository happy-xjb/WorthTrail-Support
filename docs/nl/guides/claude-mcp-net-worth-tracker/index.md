[HTML](https://worthtrail.app/nl/guides/claude-mcp-net-worth-tracker/)

# Gebruik Claude Code om je portefeuille uit te lezen en transacties vast te leggen

Draai Claude Code op de Mac waarop WorthTrail staat, of op een Windows-pc of Mac in hetzelfde vertrouwde wifi-netwerk of dezelfde Persoonlijke hotspot als je iPhone of iPad. Houd WorthTrail op de voorgrond tijdens de mobiele sessie. Begin met een leesvraag zoals „Wat zijn mijn totale bezittingen en schulden?” en schakel vastleggen pas in als Claude Code boekingen mag voorbereiden en doorvoeren.

## Verbinden vanuit de terminal

- Open Agenttoegang op de Mac. Op iPhone of iPad start je de sessie, geef je toegang tot het lokale netwerk en blijf je op het scherm Agenttoegang op een vertrouwd wifi-netwerk of een Persoonlijke hotspot.
- Gebruik op de computer de URL en het token die WorthTrail toont. Voor de standaard Mac-poort registreert het onderstaande commando een server op gebruikersniveau. Vervang de URL bij een LAN-sessie door het adres dat op je telefoon staat.
- Open `/mcp` in Claude Code om de verbinding te controleren. Vraag eerst `get_net_worth` en `list_positions` op voordat je schrijven inschakelt.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## Van de eerste opvraag naar een bevestigde boeking

Probeer eerst: „Welke van mijn fondsen hebben een vastgelegde aankoopwaarde?” Schakel daarna „Agenten toestaan wijzigingen vast te leggen” in en vraag: „Toon een voorvertoning voor de aankoop van 12 extra participaties in deze positie tegen 8,50 in de eigen valuta.” Controleer positie, uitvoeringsdatum, koers en geldrekening. Na jouw goedkeuring stuurt Claude dezelfde parameters met de bevestigingscode mee. Vraag daarna de transactielijst van de positie op om het resultaat te controleren.

## Claude Desktop en externe connectors

Het terminalcommando configureert Claude Code. Externe aangepaste connectors van Anthropic maken verbinding vanuit de cloud, ook wanneer je ze toevoegt in Desktop-chat. Een lokaal HTTP-eindpunt op het apparaat vereist een clientruntime met een lokale netwerkroute. Controleer dus welke Claude-omgeving de serververbinding opzet voordat je een configuratie volgt. [Documentatie Claude Code MCP](https://code.claude.com/docs/en/mcp) · [Vereisten voor Anthropic-connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Veelgestelde vragen

### Mijn telefoon toont een adres, maar Claude kan geen verbinding maken. Wat moet ik controleren?

Gebruik exact het getoonde LAN-adres en poortnummer, houd het scherm open en gebruik het actuele token. Op een computer verwijst 127.0.0.1 altijd naar de computer zelf.

Native transactiebatches verschenen op de Mac in 1.4.64; LAN-sessies op iPhone en iPad volgden in 1.4.65. Regels gecontroleerd voor 1.4.69.

## Gerelateerde gidsen

- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Een afschrift met historische transacties in één gecontroleerde batch vastleggen](https://worthtrail.app/nl/guides/bulk-investment-transactions/)
- [Aandelen- en fondstransacties vastleggen met Codex](https://worthtrail.app/nl/guides/codex-investment-tracking/)
- [Beleggingstransacties en geldrekeningen](https://worthtrail.app/nl/mcp/tools/transactions/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
