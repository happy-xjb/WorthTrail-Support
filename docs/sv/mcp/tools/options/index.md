[HTML](https://worthtrail.app/sv/mcp/tools/options/)

# Optionskontrakt och avveckling

Optionskontrakt och avveckling: behörigheter, parametrar, resultat och exempelanrop. Verifierad mot v1.4.69. Läs de [gemensamma reglerna för behörigheter, svar, fel och omförsök](https://worthtrail.app/sv/mcp/tools/#protocol).

## Verktyg på den här sidan

- [`add_option_position`](https://worthtrail.app/sv/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/sv/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/sv/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/sv/mcp/tools/options/#search_option_chain)

## `add_option_position`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar en lång eller kort optionsposition från ett sökresultat eller manuellt angivna kontraktsvillkor. Returnerar asset_id.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `premium` | number Obligatorisk | Exekutivpremie per aktie i kontraktsvalutan. minimum = 0 |
| `quantity` | integer Obligatorisk | Hela antalet kontrakt som inte är noll. Positiv = lång (köp för att öppna), negativ = kort (sälj för att öppna). |
| `cash_account_id` | string Valfri | Valfritt likvidkonto i samma valuta. Långa löner (antal × premium × multiplikator + avgift); korta mottagar (|kvant| × premium × multiplikator − avgift). |
| `currency` | string Valfri | Avtalsvaluta ISO-kod vid manuell inmatning. Standard är USD. |
| `current_price` | number Valfri | Valfri aktuell optionspremie per aktie för kontrakt som ingås manuellt eller i efterhand. Som standard använder verktyget värdet premium. minimum = 0 |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `expiration` | string Valfri | Utgångsdatum YYYY-MM-DD (krävs när result_id utelämnas). Tidigare datum är tillåtna för historisk återfyllning. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Valfri | Valfri öppningsprovision/avgift i kontraktsvalutan. minimum = 0 |
| `multiplier` | number Valfri | Kontraktsmultiplikator (andelar per kontrakt) vid manuell inmatning. Standard är 100. exclusiveMinimum = 0 |
| `name` | string Valfri | Valfri åsidosättande av visningsnamn. maxLength = 100 |
| `notes` | string Valfri | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `result_id` | string Valfri | Från search_option_chain för direktspårade kontrakt. Uteslut när du anger kontraktsfält manuellt. |
| `side` | string Valfri | Använd call för en köpoption eller put för en säljoption. Krävs om du utelämnar result_id. call · put |
| `strike` | number Valfri | Lösenpris per aktie (krävs när result_id utelämnas). exclusiveMinimum = 0 |
| `tags` | object Valfri | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Valfri | Underliggande symbol (krävs när result_id utelämnas), t.ex. AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "add_option_position",
  "arguments": {
    "underlying": "AAPL",
    "expiration": "2027-01-15",
    "side": "put",
    "strike": 100,
    "currency": "USD",
    "quantity": -1,
    "premium": 2
  }
}
````

## `record_option_assignment`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar tilldelning eller lösen, leverans av underliggande och valfri likvidavräkning. Matcha underliggande och kontraktsriktning.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Den öppna alternativpositionen, från list_positions. |
| `adjust_stock_cost_by_premium` | boolean Valfri | Vid köp av aktier räknas optionens nettopremie in i aktiens anskaffningsvärde (IBKR-konvention) och optionens realiserade resultat sätts till 0. Standard är true. |
| `cash_account_id` | string Valfri | Valfritt likvidkonto i samma valuta som betalar för förvärvade aktier eller erhåller försäljningslikvid. |
| `create_manual_underlying` | boolean Valfri | Ställ in på true för att skapa ett manuellt värderat aktieinnehav (ingen marknadsdatakälla) vid köp av aktier utan underlying_asset_id eller underlying_result_id. Standard är false. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `kind` | string Valfri | Standard är assignment för korta optioner och exercise för långa optioner. assignment · exercise |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `stock_fee` | number Valfri | Valfri provision på lagerleveransbenet. minimum = 0 |
| `underlying_asset_id` | string Valfri | Befintligt öppet innehav av den underliggande aktien att lägga till aktier till eller sälja aktier från. Krävs vid försäljning av aktier; när du köper aktier, passera en av underlying_asset_id, underlying_result_id eller create_manual_underlying: true. |
| `underlying_result_id` | string Valfri | Från search_assets, används vid köp av aktier skapar en ny marknadsföljd aktieposition (exakt utbyte och datakälla). |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "record_option_assignment",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "kind": "assignment",
    "underlying_asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_option_expiration`

Skrivning · tillåt registrering och bekräfta förhandsgranskningen

Förhandsgranskar stängning av en värdelöst förfallen option, valfritt med avgift.

Resultatfält (i förekommande fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `asset_id` | string Obligatorisk | Den öppna alternativpositionen, från list_positions. |
| `date` | string Valfri | Tidpunkt: ISO 8601 (lokal tid utan tidszonsförskjutning) eller YYYY-MM-DD för kl. 12:00 den dagen. Standard är nu. Får inte ligga i framtiden. |
| `fee` | number Valfri | Valfri utgångs-/avvecklingsavgift i kontraktsvalutan. minimum = 0 |
| `note` | string Valfri | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfri | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Exempelanrop · tools/call

````
{
  "name": "record_option_expiration",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "fee": 1
  }
}
````

## `search_option_chain`

Läsning · Agentåtkomst aktiverad och appen upplåst

Returnerar förfallodatum och matchande optionskontrakt för ett underliggande värdepapper, med resultat-ID:n.

Resultatfält (i förekommande fall) · `underlying` · `expirations` · `contracts`

| Parameter | Typ och krav | Betydelse, standardvärden och begränsningar |
| --- | --- | --- |
| `underlying` | string Obligatorisk | Underliggande ticker-symbol, såsom AMD, KO, META eller AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Valfri | Valfritt utgångsdatum (YYYY-MM-DD). Uteslut för att lista tillgängliga utgångsdatum och närmaste kedja. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Valfri | Valfritt maximalt lösenprisfilter. minimum = 0 |
| `min_strike` | number Valfri | Valfritt lägsta lösenprisfilter. minimum = 0 |
| `side` | string Valfri | För att filtrera optionskontrakt, använd call eller put. call · put |
| `source` | string Valfri | Alternativ datakälla. Standard är yahooFinance. yahooFinance · webull |

### Exempelanrop · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## Relaterade guider

- [WorthTrail MCP-verktygsreferens](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
