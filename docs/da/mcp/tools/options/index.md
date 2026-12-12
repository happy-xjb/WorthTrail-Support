[HTML](https://worthtrail.app/da/mcp/tools/options/)

# Optionskontrakter og afvikling

Optionskontrakter og afvikling: tilladelser, parametre, resultater og eksempelkald. Verificeret mod v1.4.69. Læs de [fælles regler for tilladelser, svar, fejl og genforsøg](https://worthtrail.app/da/mcp/tools/#protocol).

## Værktøjer på denne side

- [`add_option_position`](https://worthtrail.app/da/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/da/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/da/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/da/mcp/tools/options/#search_option_chain)

## `add_option_position`

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af en long- eller short-optionsposition ud fra et søgeresultat eller manuelt indtastede kontraktvilkår. Returnerer asset_id.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `premium` | number Påkrævet | Udførelsespræmie pr. aktie i kontraktvalutaen. minimum = 0 |
| `quantity` | integer Påkrævet | Ikke-nul hele antal kontrakter. Positiv = lang (køb for at åbne), negativ = kort (sælg for at åbne). |
| `cash_account_id` | string Valgfri | Valgfri kontantkonto i samme valuta. Lange lønninger (antal × præmie × multiplikator + gebyr); korte modtager (|antal| × præmie × multiplikator − gebyr). |
| `currency` | string Valgfri | Kontraktvaluta ISO-kode ved manuel indtastning. Standard er USD. |
| `current_price` | number Valgfri | Valgfri aktuel optionspræmie pr. aktie for kontrakter indgået manuelt eller med tilbagevirkende kraft. Som standard bruger værktøjet værdien premium. minimum = 0 |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `expiration` | string Valgfri | Udløbsdato YYYY-MM-DD (påkrævet, når result_id er udeladt). Tidligere datoer er tilladt for historisk udfyldning. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Valgfri | Valgfri åbningsprovision/gebyr i kontraktens valuta. minimum = 0 |
| `multiplier` | number Valgfri | Kontraktmultiplikator (andele pr. kontrakt) ved manuel indtastning. Standard er 100. exclusiveMinimum = 0 |
| `name` | string Valgfri | Valgfri tilsidesættelse af visningsnavn. maxLength = 100 |
| `notes` | string Valgfri | Valgfrie noter vist i WorthTrail. maxLength = 500 |
| `result_id` | string Valgfri | Fra search_option_chain for direkte markedssporede kontrakter. Udelad ved manuel indtastning af kontraktfelter. |
| `side` | string Valgfri | Brug call for en købsoption eller put for en put-option. Påkrævet, hvis du udelader result_id. call · put |
| `strike` | number Valgfri | Indløsningspris pr. aktie (påkrævet, når result_id er udeladt). exclusiveMinimum = 0 |
| `tags` | object Valgfri | Valgfri tags som {"tag group": "tag"}, efter navn eller id fra list_tags; null rydder en gruppe, og grupper, der er udeladt, beholder deres tag. En gruppe eller et tag, der ikke eksisterer endnu, oprettes først med save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Valgfri | Underliggende symbol (påkrævet, når result_id er udeladt), f.eks. AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af tildeling eller udnyttelse, levering af det underliggende aktiv og valgfri kontantafregning. Afstem underliggende aktiv og kontraktretning.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Den åbne indstillingsposition fra list_positions. |
| `adjust_stock_cost_by_premium` | boolean Valgfri | Ved køb af aktier indregnes optionens nettopræmie i aktiens anskaffelseskurs (IBKR-konvention), og optionens realiserede gevinst/tab sættes til 0. Standard er true. |
| `cash_account_id` | string Valgfri | Valgfri kontantkonto i samme valuta, der betaler for erhvervede aktier eller modtager salgsprovenuet. |
| `create_manual_underlying` | boolean Valgfri | Indstil til true for at oprette en manuelt værdisat aktiebeholdning (ingen markedsdatakilde), når du køber aktier uden underlying_asset_id eller underlying_result_id. Standard er false. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `kind` | string Valgfri | Standarden er assignment for korte optioner og exercise for lange optioner. assignment · exercise |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `stock_fee` | number Valgfri | Valgfri kommission på lagerleveringsbenet. minimum = 0 |
| `underlying_asset_id` | string Valgfri | Eksisterende åben beholdning af den underliggende aktie til at tilføje aktier til eller sælge aktier fra. Påkrævet ved salg af aktier; når du køber aktier, skal du bestå en af underlying_asset_id, underlying_result_id eller create_manual_underlying: true. |
| `underlying_result_id` | string Valgfri | Fra search_assets, brugt ved køb af aktier skaber en ny markedssporet aktieposition (nøjagtig børs og datakilde). |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Skrivning · tillad registrering, og bekræft forhåndsvisningen

Viser en forhåndsvisning af lukning af en værdiløst udløbet option, valgfrit med gebyr.

Resultatfelter (hvis relevant) · `status` · `preview` · `change_id` · `can_undo`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `asset_id` | string Påkrævet | Den åbne indstillingsposition fra list_positions. |
| `date` | string Valgfri | Tidspunkt: ISO 8601 (lokal tid uden tidszoneforskydning) eller YYYY-MM-DD for kl. 12:00 den dag. Standard er nu. Må ikke ligge i fremtiden. |
| `fee` | number Valgfri | Valgfrit udløbs-/afregningsgebyr i kontraktvalutaen. minimum = 0 |
| `note` | string Valgfri | Valgfri note vist i WorthTrail. maxLength = 500 |
| `confirmation` | string Valgfri | Koden fra dette værktøjs forhåndsvisning. Udelad det for at få forhåndsvisningen. |

### Eksempelkald · tools/call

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

Læsning · Agentadgang aktiveret, og appen låst op

Returnerer udløbsdatoer og matchende optionskontrakter for et underliggende aktiv med resultat-ID’er.

Resultatfelter (hvis relevant) · `underlying` · `expirations` · `contracts`

| Parameter | Type og krav | Betydning, standardværdier og begrænsninger |
| --- | --- | --- |
| `underlying` | string Påkrævet | Underliggende ticker-symbol, såsom AMD, KO, META eller AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Valgfri | Valgfri udløbsdato (YYYY-MM-DD). Udelad for at angive tilgængelige udløb og den nærmeste kæde. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Valgfri | Valgfrit maksimalt strikeprisfilter. minimum = 0 |
| `min_strike` | number Valgfri | Valgfrit minimum strikepris filter. minimum = 0 |
| `side` | string Valgfri | Brug call eller put for at filtrere optionskontrakter. call · put |
| `source` | string Valgfri | Mulighed for datakilde. Standard er yahooFinance. yahooFinance · webull |

### Eksempelkald · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## Relaterede guides

- [WorthTrail MCP-værktøjsreference](https://worthtrail.app/da/mcp/tools/)
- [Se din formue og registrer handler](https://worthtrail.app/da/mcp/)
- [Versionshistorik](https://worthtrail.app/da/changelog/)

[Hent i App Store](https://apps.apple.com/app/id6777620163)

Opdateret 2026-12-11
