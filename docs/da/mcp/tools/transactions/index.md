[HTML](https://worthtrail.app/da/mcp/tools/transactions/)

# Værdipapirhandler og kontobevægelser

Værdipapirhandler og kontobevægelser. Tilladelser, parametre, resultater og eksempler på kald. Kontrolleret for v1.4.69. Læs [reglerne for tilladelser, svar, fejl og nye forsøg](https://worthtrail.app/da/mcp/tools/#protocol).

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: en dateret korrektion til den faktiske beholdningsmængde eller dens mæglerrapporterede omkostninger.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | En bedrift fra list_positions. |
| `average_cost` | number Valgfrit | Gennemsnitlig pris pr. enhed i aktivets valuta. minimum = 0 |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `diluted_cost` | number Valgfrit | Udvandet pris pr. enhed i aktivets valuta i stedet for average_cost. minimum = 0 |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `quantity` | number Valgfrit | Samlet antal enheder, der faktisk holdes på den angivne dato. Hvis den udelades, forbliver mængden uændret, og kun omkostningerne korrigeres. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: fjernelse af en berettiget beholdning, kontant- eller passivpost og genberegning af dens saldo. Denne sletning kan ikke fortrydes.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Påkrævet | Fra list_transactions eller list_liability_transactions. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder en sidedelt portefølje-dækkende tidslinje filtreret efter dato, besiddelse, ansvar, kategori eller art.

Resultatfelter (hvis relevant) · `records` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Valgfrit | Kun poster, der involverer dette aktiv, åbne eller lukkede. |
| `category` | string Valgfrit |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Valgfrit | På eller før denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Valgfrit |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Valgfrit | Kun optegnelser, der involverer dette ansvar. |
| `limit` | integer Valgfrit | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfrit | Rækker at springe over til næste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfrit | På eller efter denne dag. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kald · tools/call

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

Læsning · aktivér agentadgang, og lås appen op

Svaret indeholder handler og rettelser for én beholdning eller posteringer for én kassekonto, inklusive post-id'er.

Resultatfelter (hvis relevant) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | En åben eller lukket beholdning eller kontantkonto, fra list_positions eller list_closed_positions. |
| `limit` | integer Valgfrit | Standard er 50. maximum = 500 / minimum = 1 |

### Eksempel på kald · tools/call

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

Kontrollerer 1–100 transaktioner i den leverede ordre. Resultatet indeholder en forhåndsvisning for hver række eller validation_failed. Hele batchen bruger én bekræftelse og producerer én indtastning i agentændringsloggen.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `items` | array[object] Påkrævet | Liste over transaktioner i udførselsordre. Hver række kræver type (cash_change, cash_interest, cash_fee, cash_transfer, buy eller sell) og parametrene for det tilsvarende individuelle værktøj. Udelad confirmation inde i hver række. maxItems = 100 / minItems = 1 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Viser en forhåndsvisning af et aktiekøb eller et bekræftet tegning af fondsandele i en eksisterende position. Angiv udførelsesprisen ved registrering af gebyrer eller afregning via en kontantkonto i samme valuta.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | Bedriften, fra list_positions. |
| `quantity` | number Påkrævet | Enheder handles. exclusiveMinimum = 0 |
| `cash_account_id` | string Valgfrit | Valgfri kontantkonto i samme valuta, som betaler for et køb eller modtager et salg. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `fee` | number Valgfrit | Valgfrit transaktionsgebyr (provision/skat) i investeringspositionens valuta. Tilføjer til købsomkostningsgrundlag og kontantudstrømning; trækker fra salgsrealiseret gevinst og kontant provenu. Kræver pris. minimum = 0 |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfrit | Valgfri pris pr. enhed i investeringspositionens valuta. Uden den ændres investeringspositionen, men dens gennemsnitlige omkostninger gør det ikke, og et salg registrerer ingen realiseret gevinst. Påkrævet med cash_account_id. minimum = 0 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser en forhåndsvisning, før det registrerer følgende ændring: en kontant indbetaling eller udbetaling i kontovalutaen. Brug et underskrevet beløb.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Påkrævet | Underskrevet beløb i kontoens valuta. |
| `cash_account_id` | string Påkrævet | ID på kontantkontoen. Brug list_positions og vælg en post med kind = cash. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: en selvstændig investeringsudgift fratrukket kontanter. Angiv et positivt gebyrbeløb.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Påkrævet | Positivt gebyrbeløb i kontoens valuta. exclusiveMinimum = 0 |
| `cash_account_id` | string Påkrævet | ID på den konto, som gebyret er trukket fra. Brug list_positions og vælg en post med kind = cash. |
| `asset_id` | string Valgfrit | Valgfri afholdelse af dette gebyr vedrører (for eksempel et ADR-depotgebyr). |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: positiv rente krediteret til kontanter og inkluderet i investeringsindkomst.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Påkrævet | Positivt rentebeløb i kontoens valuta. exclusiveMinimum = 0 |
| `cash_account_id` | string Påkrævet | ID på kontoen krediteret med renter. Brug list_positions og vælg en post med kind = cash. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: forbundet kontantoverførsel eller FX ben og kommission. Forsyningsdestinationen fortsætter for FX.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Påkrævet | Beløb, der forlader kildekontoen i kildevalutaen. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Påkrævet | Kontoen pengene efterlader. |
| `to_cash_account_id` | string Påkrævet | Kontoen pengene kommer ind på. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `fee` | number Valgfrit | Valgfri overførsel eller FX kommission betalt i gebyrkontoens valuta. Tæller som en investeringsudgift og fortryder atomært ved overførslen. minimum = 0 |
| `fee_account` | string Valgfrit | Kontoen opkrævede gebyret. For valutaomregning er standarden destination. For overførsler i samme valuta er standard source. source · destination |
| `fee_cash_account_id` | string Valgfrit | Valgfri tredjepartskontantkonto, der betaler gebyret (f.eks. USD provision på en HKD→CNY børs). Tilsidesætter fee_account. |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `received_amount` | number Valgfrit | Beløb, der ankommer til destinationskontoen i dens valuta. Påkrævet for udvekslinger på tværs af valuta; udelade (eller matche beløb) for overførsler i samme valuta. exclusiveMinimum = 0 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: en opdeling, omvendt split eller bonusudstedelse på en berettiget beholdning ved brug af ex-dato og ratio.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | En børsnoteret bedrift fra list_positions. |
| `denominator` | integer Påkrævet | Antal aktier før selskabshandlingen: 1 for en 3-for-1 splitte, 5 for en 1-for-5 omvendt split, eller 10 for 2 bonusaktier pr 10 afholdt. Skal afvige fra numerator. minimum = 1 |
| `ex_date` | string Påkrævet | Ex-datoen (YYYY-MM-DD), hvor split- eller bonusudstedelsen træder i kraft. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Påkrævet | Delinger efter handling (f.eks. 3 for en 3-for-1 splitte, 1 for en 1-for-5 omvendt opdeling, 12 for 10-for-2 bonus). minimum = 1 |
| `kind` | string Valgfrit | Valgfri virksomhedshandlingstype. Standard er split hvis numerator > denominator, ellers reverse_split. split · reverse_split · bonus_issue |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Viser en forhåndsvisning af et salg af aktier eller indløsning af fondsandele. Mængden kan ikke overstige de besidde enheder. Hvis du angiver udførelsesprisen, og prisen er kendt, beregner værktøjet den realiserede gevinst eller tab.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | Bedriften, fra list_positions. |
| `quantity` | number Påkrævet | Enheder handles. exclusiveMinimum = 0 |
| `cash_account_id` | string Valgfrit | Valgfri kontantkonto i samme valuta, som betaler for et køb eller modtager et salg. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `fee` | number Valgfrit | Valgfrit transaktionsgebyr (provision/skat) i investeringspositionens valuta. Tilføjer til købsomkostningsgrundlag og kontantudstrømning; trækker fra salgsrealiseret gevinst og kontant provenu. Kræver pris. minimum = 0 |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfrit | Valgfri pris pr. enhed i investeringspositionens valuta. Uden den ændres investeringspositionen, men dens gennemsnitlige omkostninger gør det ikke, og et salg registrerer ingen realiseret gevinst. Påkrævet med cash_account_id. minimum = 0 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: indkomst modtaget som yderligere beholdningsenheder.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Påkrævet | En bedrift fra list_positions. |
| `quantity` | number Påkrævet | Modtagne enheder. exclusiveMinimum = 0 |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: redigering af en understøttet kontantpost eller linket FX-overførsel. Gyldige felter afhænger af arten.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Påkrævet | Et kontantindgangs-id fra list_transactions. |
| `amount` | number Valgfrit | Nyt beløb i indtastningens valuta. For manualAdjustment skal du bruge et underskrevet beløb. For openingBalance, brug nul eller et positivt beløb. Overførsler og valutaveksling kræver et positivt beløb. |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `fee` | number | null Valgfrit | Kun for overførsler eller FX ombytninger: nyt gebyrbeløb i gebyrkontoens valuta; null eller 0 fjerner det vedhæftede gebyr. minimum = 0 |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `received_amount` | number Valgfrit | Kun ved veksling af FX på tværs af valuta: nyt beløb modtaget i destinationsvalutaen. exclusiveMinimum = 0 |
| `sent_amount` | number Valgfrit | Kun ved veksling af FX på tværs af valuta: nyt beløb sendt i kildevalutaen. exclusiveMinimum = 0 |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

Dette værktøj viser et eksempel, før det registrerer følgende ændring: redigering af en handel, holdkorrektion eller enhedsudbytte. Redigerbare felter afhænger af posttype.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrænsninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Påkrævet | En købs-, salgs- eller beholdningskorrektion fra list_transactions. |
| `action` | string Valgfrit | Hvis den udelades, bibeholdes den eksisterende handelsretning. Udelad dette felt for en positionskorrektion. buy · sell |
| `average_cost` | number | null Valgfrit | En bedriftskorrektions gennemsnitlige omkostninger pr. enhed; null lader det udarbejdes til markedsprisen. Kun til korrektion af investeringsposition. minimum = 0 |
| `date` | string Valgfrit | Hvornår det skete: ISO 8601 (lokal tid, hvis ingen forskydning) eller YYYY-MM-DD for middag den dag. Standard til nu. Kan ikke være i fremtiden. |
| `fee` | number | null Valgfrit | Transaktionsgebyr i aktivets valuta; null eller 0 rydder det. Standard til det aktuelle gebyr. Ikke til korrektion af investeringsposition. minimum = 0 |
| `note` | string Valgfrit | Valgfri note vist i WorthTrail. maxLength = 500 |
| `price` | number | null Valgfrit | Pris pr. enhed i aktivets valuta; null rydder det. Standard til den aktuelle pris. Ikke til korrektion af investeringsposition. minimum = 0 |
| `quantity` | number Valgfrit | En handels enheder (over nul), eller investeringspositionen en korrektion sætter. Standard til den nuværende. |
| `confirmation` | string Valgfrit | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempel på kald · tools/call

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

## Relaterede vejledninger

- [Oversigt over MCP-værktøjer](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik for porteføljen og MCP](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
