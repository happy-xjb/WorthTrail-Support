[HTML](https://worthtrail.app/sv/mcp/tools/transactions/)

# Investeringstransaktioner och likvidkonton

Investeringstransaktioner och likvidkonton: behörigheter, parametrar, resultat och exempelanrop. Verifierad mot v1.4.69. Läs de [gemensamma reglerna för behörigheter, svar, fel och omförsök](https://worthtrail.app/sv/mcp/tools/#protocol).

## Verktyg på den här sidan

- [`correct_holding`](https://worthtrail.app/sv/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/sv/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/sv/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/sv/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/sv/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/sv/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/sv/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/sv/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/sv/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/sv/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/sv/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/sv/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/sv/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/sv/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/sv/mcp/tools/transactions/#update_transaction)

## `correct_holding`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en daterad korrigering av det faktiska antalet eller det anskaffningsvärde som mäklaren redovisar.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Ett innehav, från list_positions. |
| `average_cost` | number Valfri | Genomsnittlig kostnad per enhet i tillgångens valuta. minimum = 0 |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `diluted_cost` | number Valfri | Utspädd kostnad per enhet i tillgångens valuta istället för average_cost. minimum = 0 |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `quantity` | number Valfri | Totalt antal enheter som faktiskt innehas på det angivna datumet. Om den utelämnas förblir kvantiteten oförändrad och endast kostnaden korrigeras. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar borttagning av en innehavs-, likvid- eller skuldpost med omräkning av saldot. Kan inte ångras.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `transaction_id` | string Obligatorisk | Från list_transactions eller list_liability_transactions. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar en sidindelad tidslinje för hela portföljen filtrerad på datum, innehav, skuld, kategori eller typ.

Resultatfält (i förekommande fall) · `records` · `next_offset`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Valfri | Endast poster som involverar denna tillgång, öppna eller stängda. |
| `category` | string Valfri |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Valfri | På eller före denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Valfri |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Valfri | Endast poster som berör denna skuld. |
| `limit` | integer Valfri | Standard är 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfri | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `start_date` | string Valfri | På eller efter denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exempelanrop · tools/call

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

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar affärer och korrigeringar för ett innehav eller poster för ett likvidkonto inklusive post-ID:n.

Resultatfält (i förekommande fall) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Ett öppet eller stängt depå eller likvidkonto, från list_positions eller list_closed_positions. |
| `limit` | integer Valfri | Standard är 50. maximum = 500 / minimum = 1 |

### Exempelanrop · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Validerar 1–100 rader i angiven ordning och returnerar radvisa förhandsgranskningar eller validation_failed. En bekräftelse och en loggpost omfattar hela batchen.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `items` | array[object] Obligatorisk | Lista över transaktioner i exekutionsorder. Varje rad kräver type (cash_change, cash_interest, cash_fee, cash_transfer, buy eller sell) och parametrarna för motsvarande individuella verktyg. Utelämna confirmation inuti varje rad. maxItems = 100 / minItems = 1 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar ett köp eller en bekräftad fondteckning i ett befintligt innehav. Kurs krävs vid avgifter eller avräkning mot ett likvidkonto i samma valuta.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Innehavet, från list_positions. |
| `quantity` | number Obligatorisk | Handlade andelar. exclusiveMinimum = 0 |
| `cash_account_id` | string Valfri | Valfritt likvidkonto i samma valuta som betalar för ett köp eller tar emot en försäljning. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `fee` | number Valfri | Valfri transaktionsavgift (provision/skatt) i placeringspositionens valuta. Lägger till köpkostnadsbas och kassautflöde; subtraherar från realiserad försäljningsvinst och kontanta intäkter. Kräver pris. minimum = 0 |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `price` | number Valfri | Valfritt pris per enhet i placeringspositionens valuta. Utan den förändras investeringspositionen men dess genomsnittliga kostnad inte, och en försäljning noterar ingen realiserad vinst. Krävs med cash_account_id. minimum = 0 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en insättning eller ett uttag i likvidkontots valuta. Ange ett belopp med tecken.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `amount` | number Obligatorisk | Signerat belopp i kontots valuta. |
| `cash_account_id` | string Obligatorisk | ID för likvidkontot. Använd list_positions och välj en post med kind = cash. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en fristående investeringsavgift som dras från ett likvidkonto. Ange ett positivt avgiftsbelopp.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `amount` | number Obligatorisk | Positivt avgiftsbelopp i kontots valuta. exclusiveMinimum = 0 |
| `cash_account_id` | string Obligatorisk | ID för kontot från vilket avgiften dras. Använd list_positions och välj en post med kind = cash. |
| `asset_id` | string Valfri | Valfri innehav av denna avgift avser (till exempel en ADR-vårdnadsavgift). |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar positiv ränta som krediteras ett likvidkonto och ingår i investeringsintäkter.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `amount` | number Obligatorisk | Positivt räntebelopp i kontots valuta. exclusiveMinimum = 0 |
| `cash_account_id` | string Obligatorisk | ID för kontot krediterat med ränta. Använd list_positions och välj en post med kind = cash. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en länkad överföring eller valutaväxling inklusive courtage. Ange mottaget belopp i målvalutan vid växling.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `amount` | number Obligatorisk | Belopp som lämnar källkontot i källvalutan. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Obligatorisk | Kontot pengarna lämnar. |
| `to_cash_account_id` | string Obligatorisk | Kontot pengarna kommer in på. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `fee` | number Valfri | Valfri överföring eller FX provision betalad i avgiftskontots valuta. Räknas som en investeringskostnad och ångras atomärt i och med överföringen. minimum = 0 |
| `fee_account` | string Valfri | Kontot tog ut avgiften. För valutaomvandling är standardvärdet destination. För överföringar i samma valuta är standardvärdet source. source · destination |
| `fee_cash_account_id` | string Valfri | Valfritt likvidkonto i en tredje valuta som betalar avgiften (t.ex. USD-avgift vid en HKD→CNY-valutaväxling). Åsidosätter fee_account. |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `received_amount` | number Valfri | Belopp som kommer till destinationskontot i dess valuta. Krävs för utbyte över valutor; utelämna (eller matcha summan) för överföringar i samma valuta. exclusiveMinimum = 0 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en split, omvänd split eller fondemission på ett behörigt innehav utifrån ex-datum och kvot.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Ett börsnoterat innehav, från list_positions. |
| `denominator` | integer Obligatorisk | Antal aktier före bolagsåtgärden: 1 för en 3-för-1 dela, 5 för en 1-för-5 omvänd split, eller 10 för 2 bonusaktier per 10 hölls. Måste skilja sig från numerator. minimum = 1 |
| `ex_date` | string Obligatorisk | Ex-datumet (YYYY-MM-DD) när spliten eller bonusemissionen träder i kraft. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Obligatorisk | Delar efter åtgärd (t.ex. 3 för en 3-för-1 dela, 1 för en 1-för-5 omvänd split, 12 för 10-för-2 bonus). minimum = 1 |
| `kind` | string Valfri | Valfri företagsåtgärdstyp. Standard är split om numerator > denominator, annars reverse_split. split · reverse_split · bonus_issue |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en försäljning eller fondinlösen inom tillgängligt antal. En prissatt försäljning beräknar realiserad vinst när anskaffningsvärdet är känt.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Innehavet, från list_positions. |
| `quantity` | number Obligatorisk | Handlade andelar. exclusiveMinimum = 0 |
| `cash_account_id` | string Valfri | Valfritt likvidkonto i samma valuta som betalar för ett köp eller tar emot en försäljning. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `fee` | number Valfri | Valfri transaktionsavgift (provision/skatt) i placeringspositionens valuta. Lägger till köpkostnadsbas och kassautflöde; subtraherar från realiserad försäljningsvinst och kontanta intäkter. Kräver pris. minimum = 0 |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `price` | number Valfri | Valfritt pris per enhet i placeringspositionens valuta. Utan den förändras investeringspositionen men dess genomsnittliga kostnad inte, och en försäljning noterar ingen realiserad vinst. Krävs med cash_account_id. minimum = 0 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar avkastning som erhållits som extra andelar i innehavet.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Ett innehav, från list_positions. |
| `quantity` | number Obligatorisk | Mottagna enheter. exclusiveMinimum = 0 |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar redigering av en likvidpost eller länkad valutaväxling. Giltiga fält beror på posttypen.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `transaction_id` | string Obligatorisk | Ett kontantinmatnings-id från list_transactions. |
| `amount` | number Valfri | Nytt belopp i postens valuta. För manualAdjustment, använd ett signerat belopp. För openingBalance, använd noll eller ett positivt belopp. Överföringar och valutaväxling kräver ett positivt belopp. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `fee` | number | null Valfri | Endast för överföringar eller FX byten: nytt avgiftsbelopp i avgiftskontots valuta; null eller 0 tar bort den bifogade avgiften. minimum = 0 |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `received_amount` | number Valfri | Endast för valutaväxlingar FX: nytt belopp som tas emot i destinationsvalutan. exclusiveMinimum = 0 |
| `sent_amount` | number Valfri | Endast för växlingar mellan FX: nytt belopp skickat i källvalutan. exclusiveMinimum = 0 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar redigering av en affär, innehavskorrigering eller andelsavkastning. Redigerbara fält beror på posttypen.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `transaction_id` | string Obligatorisk | En köp-, sälj- eller innehavskorrigering, från list_transactions. |
| `action` | string Valfri | Om den utelämnas behålls den befintliga handelsriktningen. Utelämna detta fält för en positionskorrigering. buy · sell |
| `average_cost` | number | null Valfri | En innehavskorrektions genomsnittliga kostnad per enhet; null låter det utarbetas till marknadspriset. Endast för en placeringspositionskorrigering. minimum = 0 |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `fee` | number | null Valfri | Transaktionsavgift i tillgångens valuta; null eller 0 rensar det. Förinställer den aktuella avgiften. Inte för en placeringspositionskorrigering. minimum = 0 |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `price` | number | null Valfri | Pris per enhet i tillgångens valuta; null rensar det. Förinställer det aktuella priset. Inte för en placeringspositionskorrigering. minimum = 0 |
| `quantity` | number Valfri | En handels enheter (över noll), eller investeringspositionen en korrigering sätter. Standard till den nuvarande. |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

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

## Relaterade guider

- [WorthTrail MCP-verktygsreferens](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
