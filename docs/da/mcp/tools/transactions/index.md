[HTML](https://worthtrail.app/da/mcp/tools/transactions/)

# Investeringstransaktioner og kontantkonti

Investeringstransaktioner og kontantkonti: tilladelser, parametre, resultater og eksempelkald. Verificeret mod v1.4.69. Læs de [fælles regler for tilladelser, svar, fejl og genforsøg](https://worthtrail.app/da/mcp/tools/#protocol).

## Værktøjer på denne side

- [`correct_holding`](https://worthtrail.app/da/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/da/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/da/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/da/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/da/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/da/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/da/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/da/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/da/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/da/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/da/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/da/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/da/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/da/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/da/mcp/tools/transactions/#update_transaction)

## `correct_holding`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af en dateret korrektion af det faktiske antal eller den anskaffelsespris, mægleren oplyser.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | En bedrift fra list_positions. |
| `average_cost` | number Valgfri | Gennemsnitlig pris pr. enhed i aktivets valuta. minimum = 0 |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `diluted_cost` | number Valgfri | Udvandet pris pr. enhed i aktivets valuta i stedet for average_cost. minimum = 0 |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `quantity` | number Valgfri | Samlet antal enheder, der faktisk holdes på den angivne dato. Hvis den udelades, forbliver mængden uændret, og kun omkostningerne korrigeres. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af sletning af en beholdnings-, kontant- eller gældspostering med genberegning af saldoen. Kan ikke fortrydes.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `transaction_id` | string Påkrævet | Fra list_transactions eller list_liability_transactions. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer en sideopdelt tidslinje for hele porteføljen filtreret efter dato, beholdning, gæld, kategori eller type.

Resultatfelter (hvis relevant) · `records` · `next_offset`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Valgfri | Kun poster, der involverer dette aktiv, åbne eller lukkede. |
| `category` | string Valgfri |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Valgfri | På eller før denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Valgfri |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Valgfri | Kun posteringer, der vedrører denne gældspost. |
| `limit` | integer Valgfri | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfri | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfri | På eller efter denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempelkald · tools/call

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

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer handler og korrektioner for én beholdning eller posteringer for én kontantkonto inkl. post-ID’er.

Resultatfelter (hvis relevant) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | En åben eller lukket beholdning eller kontantkonto, fra list_positions eller list_closed_positions. |
| `limit` | integer Valgfri | Standard er 50. maximum = 500 / minimum = 1 |

### Eksempelkald · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Validerer 1–100 rækker i den angivne rækkefølge og returnerer rækkevise forhåndsvisninger eller validation_failed. Én bekræftelse og én logpost dækker hele batchen.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `items` | array[object] Påkrævet | Liste over transaktioner i udførselsordre. Hver række kræver type (cash_change, cash_interest, cash_fee, cash_transfer, buy eller sell) og parametrene for det tilsvarende individuelle værktøj. Udelad confirmation inde i hver række. maxItems = 100 / minItems = 1 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af et køb eller en bekræftet tegning af fondsandele i en eksisterende beholdning. Kurs er påkrævet ved gebyrer eller afregning via en kontantkonto i samme valuta.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Bedriften, fra list_positions. |
| `quantity` | number Påkrævet | Enheder handles. exclusiveMinimum = 0 |
| `cash_account_id` | string Valgfri | Valgfri kontantkonto i samme valuta, som betaler for et køb eller modtager et salg. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `fee` | number Valgfri | Valgfrit transaktionsgebyr (provision/skat) i investeringspositionens valuta. Tilføjer til købsomkostningsgrundlag og kontantudstrømning; trækker fra salgsrealiseret gevinst og kontant provenu. Kræver pris. minimum = 0 |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfri | Valgfri pris pr. enhed i investeringspositionens valuta. Uden den ændres investeringspositionen, men dens gennemsnitlige omkostninger gør det ikke, og et salg registrerer ingen realiseret gevinst. Påkrævet med cash_account_id. minimum = 0 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af en indbetaling eller hævning i kontantkontoens valuta. Brug et beløb med fortegn.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `amount` | number Påkrævet | Underskrevet beløb i kontoens valuta. |
| `cash_account_id` | string Påkrævet | ID på kontantkontoen. Brug list_positions og vælg en post med kind = cash. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af en selvstændig investeringsomkostning trukket fra en kontantkonto. Angiv et positivt beløb.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `amount` | number Påkrævet | Positivt gebyrbeløb i kontoens valuta. exclusiveMinimum = 0 |
| `cash_account_id` | string Påkrævet | ID på den konto, som gebyret er trukket fra. Brug list_positions og vælg en post med kind = cash. |
| `asset_id` | string Valgfri | Valgfri afholdelse af dette gebyr vedrører (for eksempel et ADR-depotgebyr). |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af positiv rente tilskrevet en kontantkonto og medregnet som investeringsindkomst.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `amount` | number Påkrævet | Positivt rentebeløb i kontoens valuta. exclusiveMinimum = 0 |
| `cash_account_id` | string Påkrævet | ID på kontoen krediteret med renter. Brug list_positions og vælg en post med kind = cash. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af en tilknyttet overførsel eller valutaveksling inkl. gebyr. Angiv det modtagne beløb i målvalutaen ved veksling.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `amount` | number Påkrævet | Beløb, der forlader kildekontoen i kildevalutaen. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Påkrævet | Kontoen pengene efterlader. |
| `to_cash_account_id` | string Påkrævet | Kontoen pengene kommer ind på. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `fee` | number Valgfri | Valgfri overførsel eller FX kommission betalt i gebyrkontoens valuta. Tæller som en investeringsudgift og fortryder atomært ved overførslen. minimum = 0 |
| `fee_account` | string Valgfri | Kontoen opkrævede gebyret. For valutaomregning er standarden destination. For overførsler i samme valuta er standard source. source · destination |
| `fee_cash_account_id` | string Valgfri | Valgfri kontantkonto i en tredje valuta, der betaler gebyret (f.eks. USD-gebyr ved en HKD→CNY-valutaveksling). Tilsidesætter fee_account. |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `received_amount` | number Valgfri | Beløb, der ankommer til destinationskontoen i dens valuta. Påkrævet for udvekslinger på tværs af valuta; udelade (eller matche beløb) for overførsler i samme valuta. exclusiveMinimum = 0 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af et aktiesplit, omvendt split eller fondsaktieemission på en egnet beholdning ud fra ex-dato og forhold.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | En børsnoteret bedrift fra list_positions. |
| `denominator` | integer Påkrævet | Antal aktier før selskabshandlingen: 1 for en 3-for-1 splitte, 5 for en 1-for-5 omvendt split, eller 10 for 2 bonusaktier pr 10 afholdt. Skal afvige fra numerator. minimum = 1 |
| `ex_date` | string Påkrævet | Ex-datoen (YYYY-MM-DD), hvor split- eller bonusudstedelsen træder i kraft. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Påkrævet | Delinger efter handling (f.eks. 3 for en 3-for-1 splitte, 1 for en 1-for-5 omvendt opdeling, 12 for 10-for-2 bonus). minimum = 1 |
| `kind` | string Valgfri | Valgfri virksomhedshandlingstype. Standard er split hvis numerator > denominator, ellers reverse_split. split · reverse_split · bonus_issue |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af et salg eller en fondsindløsning inden for det disponible antal. Et salg med kurs beregner realiseret gevinst, når kostprisen er kendt.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Bedriften, fra list_positions. |
| `quantity` | number Påkrævet | Enheder handles. exclusiveMinimum = 0 |
| `cash_account_id` | string Valgfri | Valgfri kontantkonto i samme valuta, som betaler for et køb eller modtager et salg. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `fee` | number Valgfri | Valgfrit transaktionsgebyr (provision/skat) i investeringspositionens valuta. Tilføjer til købsomkostningsgrundlag og kontantudstrømning; trækker fra salgsrealiseret gevinst og kontant provenu. Kræver pris. minimum = 0 |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfri | Valgfri pris pr. enhed i investeringspositionens valuta. Uden den ændres investeringspositionen, men dens gennemsnitlige omkostninger gør det ikke, og et salg registrerer ingen realiseret gevinst. Påkrævet med cash_account_id. minimum = 0 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af afkast modtaget som ekstra andele i beholdningen.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | En bedrift fra list_positions. |
| `quantity` | number Påkrævet | Modtagne enheder. exclusiveMinimum = 0 |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af redigering af en understøttet kontantpostering eller tilknyttet FX-overførsel. Gyldige felter afhænger af typen.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `transaction_id` | string Påkrævet | Et kontantindgangs-id fra list_transactions. |
| `amount` | number Valgfri | Nyt beløb i indtastningens valuta. For manualAdjustment skal du bruge et underskrevet beløb. For openingBalance, brug nul eller et positivt beløb. Overførsler og valutaveksling kræver et positivt beløb. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `fee` | number | null Valgfri | Kun for overførsler eller FX ombytninger: nyt gebyrbeløb i gebyrkontoens valuta; null eller 0 fjerner det vedhæftede gebyr. minimum = 0 |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `received_amount` | number Valgfri | Kun ved veksling af FX på tværs af valuta: nyt beløb modtaget i destinationsvalutaen. exclusiveMinimum = 0 |
| `sent_amount` | number Valgfri | Kun ved veksling af FX på tværs af valuta: nyt beløb sendt i kildevalutaen. exclusiveMinimum = 0 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af redigering af en handel, beholdningskorrektion eller andelsudlodning. Redigerbare felter afhænger af posttypen.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `transaction_id` | string Påkrævet | En købs-, salgs- eller beholdningskorrektion fra list_transactions. |
| `action` | string Valgfri | Hvis den udelades, bibeholdes den eksisterende handelsretning. Udelad dette felt for en positionskorrektion. buy · sell |
| `average_cost` | number | null Valgfri | En bedriftskorrektions gennemsnitlige omkostninger pr. enhed; null lader det udarbejdes til markedsprisen. Kun til korrektion af investeringsposition. minimum = 0 |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `fee` | number | null Valgfri | Transaktionsgebyr i aktivets valuta; null eller 0 rydder det. Standard til det aktuelle gebyr. Ikke til korrektion af investeringsposition. minimum = 0 |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `price` | number | null Valgfri | Pris pr. enhed i aktivets valuta; null rydder det. Standard til den aktuelle pris. Ikke til korrektion af investeringsposition. minimum = 0 |
| `quantity` | number Valgfri | En handels enheder (over nul), eller investeringspositionen en korrektion sætter. Standard til den nuværende. |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

## Relaterede guides

- [WorthTrail MCP-værktøjsreference](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
