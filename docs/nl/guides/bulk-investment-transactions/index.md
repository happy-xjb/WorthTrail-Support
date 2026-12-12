[HTML](https://worthtrail.app/nl/guides/bulk-investment-transactions/)

# Een afschrift met historische transacties in één gecontroleerde batch vastleggen

Een assistent kan een afschrift dat je deelt uitlezen, regels voorbereiden en de native batchtool van WorthTrail aanroepen. Eén goedkeuring dekt 1 tot 100 regels. Gebruik de CSV-import of de lokale schermafbeelding-import als je een overzicht van je huidige posities hebt.

## Kies het juiste startpunt

Een CSV of schermafbeelding van je portefeuille geeft posities, aantallen en aankoopwaarden op één peildatum weer. Gebruik Batchimport om kolommen te koppelen of de lokaal herkende posities te controleren. Een nota of brokerafschrift bevat juist gedateerde uitvoeringen en kasbewegingen. Geef dat bestand aan een client die het kan lezen en vraag om een gedateerde tabel. WorthTrail MCP accepteert transactieobjecten en heeft geen parameter om afschriftbestanden rechtstreeks te uploaden.

## Bouw het logboek chronologisch op

- Begin met de werkelijke beginposities en het kassaldo vóór de eerste transactieregel. Controleer valuta's en rekeningtags, en check in je geschiedenis of regels al eerder zijn vastgelegd. Een actuele portefeuillesnapshot plus dezelfde historische aankopen telt stukken dubbel.
- Laat de client sorteren op transactietijdstip en toon aantallen, uitvoeringskoers, kosten, valuta en geldrekening. Zet niet-herkende regels apart en sla een losse provisieregel over als die kosten al in de transactie zitten.
- Stuur maximaal 100 regels naar `record_batch_transactions`. De tool ondersteunt `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` en `cash_transfer`. Dividenden gaan via de aparte dividend- of afstemmingstools.
- Vergelijk de voorvertoning met je afschrift, keur de volledige batch goed en controleer posities en eindsaldo. Meer dan 100 regels vragen meerdere goedkeuringen. Gebruik kleinere opeenvolgende batches als een regel afhankelijk is van een eerdere, nog niet vastgelegde wijziging.

## Rekenvoorbeeld

Een afschrift vermeldt de aankoop van vijf ETF-stukken tegen $80, een losse bewaarloonpost van $2 en $4 rente op de geldrekening. Op een bestaande positie en bijbehorende geldrekening levert dat een aankoop van $400, een kostenboeking en een rentebijschrijving op. De verwachte mutatie op de geldrekening is −$398. De client verstuurt de regels in de volgorde die jij hebt gecontroleerd.

## Fouten en veilig opnieuw proberen

Een afgewezen voorvertoning vermeldt de regelindexen en geeft geen bevestigingscode terug. Corrigeer de regels en vraag opnieuw een voorvertoning op. Bij een fout tijdens het opslaan herstelt de batchhandler de vorige staat van je portefeuille. Een geaccepteerde batch krijgt één wijzigings-ID waarmee je de hele batch kunt terugdraaien. Een time-out kan een geslaagde opslag verbergen: controleer altijd de agentwijzigingen en transactiegeschiedenis voordat je opnieuw verstuurt. Deze tool biedt geen algemene duplicaatsleutel of crashgarantie over afzonderlijke batches heen.

## Veelgestelde vragen

### Kan ik transacties van meerdere jaren geleden invoeren?

Ja, binnen de datumregels van het logboek. Een transactie kan niet vóór de openingsdatum van de positie liggen. Herstel eerst de beginpositie, controleer alle data en stem elke afschriftperiode af voordat je verdergaat.

### Geldt één bevestiging voor het hele bestand?

Een bevestiging geldt precies voor één ingediende batch met identieke parameters. Een bestand kan meerdere batches of andere tools vereisen, elk met een eigen voorvertoning.

Native transactiebatches verschenen op de Mac in 1.4.64; LAN-sessies op iPhone en iPad volgden in 1.4.65. Regels gecontroleerd voor 1.4.69.

## Gerelateerde gidsen

- [Aandelen- en fondstransacties vastleggen met een AI-assistent](https://worthtrail.app/nl/guides/ai-investment-tracker/)
- [Beleggingstransacties en geldrekeningen](https://worthtrail.app/nl/mcp/tools/transactions/)
- [Dividenden en afschriftafstemming](https://worthtrail.app/nl/mcp/tools/income/)
- [Gebruik Claude Code om je portefeuille uit te lezen en transacties vast te leggen](https://worthtrail.app/nl/guides/claude-mcp-net-worth-tracker/)
- [Aandelen- en fondstransacties vastleggen met Codex](https://worthtrail.app/nl/guides/codex-investment-tracking/)
- [Versiegeschiedenis](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
