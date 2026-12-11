[HTML](https://worthtrail.app/nl/guides/bulk-investment-transactions/)

# Transacties uit een rekeningoverzicht in één keer invoeren

Een assistent kan een verklaring die u deelt voorlezen, rijen voorbereiden en de eigen batchtool van WorthTrail aanroepen. Eén goedkeuring heeft betrekking op rijen 1–100. Gebruik de importeerfunctie CSV en screenshots op het apparaat als u een lijst met huidige bezittingen heeft.

## Kies het juiste startpunt

Een holdings CSV of screenshot geeft u posities, hoeveelheden en kosten op een bepaald moment. Gebruik Batchimport om kolommen in kaart te brengen of de lokaal erkende bedrijven te bekijken. Een handelsbevestiging of makelaarsverklaring heeft transacties uitgevoerd met datums en contante bewegingen. Geef dat bestand aan een clienttoepassing die het kan lezen en vraag om een gedateerde tabel. WorthTrail MCP accepteert transactieobjecten. Het heeft geen argument voor het uploaden van instructiebestanden.

## Bouw het grootboek opnieuw op in datumvolgorde

- Begin met de openingsposities en het contante geld dat feitelijk vóór de eerste rij wordt aangehouden. Match valuta's en accounttags. Controleer de bestaande geschiedenis op reeds ingevoerde rijen. Een momentopname van het huidige bezit plus dezelfde historische aankopen zouden de eenheden dubbel tellen.
- Laat de klantapplicatie sorteren op handelstijd en toon eenheden, uitvoeringsprijs, kosten, valuta en vereffeningsrekening. Houd niet-herkende lijnen opzij. Laat een afzonderlijke commissierij weg als dezelfde vergoeding al voor een transactie geldt.
- Stuur maximaal 100 rijen naar `record_batch_transactions`. Het begrijpt `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` en `cash_transfer`. Voor dividenden worden afzonderlijke dividend- of afstemmingsinstrumenten gebruikt.
- Vergelijk het voorbeeld met het afschrift, keur de hele batch goed en controleer de holdings en het afsluiten van contant geld. Voor meer dan 100 rijen zijn meerdere goedkeuringen nodig. Gebruik kleinere opeenvolgende batches als een rij afhankelijk is van een eerdere wijziging die nog moet worden vastgelegd.

## Uitgewerkt voorbeeld

Een afschrift vermeldt een aankoop van vijf ETF eenheden tegen $80, een afzonderlijk bewaarloon van $2 en $4 aan contante rente. Op een bestaande holding- en matching-geldrekening worden deze een aankoop die wordt verrekend voor $400, een contante vergoeding en contante rente. Het verwachte wisselgeld is −$398. De clienttoepassing verzendt de rijen in de volgorde die u hebt gecontroleerd.

## Fouten en veilige nieuwe pogingen

Een afgewezen voorbeeld identificeert rijindexen en retourneert geen code. Corrigeer de rijen en bekijk opnieuw een voorbeeld. Bij een commitfout herstelt de batchhandler de eerdere portfoliostatus. Een geaccepteerde batch heeft één wijzigings-ID waarmee u deze ongedaan kunt maken. Een time-out kan een succesvolle commit verbergen. Controleer agentwijzigingen en transactiegeschiedenis voordat u deze opnieuw verzendt. Deze tool heeft geen algemene garantie op dubbele sleutels of crashduurzaamheid voor afzonderlijke batches.

## Veelgestelde vragen

### Kan ik transacties van enkele jaren geleden invoeren?

Ja, binnen de datumregels van het grootboek. Een transactie kan niet voorafgaan aan de openingsdatum van de investeringspositie. Reconstrueer de openingspositie, controleer de datums en stem elke afschriftperiode af voordat u verdergaat.

### Geldt één bevestiging voor het gehele dossier?

Het betreft precies één ingediende batch met dezelfde argumenten. Voor een bestand kunnen meerdere batches of andere tools nodig zijn, elk met een eigen voorbeeld.

Native transactiebatches zijn in 1.4.64 op de Mac aangekomen. iPhone en iPad LAN-sessies zijn aangekomen in 1.4.65. Regels gecontroleerd aan de hand van 1.4.69.

## Gerelateerde handleidingen

- [Aandelen- en fondstransacties vastleggen met een AI-assistent](https://worthtrail.app/nl/guides/ai-investment-tracker/)
- [Beleggingstransacties en geldmutaties](https://worthtrail.app/nl/mcp/tools/transactions/)
- [Dividend en controle van rekeningoverzichten](https://worthtrail.app/nl/mcp/tools/income/)
- [De portefeuille opvragen en een transactie boeken met Claude Code](https://worthtrail.app/nl/guides/claude-mcp-net-worth-tracker/)
- [Aandelen- en fondstransacties boeken met Codex](https://worthtrail.app/nl/guides/codex-investment-tracking/)
- [Versiegeschiedenis van de portefeuille en MCP](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
