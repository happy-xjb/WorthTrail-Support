[HTML](https://worthtrail.app/sv/mcp/tools/transactions/)

# Värdepappersaffärer och kontotransaktioner

Värdepappersaffärer och kontotransaktioner. Behörigheter, parametrar, resultat och exempel på anrop. Kontrollerat för v1.4.69. Läs om [behörigheter, svar, fel och nya försök](https://worthtrail.app/sv/mcp/tools/#protocol).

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: en daterad korrigering av den faktiska innehavskvantiteten eller dess mäklarrapporterade kostnad.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatoriskt | Ett innehav, från list_positions. |
| `average_cost` | number Valfritt | Genomsnittlig kostnad per enhet i tillgångens valuta. minimum = 0 |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `diluted_cost` | number Valfritt | Utspädd kostnad per enhet i tillgångens valuta istället för average_cost. minimum = 0 |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `quantity` | number Valfritt | Totalt antal enheter som faktiskt innehas på det angivna datumet. Om den utelämnas förblir kvantiteten oförändrad och endast kostnaden korrigeras. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: borttagning av ett berättigat innehav, kassa- eller skuldpost och omräkning av dess saldo. Denna borttagning kan inte ångras.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obligatoriskt | Från list_transactions eller list_liability_transactions. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller en portföljövergripande tidslinje filtrerad efter datum, innehav, ansvar, kategori eller typ.

Resultatfält (i tillämpliga fall) · `records` · `next_offset`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `asset_id` | string Valfritt | Endast poster som involverar denna tillgång, öppna eller stängda. |
| `category` | string Valfritt |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Valfritt | På eller före denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Valfritt |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Valfritt | Endast register som involverar detta ansvar. |
| `limit` | integer Valfritt | Standard är 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valfritt | Rader att hoppa över, för nästa sida. Standard är 0. minimum = 0 |
| `start_date` | string Valfritt | På eller efter denna dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Anropsexempel · tools/call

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

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller affärer och korrigeringar för ett innehav eller poster för ett kontantkonto, inklusive post-ID.

Resultatfält (i tillämpliga fall) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Ett öppet eller stängt depå eller kontantkonto, från list_positions eller list_closed_positions. |
| `limit` | integer Valfritt | Standard är 50. maximum = 500 / minimum = 1 |

### Anropsexempel · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Kontrollerar 1–100 transaktioner i den angivna beställningen. Resultatet innehåller en förhandsvisning för varje rad, eller validation_failed. Hela batchen använder en bekräftelse och producerar en post i agentändringsloggen.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `items` | array[object] Obligatoriskt | Lista över transaktioner i exekutionsorder. Varje rad kräver type (cash_change, cash_interest, cash_fee, cash_transfer, buy eller sell) och parametrarna för motsvarande individuella verktyg. Utelämna confirmation inuti varje rad. maxItems = 100 / minItems = 1 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Visar en förhandsvisning av ett aktieköp eller en bekräftad teckning av fondandelar i en befintlig position. Ange exekveringspriset vid registrering av avgifter eller avräkning via ett kontantkonto i samma valuta.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Innehavet, från list_positions. |
| `quantity` | number Obligatoriskt | Handlade andelar. exclusiveMinimum = 0 |
| `cash_account_id` | string Valfritt | Valfritt kontantkonto i samma valuta som betalar för ett köp eller tar emot en försäljning. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `fee` | number Valfritt | Valfri transaktionsavgift (provision/skatt) i placeringspositionens valuta. Lägger till köpkostnadsbas och kassautflöde; subtraherar från realiserad försäljningsvinst och kontanta intäkter. Kräver pris. minimum = 0 |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `price` | number Valfritt | Valfritt pris per enhet i placeringspositionens valuta. Utan den förändras investeringspositionen men dess genomsnittliga kostnad inte, och en försäljning noterar ingen realiserad vinst. Krävs med cash_account_id. minimum = 0 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: en kontantinsättning eller ett uttag i kontovalutan. Använd ett signerat belopp.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoriskt | Signerat belopp i kontots valuta. |
| `cash_account_id` | string Obligatoriskt | ID för kontantkontot. Använd list_positions och välj en post med kind = cash. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: en fristående investeringskostnad som dras av från kontanter. Ange ett positivt avgiftsbelopp.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoriskt | Positivt avgiftsbelopp i kontots valuta. exclusiveMinimum = 0 |
| `cash_account_id` | string Obligatoriskt | ID för kontot från vilket avgiften dras. Använd list_positions och välj en post med kind = cash. |
| `asset_id` | string Valfritt | Valfri innehav av denna avgift avser (till exempel en ADR-vårdnadsavgift). |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: positiv ränta krediteras kontant och ingår i investeringsintäkter.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoriskt | Positivt räntebelopp i kontots valuta. exclusiveMinimum = 0 |
| `cash_account_id` | string Obligatoriskt | ID för kontot krediterat med ränta. Använd list_positions och välj en post med kind = cash. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: länkad kontantöverföring eller FX ben och provision. Leveransdestinationen fortsätter för FX.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoriskt | Belopp som lämnar källkontot i källvalutan. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Obligatoriskt | Kontot pengarna lämnar. |
| `to_cash_account_id` | string Obligatoriskt | Kontot pengarna kommer in på. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `fee` | number Valfritt | Valfri överföring eller FX provision betalad i avgiftskontots valuta. Räknas som en investeringskostnad och ångras atomärt i och med överföringen. minimum = 0 |
| `fee_account` | string Valfritt | Kontot tog ut avgiften. För valutaomvandling är standardvärdet destination. För överföringar i samma valuta är standardvärdet source. source · destination |
| `fee_cash_account_id` | string Valfritt | Valfritt tredje parts kontantkonto som betalar avgiften (t.ex. USD provision på en HKD→CNY-börs). Åsidosätter fee_account. |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `received_amount` | number Valfritt | Belopp som kommer till destinationskontot i dess valuta. Krävs för utbyte över valutor; utelämna (eller matcha summan) för överföringar i samma valuta. exclusiveMinimum = 0 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: en split, omvänd split eller bonusemission på ett kvalificerat innehav med användning av ex-datum och ratio.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Ett börsnoterat innehav, från list_positions. |
| `denominator` | integer Obligatoriskt | Antal aktier före bolagsåtgärden: 1 för en 3-för-1 dela, 5 för en 1-för-5 omvänd split, eller 10 för 2 bonusaktier per 10 hölls. Måste skilja sig från numerator. minimum = 1 |
| `ex_date` | string Obligatoriskt | Ex-datumet (YYYY-MM-DD) när spliten eller bonusemissionen träder i kraft. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Obligatoriskt | Delar efter åtgärd (t.ex. 3 för en 3-för-1 dela, 1 för en 1-för-5 omvänd split, 12 för 10-för-2 bonus). minimum = 1 |
| `kind` | string Valfritt | Valfri företagsåtgärdstyp. Standard är split om numerator > denominator, annars reverse_split. split · reverse_split · bonus_issue |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Visar en förhandsvisning av en försäljning av aktier eller inlösen av fondandelar. Kvantiteten får inte överstiga de innehavda enheterna. Om du anger utförandepriset och kostnaden är känd, beräknar verktyget den realiserade vinsten eller förlusten.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Innehavet, från list_positions. |
| `quantity` | number Obligatoriskt | Handlade andelar. exclusiveMinimum = 0 |
| `cash_account_id` | string Valfritt | Valfritt kontantkonto i samma valuta som betalar för ett köp eller tar emot en försäljning. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `fee` | number Valfritt | Valfri transaktionsavgift (provision/skatt) i placeringspositionens valuta. Lägger till köpkostnadsbas och kassautflöde; subtraherar från realiserad försäljningsvinst och kontanta intäkter. Kräver pris. minimum = 0 |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `price` | number Valfritt | Valfritt pris per enhet i placeringspositionens valuta. Utan den förändras investeringspositionen men dess genomsnittliga kostnad inte, och en försäljning noterar ingen realiserad vinst. Krävs med cash_account_id. minimum = 0 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: inkomst mottagen som ytterligare innehavsenheter.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Ett innehav, från list_positions. |
| `quantity` | number Obligatoriskt | Mottagna enheter. exclusiveMinimum = 0 |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: redigera en stödd kontantpost eller länkad FX-överföring. Giltiga fält beror på dess typ.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obligatoriskt | Ett kontantinmatnings-id från list_transactions. |
| `amount` | number Valfritt | Nytt belopp i postens valuta. För manualAdjustment, använd ett signerat belopp. För openingBalance, använd noll eller ett positivt belopp. Överföringar och valutaväxling kräver ett positivt belopp. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `fee` | number | null Valfritt | Endast för överföringar eller FX byten: nytt avgiftsbelopp i avgiftskontots valuta; null eller 0 tar bort den bifogade avgiften. minimum = 0 |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `received_amount` | number Valfritt | Endast för valutaväxlingar FX: nytt belopp som tas emot i destinationsvalutan. exclusiveMinimum = 0 |
| `sent_amount` | number Valfritt | Endast för växlingar mellan FX: nytt belopp skickat i källvalutan. exclusiveMinimum = 0 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: redigera en handel, hålla korrigering eller enhetsavkastning. Redigerbara fält beror på posttyp.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obligatoriskt | En köp-, sälj- eller innehavskorrigering, från list_transactions. |
| `action` | string Valfritt | Om den utelämnas behålls den befintliga handelsriktningen. Utelämna detta fält för en positionskorrigering. buy · sell |
| `average_cost` | number | null Valfritt | En innehavskorrektions genomsnittliga kostnad per enhet; null låter det utarbetas till marknadspriset. Endast för en placeringspositionskorrigering. minimum = 0 |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `fee` | number | null Valfritt | Transaktionsavgift i tillgångens valuta; null eller 0 rensar det. Förinställer den aktuella avgiften. Inte för en placeringspositionskorrigering. minimum = 0 |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `price` | number | null Valfritt | Pris per enhet i tillgångens valuta; null rensar det. Förinställer det aktuella priset. Inte för en placeringspositionskorrigering. minimum = 0 |
| `quantity` | number Valfritt | En handels enheter (över noll), eller investeringspositionen en korrigering sätter. Standard till den nuvarande. |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

- [Referens för MCP-verktyg](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik för portföljen och MCP](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
