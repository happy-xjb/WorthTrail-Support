[HTML](https://worthtrail.app/no/mcp/tools/options/)

# Opsjonskontrakter og oppgjør

Opsjonskontrakter og oppgjør. Tillatelser, parametere, resultater og eksempler på kall. Kontrollert for v1.4.69. Les [reglene for tillatelser, svar, feil og nye forsøk](https://worthtrail.app/no/mcp/tools/#protocol).

## Verktøy på denne siden

- [`add_option_position`](https://worthtrail.app/no/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/no/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/no/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/no/mcp/tools/options/#search_option_chain)

## `add_option_position`

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: en lang eller kort posisjon fra et søkeresultat eller oppgitte kontraktsvilkår. Svaret inneholder asset_id.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- |
| `premium` | number Obligatorisk | Gjennomføringspremie per aksje i kontraktsvalutaen. minimum = 0 |
| `quantity` | integer Obligatorisk | Ikke-null hele antall kontrakter. Positiv = lang (kjøp for å åpne), negativ = kort (selg for å åpne). |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta. Lange betalinger (antall × premium × multiplikator + gebyr); korte mottak (|kvant| × premium × multiplikator − avgift). |
| `currency` | string Valgfritt | Kontraktvaluta ISO-kode ved manuell inntasting. Standard er USD. |
| `current_price` | number Valgfritt | Valgfri løpende opsjonspremie per aksje for kontrakter inngått manuelt eller i etterkant. Som standard bruker verktøyet verdien premium. minimum = 0 |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `expiration` | string Valgfritt | Utløpsdato YYYY-MM-DD (obligatorisk når result_id er utelatt). Tidligere datoer er tillatt for historisk utfylling. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Valgfritt | Valgfri åpningsprovision/gebyr i kontraktens valuta. minimum = 0 |
| `multiplier` | number Valgfritt | Kontraktmultiplikator (andeler per kontrakt) ved manuell inntasting. Standard er 100. exclusiveMinimum = 0 |
| `name` | string Valgfritt | Valgfri overstyring av visningsnavn. maxLength = 100 |
| `notes` | string Valgfritt | Valgfrie merknader vist i WorthTrail. maxLength = 500 |
| `result_id` | string Valgfritt | Fra search_option_chain for direkte markedssporede kontrakter. Utelat når du legger inn kontraktsfelt manuelt. |
| `side` | string Valgfritt | Bruk call for en kjøpsopsjon eller put for en salgsopsjon. Obligatorisk hvis du utelater result_id. call · put |
| `strike` | number Valgfritt | Innløsningskurs per aksje (påkrevd når result_id er utelatt). exclusiveMinimum = 0 |
| `tags` | object Valgfritt | Valgfrie tagger som {"tag group": "tag"}, etter navn eller id fra list_tags; null sletter en gruppe og grupper som er utelatt, beholder taggen sin. En gruppe eller tag som ikke eksisterer ennå, opprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Valgfritt | Underliggende symbol (påkrevd når result_id er utelatt), f.eks. AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: tildeling eller utøvelse, underliggende levering og valgfritt kontantoppgjør. Match den underliggende og kontraktsretningen.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | Den åpne alternativposisjonen, fra list_positions. |
| `adjust_stock_cost_by_premium` | boolean Valgfritt | Når du kjøper aksjer, rull opsjonens nettopremie inn i aksjens kostnadsgrunnlag (IBKR-konvensjon) og sett opsjonsrealisert P&L til 0. Standard er true. |
| `cash_account_id` | string Valgfritt | Valgfri kontantkonto i samme valuta som betaler for ervervede aksjer eller mottar salgsproveny. |
| `create_manual_underlying` | boolean Valgfritt | Sett til true for å opprette en manuelt verdsatt aksjebeholdning (ingen markedsdatakilde) når du kjøper aksjer uten underlying_asset_id eller underlying_result_id. Standard er false. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `kind` | string Valgfritt | Standard er assignment for korte opsjonsposisjoner og exercise for lange opsjonsposisjoner. assignment · exercise |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `stock_fee` | number Valgfritt | Valgfri provisjon på lagerleveringsbenet. minimum = 0 |
| `underlying_asset_id` | string Valgfritt | Eksisterende åpen beholdning av den underliggende aksjen for å legge til eller selge aksjer fra. Påkrevd ved salg av aksjer; når du kjøper aksjer, passerer en av underlying_asset_id, underlying_result_id eller create_manual_underlying: true. |
| `underlying_result_id` | string Valgfritt | Fra search_assets, brukt når du kjøper aksjer, skaper en ny markedssporet aksjeposisjon (nøyaktig børs og datakilde). |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Skriving · tillat registrering og bekreft forhåndsvisningen

Dette verktøyet viser en forhåndsvisning før det registrerer følgende endring: lukking av et utløpt alternativ verdiløst, eventuelt med et gebyr.

Resultatfelt (som aktuelt) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatorisk | Den åpne alternativposisjonen, fra list_positions. |
| `date` | string Valgfritt | Når det skjedde: ISO 8601 (lokal tid hvis ingen forskyvning), eller YYYY-MM-DD for middag den dagen. Standard til nå. Kan ikke være i fremtiden. |
| `fee` | number Valgfritt | Valgfritt utløps-/oppgjørsgebyr i kontraktens valuta. minimum = 0 |
| `note` | string Valgfritt | Valgfri merknad vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfritt | Koden fra dette verktøyets forhåndsvisning. Utelat det for å få forhåndsvisningen. |

### Eksempel på kall · tools/call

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

Lesing · aktiver agenttilgang og lås opp appen

Svaret inneholder opsjonsutløp og matchende kontrakter for en underliggende, med søkeresultat-IDer.

Resultatfelt (som aktuelt) · `underlying` · `expirations` · `contracts`

| Parameter | Type og krav | Betydning, standarder og begrensninger |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `underlying` | string Obligatorisk | Underliggende ticker-symbol, slik som AMD, KO, META eller AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Valgfritt | Valgfri utløpsdato (YYYY-MM-DD). Utelat for å liste opp tilgjengelige utløp og nærmeste kjede. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Valgfritt | Valgfritt maksimalt innløsningsprisfilter. minimum = 0 |
| `min_strike` | number Valgfritt | Valgfritt minimumsutløsningsprisfilter. minimum = 0 |
| `side` | string Valgfritt | For å filtrere opsjonskontrakter, bruk call eller put. call · put |
| `source` | string Valgfritt | Alternativ datakilde. Standard er yahooFinance. yahooFinance · webull |

### Eksempel på kall · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## Relaterte veiledninger

- [Oversikt over MCP-verktøy](https://worthtrail.app/no/mcp/tools/)
- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Versjonshistorikk for porteføljen og MCP](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
