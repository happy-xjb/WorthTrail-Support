[HTML](https://worthtrail.app/nl/guides/ai-investment-tracker/)

# Aandelen- en fondstransacties vastleggen met een AI-assistent

Vertel een verbonden assistent wat u heeft gekocht of verkocht. WorthTrail zoekt het effect op uw beleggingsdagboek en retourneert een voorbeeld. Jij beslist of je het opneemt. De resulterende holding bevindt zich naast uw contant geld, deposito's en schulden in nettowaarde.

## Begin met de handelsbevestiging

Voor een aandelenaankoop heeft u de investeringspositie, de handelsdatum en het aantal aandelen nodig. Voeg de vulprijs en commissie toe om de kosten bij te houden. Voor een beleggingsfonds gebruikt u de bevestigde eenheden en handelt u NAV op de bevestiging. Een bedrag dat alleen van uw bank wordt afgeschreven, kan kosten inhouden of een bestelling dekken die nog in afwachting is van toewijzing.

## Van een zin tot een opgenomen transactie

- Schakel Agenttoegang in WorthTrail in en verbind uw client. Vraag het om posities te vermelden. Zorg dat het symbool, de valuta en de accounttag overeenkomen. Als dit een nieuwe holding is, bepaal dan eerst de openingspositie.
- Voor een bestaande USD positie kunt u "Registreer mijn aankoop van 10 aandelen in juni 2 voor $125, met een commissie van $1. Laat me eerst het voorbeeld zien." De agent gebruikt `record_buy` met uw holding-ID, hoeveelheid, prijs, vergoeding en datum. Een gekoppelde geldrekening moet in USD staan.
- Controleer de 10-aandeelverhoging en de vergoeding. Bij gewone aandelen en gekoppelde afwikkeling bedraagt de kasuitstroom $1,251. Goedkeuren in het gesprek. De clienttoepassing herhaalt de oproep met de bevestigingscode. Controleer de invoer met `list_transactions`.

## Een aankoop van fondseenheden en aflossing

Voor een bestaand CNY fonds wordt 'Abonneer je op 800 bevestigde eenheden op NAV 1.25, met een vergoeding van ¥2' toegewezen aan `record_buy`. “Wissel 300 eenheden in op NAV 1.30, vergoeding ¥1” wordt toegewezen aan `record_sell`. Geef de daadwerkelijke uitvoeringsdata op. Bekijk deze afzonderlijk of vraag om één batchvoorbeeld. Voor verkoop zijn voldoende eenheden vereist op de handelsdatum.

## Veelgestelde vragen

### Kan mijn assistent een screenshot lezen?

Dat is afhankelijk van de clienttoepassing en het bestandsformaat. Vraag het om een concepttabel uit te pakken en onleesbare velden te markeren. WorthTrail MCP ontvangt gestructureerde argumenten. De afzonderlijke screenshot-importeur op het apparaat van de app maakt holdings aan.

### Plaatst het een live bestelling?

Nee. Door de wijziging wordt uw persoonlijk grootboek bijgewerkt. Citaten kunnen onafhankelijk worden vernieuwd. Een makelaarsaanmelding en een orderrouteringsverbinding vallen buiten deze workflow.

Native transactiebatches zijn in 1.4.64 op de Mac aangekomen. iPhone en iPad LAN-sessies zijn aangekomen in 1.4.65. Regels gecontroleerd aan de hand van 1.4.69.

## Gerelateerde handleidingen

- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Transacties uit een rekeningoverzicht in één keer invoeren](https://worthtrail.app/nl/guides/bulk-investment-transactions/)
- [Veranderingen in posities en rendement verklaren](https://worthtrail.app/nl/guides/investment-performance/)
- [Beleggingstransacties en geldmutaties](https://worthtrail.app/nl/mcp/tools/transactions/)
- [Versiegeschiedenis van de portefeuille en MCP](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
