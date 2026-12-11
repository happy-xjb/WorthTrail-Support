[HTML](https://worthtrail.app/sv/mcp/tools/options/)

# Optionskontrakt och avveckling

Optionskontrakt och avveckling. Behörigheter, parametrar, resultat och exempel på anrop. Kontrollerat för v1.4.69. Läs om [behörigheter, svar, fel och nya försök](https://worthtrail.app/sv/mcp/tools/#protocol).

## Verktyg på den här sidan

- [`add_option_position`](https://worthtrail.app/sv/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/sv/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/sv/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/sv/mcp/tools/options/#search_option_chain)

## `add_option_position`

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: en lång eller kort position från ett sökresultat eller tillhandahållna avtalsvillkor. Svaret innehåller asset_id.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- |
| `premium` | number Obligatoriskt | Exekutivpremie per aktie i kontraktsvalutan. minimum = 0 |
| `quantity` | integer Obligatoriskt | Hela antalet kontrakt som inte är noll. Positiv = lång (köp för att öppna), negativ = kort (sälj för att öppna). |
| `cash_account_id` | string Valfritt | Valfritt kontantkonto i samma valuta. Långa löner (antal × premium × multiplikator + avgift); korta mottagar (|kvant| × premium × multiplikator − avgift). |
| `currency` | string Valfritt | Avtalsvaluta ISO-kod vid manuell inmatning. Standard är USD. |
| `current_price` | number Valfritt | Valfri aktuell optionspremie per aktie för kontrakt som ingås manuellt eller i efterhand. Som standard använder verktyget värdet premium. minimum = 0 |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `expiration` | string Valfritt | Utgångsdatum YYYY-MM-DD (krävs när result_id utelämnas). Tidigare datum är tillåtna för historisk återfyllning. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Valfritt | Valfri öppningsprovision/avgift i kontraktsvalutan. minimum = 0 |
| `multiplier` | number Valfritt | Kontraktsmultiplikator (andelar per kontrakt) vid manuell inmatning. Standard är 100. exclusiveMinimum = 0 |
| `name` | string Valfritt | Valfri åsidosättande av visningsnamn. maxLength = 100 |
| `notes` | string Valfritt | Valfria anteckningar visas i WorthTrail. maxLength = 500 |
| `result_id` | string Valfritt | Från search_option_chain för direktspårade kontrakt. Uteslut när du anger kontraktsfält manuellt. |
| `side` | string Valfritt | Använd call för en köpoption eller put för en säljoption. Krävs om du utelämnar result_id. call · put |
| `strike` | number Valfritt | Lösenpris per aktie (krävs när result_id utelämnas). exclusiveMinimum = 0 |
| `tags` | object Valfritt | Valfria taggar som {"tag group": "tag"}, efter namn eller id från list_tags; null rensar en grupp och utelämnade grupper behåller sin tagg. En grupp eller tagg som inte finns ännu skapas först med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Valfritt | Underliggande symbol (krävs när result_id utelämnas), t.ex. AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande förändring: tilldelning eller övning, underliggande leverans och valfri kontantavräkning. Matcha den underliggande och kontraktsriktningen.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Den öppna alternativpositionen, från list_positions. |
| `adjust_stock_cost_by_premium` | boolean Valfritt | När du köper aktier, rulla optionens nettopremie in i aktiens kostnadsbas (IBKR-konvention) och ställ in realiserad P&L för option till 0. Standard är true. |
| `cash_account_id` | string Valfritt | Valfritt kontantkonto i samma valuta som betalar för förvärvade aktier eller erhåller försäljningslikvid. |
| `create_manual_underlying` | boolean Valfritt | Ställ in på true för att skapa ett manuellt värderat aktieinnehav (ingen marknadsdatakälla) vid köp av aktier utan underlying_asset_id eller underlying_result_id. Standard är false. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `kind` | string Valfritt | Standard är assignment för korta optioner och exercise för långa optioner. assignment · exercise |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `stock_fee` | number Valfritt | Valfri provision på lagerleveransbenet. minimum = 0 |
| `underlying_asset_id` | string Valfritt | Befintligt öppet innehav av den underliggande aktien att lägga till aktier till eller sälja aktier från. Krävs vid försäljning av aktier; när du köper aktier, passera en av underlying_asset_id, underlying_result_id eller create_manual_underlying: true. |
| `underlying_result_id` | string Valfritt | Från search_assets, används vid köp av aktier skapar en ny marknadsföljd aktieposition (exakt utbyte och datakälla). |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Skrivning · tillåt registrering och bekräfta förhandsvisningen

Det här verktyget visar en förhandsgranskning innan det registrerar följande ändring: att stänga ett utgånget alternativ värdelöst, eventuellt med en avgift.

Resultatfält (i tillämpliga fall) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoriskt | Den öppna alternativpositionen, från list_positions. |
| `date` | string Valfritt | När det hände: ISO 8601 (lokal tid om ingen offset), eller YYYY-MM-DD för middag den dagen. Standard till nu. Kan inte vara i framtiden. |
| `fee` | number Valfritt | Valfri utgångs-/avvecklingsavgift i kontraktsvalutan. minimum = 0 |
| `note` | string Valfritt | Valfri anteckning visas i WorthTrail. maxLength = 500 |
| `confirmation` | string Valfritt | Koden från detta verktygs förhandsgranskning. Uteslut det för att få förhandsvisningen. |

### Anropsexempel · tools/call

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

Läsning · aktivera agentåtkomst och lås upp appen

Svaret innehåller optionsförfall och matchande kontrakt för en underliggande, med sökresultat-ID.

Resultatfält (i tillämpliga fall) · `underlying` · `expirations` · `contracts`

| Parameter | Typ och krav | Mening, standardvärden och begränsningar |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `underlying` | string Obligatoriskt | Underliggande ticker-symbol, såsom AMD, KO, META eller AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Valfritt | Valfritt utgångsdatum (YYYY-MM-DD). Uteslut för att lista tillgängliga utgångsdatum och närmaste kedja. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Valfritt | Valfritt maximalt lösenprisfilter. minimum = 0 |
| `min_strike` | number Valfritt | Valfritt lägsta lösenprisfilter. minimum = 0 |
| `side` | string Valfritt | För att filtrera optionskontrakt, använd call eller put. call · put |
| `source` | string Valfritt | Alternativ datakälla. Standard är yahooFinance. yahooFinance · webull |

### Anropsexempel · tools/call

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

- [Referens för MCP-verktyg](https://worthtrail.app/sv/mcp/tools/)
- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Versionshistorik för portföljen och MCP](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
