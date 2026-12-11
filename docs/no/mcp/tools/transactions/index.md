[HTML](https://worthtrail.app/no/mcp/tools/transactions/)

# Verdipapirhandler og kontobevegelser

Verdipapirhandler og kontobevegelser. Tillatelser, parametere, resultater og eksempler på kall. Kontrollert for v1.4.69. Les [reglene for tillatelser, svar, feil og nye forsøk](https://worthtrail.app/no/mcp/tools/#protocol).

## Verktøy på denne siden

- [`correct_holding`](https://worthtrail.app/no/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/no/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/no/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/no/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/no/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/no/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/no/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/no/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/no/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/no/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/no/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/no/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/no/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/no/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/no/mcp/tools/transactions/#update_transaction)

## `correct_holding`

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: en datert korreksjon til det faktiske beholdningskvantumet eller dens meglerrapporterte kostnad.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | En beholdning, fra list_positions. |
| `average_cost` | number Valgfritt | Gjennomsnittlig kostnad per enhet i eiendelens valuta. minimum = 0 |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `diluted_cost` | number Valgfritt | Utvannet kostnad per enhet i eiendelens valuta, i stedet for average_cost. minimum = 0 |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `quantity` | number Valgfritt | Totalt antall enheter faktisk holdt på den angitte datoen. Hvis den utelates, forblir mengden uendret og kun kostnaden korrigeres. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: fjerning av en kvalifisert beholdning, kontanter eller gjeldspost og omberegning av saldoen. Denne slettingen kan ikke angres.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obligatorisk | Fra list_transactions eller list_liability_transactions. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder en sidestilt porteføljeomfattende tidslinje filtrert etter dato, beholdning, ansvar, kategori eller type.

Resultatfelt (som aktuelt) · `records` · `next_offset`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Valgfritt | Bare poster som involverer denne eiendelen, åpne eller lukkede. |
| `category` | string Valgfritt |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Valgfritt | På eller før denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Valgfritt |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Valgfritt | Kun poster som involverer dette ansvaret. |
| `limit` | integer Valgfritt | Standard er 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Valgfritt | Rader å hoppe over, for neste side. Standard er 0. minimum = 0 |
| `start_date` | string Valgfritt | På eller etter denne dagen. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Eksempel på kall · tools/call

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

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder handler og korreksjoner for én beholdning eller oppføringer for én kontantkonto, inkludert post-IDer.

Resultatfelt (som aktuelt) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | En åpen eller lukket beholdning eller kontantkonto, fra list_positions eller list_closed_positions. |
| `limit` | integer Valgfritt | Standard er 50. maximum = 500 / minimum = 1 |

### Eksempel på kall · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Skriving · tillat registrering og bekreft forhåndsvisningen

Kontrollerer 1–100 transaksjoner i bestillingen som er levert. Resultatet inneholder en forhåndsvisning for hver rad, eller validation_failed. Hele batchen bruker én bekreftelse og produserer én oppføring i agentens endringslogg.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `items` | array[object] Obligatorisk | Liste over transaksjoner i utførelsesordre. Hver rad krever type (cash_change, cash_interest, cash_fee, cash_transfer, buy eller sell) og parametrene til det tilsvarende individuelle verktøyet. Utelat confirmation innenfor hver rad. maxItems = 100 / minItems = 1 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av et aksjekjøp eller et bekreftet tegning for fondsandeler i en eksisterende posisjon. Angi utførelsesprisen ved registrering av gebyrer eller oppgjør via en kontantkonto i samme valuta.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | Beholdningen, fra list_positions. |
| `quantity` | number Obligatorisk | Enheter omsatt. exclusiveMinimum = 0 |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som betaler for et kjøp eller mottar et salg. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `fee` | number Valgfritt | Valgfritt transaksjonsgebyr (provisjon/skatt) i investeringsposisjonens valuta. Legger til kjøpskostnadsgrunnlag og kontantstrøm; trekker fra salgsrealisert gevinst og kontantproveny. Krever pris. minimum = 0 |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfritt | Valgfri pris per enhet i investeringsposisjonens valuta. Uten den endres investeringsposisjonen, men gjennomsnittskostnaden gjør det ikke, og et salg registrerer ingen realisert gevinst. Påkrevd med cash_account_id. minimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: et kontantinnskudd eller et uttak i kontovalutaen. Bruk et signert beløp.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatorisk | Signert beløp i kontoens valuta. |
| `cash_account_id` | string Obligatorisk | ID for kontantkontoen. Bruk list_positions og velg en post med kind = cash. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: en frittstående investeringsutgift trukket fra kontanter. Oppgi et positivt gebyrbeløp.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatorisk | Positivt gebyrbeløp i kontoens valuta. exclusiveMinimum = 0 |
| `cash_account_id` | string Obligatorisk | ID på kontoen som gebyret er trukket fra. Bruk list_positions og velg en post med kind = cash. |
| `asset_id` | string Valgfritt | Valgfritt å holde dette gebyret er knyttet til (for eksempel et ADR-depotgebyr). |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: positiv rente kreditert til kontanter og inkludert i investeringsinntekter.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatorisk | Positivt rentebeløp i kontoens valuta. exclusiveMinimum = 0 |
| `cash_account_id` | string Obligatorisk | ID for kontoen kreditert med renter. Bruk list_positions og velg en post med kind = cash. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: koblet kontantoverføring eller FX ben og provisjon. Forsyningsdestinasjonen fortsetter for FX.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatorisk | Beløp som forlater kildekontoen i kildevalutaen. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Obligatorisk | Kontoen pengene forlater. |
| `to_cash_account_id` | string Obligatorisk | Kontoen pengene kommer inn på. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `fee` | number Valgfritt | Valgfri overføring eller FX provisjon betalt i gebyrkontoens valuta. Teller som en investeringsutgift og angres atomisk med overføringen. minimum = 0 |
| `fee_account` | string Valgfritt | Kontoen belastet gebyret. For valutakonvertering er standard destination. For overføringer i samme valuta er standard source. source · destination |
| `fee_cash_account_id` | string Valgfritt | Valgfri tredjeparts kontantkonto som betaler gebyret (f.eks. USD provisjon på en HKD→CNY børs). Overstyrer fee_account. |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `received_amount` | number Valgfritt | Beløp som kommer inn på destinasjonskontoen i dens valuta. Nødvendig for bytte av valutaer; utelate (eller matche beløp) for overføringer i samme valuta. exclusiveMinimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: en splitt, omvendt splitt eller bonusutstedelse på en kvalifisert beholdning ved bruk av ex-dato og ratio.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | En børsnotert beholdning, fra list_positions. |
| `denominator` | integer Obligatorisk | Antall aksjer før selskapshandlingen: 1 for en 3-for-1 splitte, 5 for en 1-for-5 omvendt splitt, eller 10 for 2 bonusaksjer pr 10 holdt. Må avvike fra numerator. minimum = 1 |
| `ex_date` | string Obligatorisk | Ex-datoen (YYYY-MM-DD) når splitten eller bonusemisjonen trer i kraft. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Obligatorisk | Delinger etter handling (f.eks. 3 for en 3-for-1 splitte, 1 for en 1-for-5 omvendt splitt, 12 for 10-for-2 bonus). minimum = 1 |
| `kind` | string Valgfritt | Valgfri type bedriftshandling. Standard er split hvis numerator > denominator, ellers reverse_split. split · reverse_split · bonus_issue |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Viser en forhåndsvisning av et salg av aksjer eller innløsning av fondsandeler. Mengden kan ikke overstige enhetene som holdes. Hvis du spesifiserer utførelsesprisen og kostnaden er kjent, beregner verktøyet realisert gevinst eller tap.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | Beholdningen, fra list_positions. |
| `quantity` | number Obligatorisk | Enheter omsatt. exclusiveMinimum = 0 |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som betaler for et kjøp eller mottar et salg. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `fee` | number Valgfritt | Valgfritt transaksjonsgebyr (provisjon/skatt) i investeringsposisjonens valuta. Legger til kjøpskostnadsgrunnlag og kontantstrøm; trekker fra salgsrealisert gevinst og kontantproveny. Krever pris. minimum = 0 |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `price` | number Valgfritt | Valgfri pris per enhet i investeringsposisjonens valuta. Uten den endres investeringsposisjonen, men gjennomsnittskostnaden gjør det ikke, og et salg registrerer ingen realisert gevinst. Påkrevd med cash_account_id. minimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: inntekt mottatt som ekstra beholdningsenheter.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | En beholdning, fra list_positions. |
| `quantity` | number Obligatorisk | Mottatte enheter. exclusiveMinimum = 0 |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: redigering av en støttet kontantoppføring eller koblet FX-overføring. Gyldige felt avhenger av typen.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obligatorisk | En kontantinnførings-ID fra list_transactions. |
| `amount` | number Valgfritt | Nytt beløp i valutaen for oppføringen. For manualAdjustment, bruk et signert beløp. For openingBalance, bruk null eller et positivt beløp. Overføringer og valutaveksling krever et positivt beløp. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `fee` | number | null Valgfritt | Kun for overføringer eller FX bytte: nytt gebyrbeløp i gebyrkontoens valuta; null eller 0 fjerner det vedlagte gebyret. minimum = 0 |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `received_amount` | number Valgfritt | Kun for vekslinger på tvers av valuta FX: nytt beløp mottatt i destinasjonsvalutaen. exclusiveMinimum = 0 |
| `sent_amount` | number Valgfritt | Kun for vekslinger på tvers av valuta FX: nytt beløp sendt i kildevalutaen. exclusiveMinimum = 0 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: redigere en handel, holde korreksjon eller enhetsavkastning. Redigerbare felt avhenger av posttype.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obligatorisk | En kjøps-, salgs- eller beholdningskorreksjon, fra list_transactions. |
| `action` | string Valgfritt | Hvis den utelates, beholdes den eksisterende handelsretningen. Utelat dette feltet for en posisjonskorreksjon. buy · sell |
| `average_cost` | number | null Valgfritt | En beholdningskorreksjons gjennomsnittlige kostnad per enhet; null lar det utarbeides til markedspris. Kun for en investeringsposisjonskorreksjon. minimum = 0 |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `fee` | number | null Valgfritt | Transaksjonsgebyr i eiendelens valuta; null eller 0 sletter det. Standard til gjeldende avgift. Ikke for en investeringsposisjonskorreksjon. minimum = 0 |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `price` | number | null Valgfritt | Pris per enhet i eiendelens valuta; null fjerner det. Standard til gjeldende pris. Ikke for en investeringsposisjonskorreksjon. minimum = 0 |
| `quantity` | number Valgfritt | En handels enheter (over null), eller investeringsposisjonen en korreksjon setter. Standard til gjeldende. |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

## Relaterte veiledninger

- [Oversikt over MCP-verktøy](https://worthtrail.app/no/mcp/tools/)
- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Versjonshistorikk for porteføljen og MCP](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
