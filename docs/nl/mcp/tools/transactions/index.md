[HTML](https://worthtrail.app/nl/mcp/tools/transactions/)

# Beleggingstransacties en geldmutaties

Beleggingstransacties en geldmutaties. Machtigingen, invoerparameters, resultaten en voorbeeldaanroepen. Gecontroleerd voor v1.4.69. Lees de [regels voor machtigingen, antwoorden, fouten en herhaalde verzoeken](https://worthtrail.app/nl/mcp/tools/#protocol).

## Tools op deze pagina

- [`correct_holding`](https://worthtrail.app/nl/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/nl/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/nl/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/nl/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/nl/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/nl/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/nl/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/nl/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/nl/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/nl/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/nl/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/nl/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/nl/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/nl/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/nl/mcp/tools/transactions/#update_transaction)

## `correct_holding`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: een gedateerde correctie op de werkelijke hoeveelheid bezit of de door de makelaar gerapporteerde kosten.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- |
| `asset_id` | string Vereist | Een holding, vanaf list_positions. |
| `average_cost` | number Optioneel | Gemiddelde kosten per eenheid in de valuta van het activum. minimum = 0 |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `diluted_cost` | number Optioneel | Verwaterde kosten per eenheid in de valuta van het activum, in plaats van average_cost. minimum = 0 |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `quantity` | number Optioneel | Totaal aantal eenheden dat daadwerkelijk in bezit was op de opgegeven datum. Als u dit weglaat, blijft de hoeveelheid ongewijzigd en worden alleen de kosten gecorrigeerd. |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "correct_holding",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 20,
    "average_cost": 125
  }
}
````

## `delete_transaction`

Schrijven · registratie toestaan en voorbeeld bevestigen

Dit hulpmiddel toont een voorbeeld voordat het de volgende wijziging registreert: verwijdering van een in aanmerking komende holding-, kas- of passivarecord en herberekening van het saldo ervan. Deze verwijdering kan niet ongedaan worden gemaakt.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Vereist | Van list_transactions of list_liability_transactions. |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat een tijdlijn voor de hele portefeuille, gefilterd op datum, holding, verplichting, categorie of soort.

Resultaatvelden (indien van toepassing) · `records` · `next_offset`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Optioneel | Alleen records waarbij dit item betrokken is, open of gesloten. |
| `category` | string Optioneel |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Optioneel | Op of vóór deze dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Optioneel |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Optioneel | Alleen documenten waarbij deze aansprakelijkheid betrokken is. |
| `limit` | integer Optioneel | Standaard ingesteld op 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Optioneel | Rijen om over te slaan, voor de volgende pagina. Standaard ingesteld op 0. minimum = 0 |
| `start_date` | string Optioneel | Op of na deze dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_history",
  "arguments": {
    "start_date": "2026-06-01",
    "end_date": "2026-06-30"
  }
}
````

## `list_transactions`

Lezen · agenttoegang inschakelen en de app ontgrendelen

Het antwoord bevat transacties en correcties voor één holding of boekingen voor één geldrekening, inclusief record-ID's.

Resultaatvelden (indien van toepassing) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Een open of gesloten tegoed- of geldrekening, vanaf list_positions of list_closed_positions. |
| `limit` | integer Optioneel | Standaard ingesteld op 50. maximum = 500 / minimum = 1 |

### Voorbeeldaanroep · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Schrijven · registratie toestaan en voorbeeld bevestigen

Cheques 1–100 transacties in de opgegeven volgorde. Het resultaat bevat een voorbeeld voor elke rij, of validation_failed. De hele batch gebruikt één bevestiging en produceert één vermelding in het agentwijzigingslogboek.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `items` | array[object] Vereist | Lijst met transacties in uitvoeringsvolgorde. Elke rij vereist type (cash_change, cash_interest, cash_fee, cash_transfer, buy of sell) en de parameters van het overeenkomstige individuele gereedschap. Laat confirmation binnen elke rij weg. maxItems = 100 / minItems = 1 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "record_batch_transactions",
  "arguments": {
    "items": [
      {
        "type": "buy",
        "asset_id": "00000000-0000-4000-8000-000000000001",
        "quantity": 5,
        "price": 80,
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "date": "2026-06-02"
      },
      {
        "type": "cash_fee",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 2,
        "date": "2026-06-03"
      },
      {
        "type": "cash_interest",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 4,
        "date": "2026-06-04"
      }
    ]
  }
}
````

## `record_buy`

Schrijven · registratie toestaan en voorbeeld bevestigen

Toont een voorbeeld van een aandelenaankoop of een bevestigde inschrijving voor fondseenheden in een bestaande positie. Geef de uitvoeringsprijs op bij het boeken van kosten of bij het afrekenen via een geldrekening in dezelfde valuta.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Het bedrijf, vanaf list_positions. |
| `quantity` | number Vereist | Verhandelde eenheden. exclusiveMinimum = 0 |
| `cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta die voor een aankoop betaalt of een verkoop ontvangt. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `fee` | number Optioneel | Optionele transactiekosten (commissie/belasting) in de valuta van de beleggingspositie. Voegt toe aan de aankoopkostenbasis en de kasuitstroom; wordt afgetrokken van de gerealiseerde verkoopwinst en de contante opbrengsten. Vereist prijs. minimum = 0 |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `price` | number Optioneel | Optionele prijs per eenheid in de valuta van de investeringspositie. Zonder dit verandert de investeringspositie, maar de gemiddelde kosten niet, en een verkoop boekt geen gerealiseerde winst. Vereist met cash_account_id. minimum = 0 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "record_buy",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 10,
    "price": 125,
    "fee": 1,
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "date": "2026-06-02T10:30:00-04:00"
  }
}
````

## `record_cash_change`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: een contante storting of opname in de valuta van de rekening. Gebruik een ondertekend bedrag.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Vereist | Ondertekend bedrag in de valuta van de rekening. |
| `cash_account_id` | string Vereist | ID van de geldrekening. Gebruik list_positions en selecteer een record met kind = cash. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "record_cash_change",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 500
  }
}
````

## `record_cash_fee`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: een op zichzelf staande investeringskost die van contant geld wordt afgetrokken. Geef een positief vergoedingsbedrag op.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Vereist | Positief kostenbedrag in de valuta van de rekening. exclusiveMinimum = 0 |
| `cash_account_id` | string Vereist | ID van de rekening waarvan de kosten worden afgetrokken. Gebruik list_positions en selecteer een record met kind = cash. |
| `asset_id` | string Optioneel | Het optioneel bewaren van deze vergoeding heeft betrekking op (bijvoorbeeld een ADR-bewaarrecht). |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "record_cash_fee",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 2
  }
}
````

## `record_cash_interest`

Schrijven · registratie toestaan en voorbeeld bevestigen

Dit hulpmiddel toont een voorbeeld voordat het de volgende verandering vastlegt: positieve rente bijgeschreven op contant geld en opgenomen in beleggingsinkomsten.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Vereist | Positief rentebedrag in de valuta van de rekening. exclusiveMinimum = 0 |
| `cash_account_id` | string Vereist | ID van de rekening waarop rente is gecrediteerd. Gebruik list_positions en selecteer een record met kind = cash. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "record_cash_interest",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 4
  }
}
````

## `record_cash_transfer`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: gekoppelde geldoverdracht of FX benen en commissie. Bevoorradingsbestemming gaat door voor FX.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Vereist | Bedrag dat de bronrekening verlaat in de bronvaluta. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Vereist | De rekening waar het geld vandaan komt. |
| `to_cash_account_id` | string Vereist | De rekening waarop het geld binnenkomt. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `fee` | number Optioneel | Optionele overdracht of FX commissie betaald in de valuta van de kostenrekening. Telt als investeringskosten en wordt atomair ongedaan gemaakt bij de overdracht. minimum = 0 |
| `fee_account` | string Optioneel | De rekening bracht de kosten in rekening. Voor valutaconversie is de standaardwaarde destination. Voor overboekingen in dezelfde valuta is de standaardwaarde source. source · destination |
| `fee_cash_account_id` | string Optioneel | Optionele geldrekening van een derde partij die de kosten betaalt (bijvoorbeeld USD commissie op een HKD→CNY-uitwisseling). Overschrijft fee_account. |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `received_amount` | number Optioneel | Bedrag dat in de valuta van de bestemmingsrekening arriveert. Vereist voor uitwisselingen tussen valuta; laat het bedrag weg (of match het bedrag) voor overboekingen in dezelfde valuta. exclusiveMinimum = 0 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "record_cash_transfer",
  "arguments": {
    "from_cash_account_id": "00000000-0000-4000-8000-000000000002",
    "to_cash_account_id": "00000000-0000-4000-8000-000000000003",
    "amount": 100,
    "received_amount": 720
  }
}
````

## `record_corporate_action`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: een splitsing, omgekeerde splitsing of bonusuitgifte op een in aanmerking komende holding, waarbij gebruik wordt gemaakt van de ex-datum en ratio.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Een beursgenoteerd bedrijf, vanaf list_positions. |
| `denominator` | integer Vereist | Aantal aandelen vóór de corporate action: 1 voor een 3-voor-1 splitsing, 5 voor een 1-voor-5 omgekeerde splitsing, of 10 voor 2 bonusaandelen per gehouden 10. Moet afwijken van numerator. minimum = 1 |
| `ex_date` | string Vereist | De ex-datum (YYYY-MM-DD) waarop de splitsing of bonusuitgifte van kracht wordt. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Vereist | Aandelen na de actie (bijvoorbeeld 3 voor een 3-voor-1 splitsing, 1 voor een 1-voor-5 omgekeerde splitsing, 12 voor 10-voor-2 bonus). minimum = 1 |
| `kind` | string Optioneel | Optioneel type bedrijfsactie. De standaardwaarde is split als numerator > denominator, anders reverse_split. split · reverse_split · bonus_issue |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "record_corporate_action",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "ex_date": "2026-06-02",
    "numerator": 3,
    "denominator": 1
  }
}
````

## `record_sell`

Schrijven · registratie toestaan en voorbeeld bevestigen

Toont een voorbeeld van een verkoop van aandelen of een aflossing van fondseenheden. De hoeveelheid kan de aangehouden eenheden niet overschrijden. Als u de uitvoeringsprijs opgeeft en de kosten bekend zijn, berekent de tool de gerealiseerde winst of verlies.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Het bedrijf, vanaf list_positions. |
| `quantity` | number Vereist | Verhandelde eenheden. exclusiveMinimum = 0 |
| `cash_account_id` | string Optioneel | Optionele geldrekening in dezelfde valuta die voor een aankoop betaalt of een verkoop ontvangt. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `fee` | number Optioneel | Optionele transactiekosten (commissie/belasting) in de valuta van de beleggingspositie. Voegt toe aan de aankoopkostenbasis en de kasuitstroom; wordt afgetrokken van de gerealiseerde verkoopwinst en de contante opbrengsten. Vereist prijs. minimum = 0 |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `price` | number Optioneel | Optionele prijs per eenheid in de valuta van de investeringspositie. Zonder dit verandert de investeringspositie, maar de gemiddelde kosten niet, en een verkoop boekt geen gerealiseerde winst. Vereist met cash_account_id. minimum = 0 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "record_sell",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 3,
    "price": 130,
    "fee": 1
  }
}
````

## `record_unit_yield`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: ontvangen inkomsten als extra holdingeenheden.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Vereist | Een holding, vanaf list_positions. |
| `quantity` | number Vereist | Eenheden ontvangen. exclusiveMinimum = 0 |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "record_unit_yield",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 0.5
  }
}
````

## `update_cash_transaction`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het bewerken van een ondersteunde contante boeking of gekoppelde FX overboeking. Geldige velden zijn afhankelijk van het type.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Vereist | Een contante invoer-ID van list_transactions. |
| `amount` | number Optioneel | Nieuw bedrag in de valuta van de boeking. Gebruik voor manualAdjustment een ondertekend bedrag. Gebruik voor openingBalance nul of een positief bedrag. Voor overboekingen en valutawissels is een positief bedrag vereist. |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `fee` | number | null Optioneel | Alleen voor overschrijvingen of FX-uitwisselingen: nieuw tariefbedrag in de valuta van de kostenrekening; null of 0 verwijdert de bijgevoegde vergoeding. minimum = 0 |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `received_amount` | number Optioneel | Alleen voor uitwisselingen tussen valuta FX: nieuw bedrag ontvangen in de bestemmingsvaluta. exclusiveMinimum = 0 |
| `sent_amount` | number Optioneel | Alleen voor uitwisselingen tussen valuta FX: nieuw bedrag verzonden in de bronvaluta. exclusiveMinimum = 0 |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "update_cash_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "amount": 480
  }
}
````

## `update_transaction`

Schrijven · registratie toestaan en voorbeeld bevestigen

Deze tool toont een voorbeeld voordat de volgende wijziging wordt vastgelegd: het bewerken van een transactie, het vasthouden van correcties of het rendement per eenheid. Bewerkbare velden zijn afhankelijk van het recordtype.

Resultaatvelden (indien van toepassing) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type en verplichting | Betekenis, standaardwaarden en beperkingen |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Vereist | Een koop-, verkoop- of houdcorrectie, vanaf list_transactions. |
| `action` | string Optioneel | Indien dit wordt weggelaten, blijft de bestaande handelsrichting behouden. Laat dit veld weg voor een positiecorrectie. buy · sell |
| `average_cost` | number | null Optioneel | De gemiddelde kosten per eenheid van een holdingcorrectie; null laat het uitwerken tegen de marktprijs. Alleen voor een correctie van de investeringspositie. minimum = 0 |
| `date` | string Optioneel | Wanneer het gebeurde: ISO 8601 (lokale tijd als er geen tijdsverschil is), of YYYY-MM-DD voor de middag van die dag. Standaard ingesteld op nu. Kan niet in de toekomst. |
| `fee` | number | null Optioneel | Transactiekosten in de valuta van het actief; null of 0 wist het. Standaard ingesteld op het huidige tarief. Niet voor een correctie van de beleggingspositie. minimum = 0 |
| `note` | string Optioneel | Optionele opmerking weergegeven in WorthTrail. maxLength = 500 |
| `price` | number | null Optioneel | Prijs per eenheid in de valuta van het actief; null wist het. Standaard ingesteld op de huidige prijs. Niet voor een correctie van de beleggingspositie. minimum = 0 |
| `quantity` | number Optioneel | De eenheden van een transactie (boven nul), of de investeringspositie die door een correctie wordt ingesteld. Standaard ingesteld op de huidige. |
| `confirmation` | string Optioneel | De code uit de preview van deze tool. Laat het weg om het voorbeeld te krijgen. |

### Voorbeeldaanroep · tools/call

````
{
  "name": "update_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "quantity": 4,
    "price": 120
  }
}
````

## Gerelateerde handleidingen

- [Overzicht van MCP-tools](https://worthtrail.app/nl/mcp/tools/)
- [Vermogen opvragen en beleggingstransacties vastleggen](https://worthtrail.app/nl/mcp/)
- [Versiegeschiedenis van de portefeuille en MCP](https://worthtrail.app/nl/changelog/)

[Download in de App Store](https://apps.apple.com/app/id6777620163)

Bijgewerkt op 2026-12-11
