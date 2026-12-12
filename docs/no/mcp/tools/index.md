[HTML](https://worthtrail.app/no/mcp/tools/)

# WorthTrail MCP-verktøyreferanse

Denne referansen bygger på `tools/list`-katalogen i WorthTrail 1.4.69. Finn et verktøy etter oppgave, og bruk ID-er fra din egen portefølje for å bygge kallet.

## Finn et verktøy etter oppgave

- [Portefølje, avkastning og snapshots](https://worthtrail.app/no/mcp/tools/portfolio/) (19) [`create_snapshot`](https://worthtrail.app/no/mcp/tools/portfolio/#create_snapshot), [`delete_snapshots`](https://worthtrail.app/no/mcp/tools/portfolio/#delete_snapshots), [`get_allocation`](https://worthtrail.app/no/mcp/tools/portfolio/#get_allocation), [`get_asset_history`](https://worthtrail.app/no/mcp/tools/portfolio/#get_asset_history), [`get_cost_basis`](https://worthtrail.app/no/mcp/tools/portfolio/#get_cost_basis), [`get_daily_earnings`](https://worthtrail.app/no/mcp/tools/portfolio/#get_daily_earnings), [`get_data_status`](https://worthtrail.app/no/mcp/tools/portfolio/#get_data_status), [`get_drawdown`](https://worthtrail.app/no/mcp/tools/portfolio/#get_drawdown), [`get_exchange_rates`](https://worthtrail.app/no/mcp/tools/portfolio/#get_exchange_rates), [`get_fire`](https://worthtrail.app/no/mcp/tools/portfolio/#get_fire), [`get_net_worth`](https://worthtrail.app/no/mcp/tools/portfolio/#get_net_worth), [`get_performance`](https://worthtrail.app/no/mcp/tools/portfolio/#get_performance), [`get_snapshot_detail`](https://worthtrail.app/no/mcp/tools/portfolio/#get_snapshot_detail), [`get_snapshots`](https://worthtrail.app/no/mcp/tools/portfolio/#get_snapshots), [`list_liabilities`](https://worthtrail.app/no/mcp/tools/portfolio/#list_liabilities), [`list_positions`](https://worthtrail.app/no/mcp/tools/portfolio/#list_positions), [`list_snapshot_records`](https://worthtrail.app/no/mcp/tools/portfolio/#list_snapshot_records), [`set_base_currency`](https://worthtrail.app/no/mcp/tools/portfolio/#set_base_currency), [`update_fire_settings`](https://worthtrail.app/no/mcp/tools/portfolio/#update_fire_settings)
- [Investeringstransaksjoner og kontantkontoer](https://worthtrail.app/no/mcp/tools/transactions/) (15) [`correct_holding`](https://worthtrail.app/no/mcp/tools/transactions/#correct_holding), [`delete_transaction`](https://worthtrail.app/no/mcp/tools/transactions/#delete_transaction), [`list_history`](https://worthtrail.app/no/mcp/tools/transactions/#list_history), [`list_transactions`](https://worthtrail.app/no/mcp/tools/transactions/#list_transactions), [`record_batch_transactions`](https://worthtrail.app/no/mcp/tools/transactions/#record_batch_transactions), [`record_buy`](https://worthtrail.app/no/mcp/tools/transactions/#record_buy), [`record_cash_change`](https://worthtrail.app/no/mcp/tools/transactions/#record_cash_change), [`record_cash_fee`](https://worthtrail.app/no/mcp/tools/transactions/#record_cash_fee), [`record_cash_interest`](https://worthtrail.app/no/mcp/tools/transactions/#record_cash_interest), [`record_cash_transfer`](https://worthtrail.app/no/mcp/tools/transactions/#record_cash_transfer), [`record_corporate_action`](https://worthtrail.app/no/mcp/tools/transactions/#record_corporate_action), [`record_sell`](https://worthtrail.app/no/mcp/tools/transactions/#record_sell), [`record_unit_yield`](https://worthtrail.app/no/mcp/tools/transactions/#record_unit_yield), [`update_cash_transaction`](https://worthtrail.app/no/mcp/tools/transactions/#update_cash_transaction), [`update_transaction`](https://worthtrail.app/no/mcp/tools/transactions/#update_transaction)
- [Beholdninger, kontoer og tagger](https://worthtrail.app/no/mcp/tools/assets/) (17) [`add_cash_account`](https://worthtrail.app/no/mcp/tools/assets/#add_cash_account), [`add_manual_asset`](https://worthtrail.app/no/mcp/tools/assets/#add_manual_asset), [`add_market_asset`](https://worthtrail.app/no/mcp/tools/assets/#add_market_asset), [`add_market_assets`](https://worthtrail.app/no/mcp/tools/assets/#add_market_assets), [`close_position`](https://worthtrail.app/no/mcp/tools/assets/#close_position), [`delete_asset`](https://worthtrail.app/no/mcp/tools/assets/#delete_asset), [`delete_asset_price`](https://worthtrail.app/no/mcp/tools/assets/#delete_asset_price), [`delete_tag_group`](https://worthtrail.app/no/mcp/tools/assets/#delete_tag_group), [`list_asset_prices`](https://worthtrail.app/no/mcp/tools/assets/#list_asset_prices), [`list_closed_positions`](https://worthtrail.app/no/mcp/tools/assets/#list_closed_positions), [`list_deleted_records`](https://worthtrail.app/no/mcp/tools/assets/#list_deleted_records), [`list_tags`](https://worthtrail.app/no/mcp/tools/assets/#list_tags), [`record_asset_price`](https://worthtrail.app/no/mcp/tools/assets/#record_asset_price), [`save_tag_group`](https://worthtrail.app/no/mcp/tools/assets/#save_tag_group), [`search_assets`](https://worthtrail.app/no/mcp/tools/assets/#search_assets), [`update_asset`](https://worthtrail.app/no/mcp/tools/assets/#update_asset), [`update_closing_record`](https://worthtrail.app/no/mcp/tools/assets/#update_closing_record)
- [Utbytter og avstemming av utskrifter](https://worthtrail.app/no/mcp/tools/income/) (12) [`get_dividend_forecast`](https://worthtrail.app/no/mcp/tools/income/#get_dividend_forecast), [`get_dividend_settings`](https://worthtrail.app/no/mcp/tools/income/#get_dividend_settings), [`get_reconciliation`](https://worthtrail.app/no/mcp/tools/income/#get_reconciliation), [`list_dividend_events`](https://worthtrail.app/no/mcp/tools/income/#list_dividend_events), [`list_dividends`](https://worthtrail.app/no/mcp/tools/income/#list_dividends), [`record_reconciliation`](https://worthtrail.app/no/mcp/tools/income/#record_reconciliation), [`record_statement_dividend`](https://worthtrail.app/no/mcp/tools/income/#record_statement_dividend), [`set_dividend_basis_tag_group`](https://worthtrail.app/no/mcp/tools/income/#set_dividend_basis_tag_group), [`set_dividend_ignored`](https://worthtrail.app/no/mcp/tools/income/#set_dividend_ignored), [`update_dividend_default`](https://worthtrail.app/no/mcp/tools/income/#update_dividend_default), [`update_dividend_record`](https://worthtrail.app/no/mcp/tools/income/#update_dividend_record), [`update_dividend_setting`](https://worthtrail.app/no/mcp/tools/income/#update_dividend_setting)
- [Gjeld, tidsinnskudd og faste planer](https://worthtrail.app/no/mcp/tools/plans/) (16) [`add_liability`](https://worthtrail.app/no/mcp/tools/plans/#add_liability), [`delete_liability`](https://worthtrail.app/no/mcp/tools/plans/#delete_liability), [`list_liability_transactions`](https://worthtrail.app/no/mcp/tools/plans/#list_liability_transactions), [`list_plan_occurrences`](https://worthtrail.app/no/mcp/tools/plans/#list_plan_occurrences), [`list_recurring_plans`](https://worthtrail.app/no/mcp/tools/plans/#list_recurring_plans), [`list_term_deposit_events`](https://worthtrail.app/no/mcp/tools/plans/#list_term_deposit_events), [`list_term_deposits`](https://worthtrail.app/no/mcp/tools/plans/#list_term_deposits), [`open_term_deposit`](https://worthtrail.app/no/mcp/tools/plans/#open_term_deposit), [`record_liability_increase`](https://worthtrail.app/no/mcp/tools/plans/#record_liability_increase), [`record_liability_repayment`](https://worthtrail.app/no/mcp/tools/plans/#record_liability_repayment), [`save_investment_plan`](https://worthtrail.app/no/mcp/tools/plans/#save_investment_plan), [`save_repayment_plan`](https://worthtrail.app/no/mcp/tools/plans/#save_repayment_plan), [`set_liability_balance`](https://worthtrail.app/no/mcp/tools/plans/#set_liability_balance), [`set_plan_state`](https://worthtrail.app/no/mcp/tools/plans/#set_plan_state), [`settle_term_deposit`](https://worthtrail.app/no/mcp/tools/plans/#settle_term_deposit), [`update_liability`](https://worthtrail.app/no/mcp/tools/plans/#update_liability)
- [Opsjonskontrakter og oppgjør](https://worthtrail.app/no/mcp/tools/options/) (4) [`add_option_position`](https://worthtrail.app/no/mcp/tools/options/#add_option_position), [`record_option_assignment`](https://worthtrail.app/no/mcp/tools/options/#record_option_assignment), [`record_option_expiration`](https://worthtrail.app/no/mcp/tools/options/#record_option_expiration), [`search_option_chain`](https://worthtrail.app/no/mcp/tools/options/#search_option_chain)
- [Agentendringer og sikkerhetskopier](https://worthtrail.app/no/mcp/tools/access/) (4) [`get_backup_status`](https://worthtrail.app/no/mcp/tools/access/#get_backup_status), [`list_agent_changes`](https://worthtrail.app/no/mcp/tools/access/#list_agent_changes), [`undo_agent_change`](https://worthtrail.app/no/mcp/tools/access/#undo_agent_change), [`upload_backup`](https://worthtrail.app/no/mcp/tools/access/#upload_backup)

## Tilkobling, tillatelser og svar

Slå på Agenttilgang, lås opp WorthTrail og vent til journalen er lastet inn. Send autentiserte forespørsler til Mac-ens loopback-endepunkt eller det aktive LAN-endepunktet på iPhone eller iPad. Hver POST til `/mcp` krever gjeldende Bearer-token. Skrivekall krever i tillegg «Tillat agenter å registrere endringer». Discovery lister opp alle verktøydefinisjoner selv om skriving er slått av. Gratisgrensen dekker ti samlede eiendeler, kontantkontoer og gjeldsposter; transaksjoner på eksisterende posisjoner bruker ikke kvote.

Eksemplene viser `params` i et JSON-RPC-kall til `tools/call`. Bytt ut eksempel-UUID-er, datoer og beløp med oppslåtte ID-er og faktiske data fra utskriften. Vellykkede lesekall returnerer JSON i `result.structuredContent` og en tekstgjengivelse i `content`. Hver oppføring beskriver resultatet sitt. Ved sideinndelte lesinger sender du `next_offset` som neste forskyvning til verdien er null.

En skriveforhåndsvisning returnerer `status: needs_confirmation`, `preview`, `confirmation` og `expires_in_seconds`. Klienten viser forhåndsvisningen, innhenter din godkjenning og sender samme verktøy og parametere på nytt med engangskoden. Koder varer som standard i ti minutter (2, 5, 10, 30 eller 60 minutter kan velges). Serveren kontrollerer token, innstillinger, parametere og kode; menneskelig godkjenning skjer i klienten. En vellykket endring returnerer normalt `status: recorded`, forhåndsvisningen, `change_id` og `can_undo`. Angring oppretter ikke en ny endrings-ID.

Et ugyldig token gir HTTP 401; en avvist origin eller vert gir HTTP 403. Parameter- og låsefeil returnerer `result.isError` med en feilmelding. Et ukjent verktøynavn gir JSON-RPC −32602. Sjekk også strukturert status ved valideringsfeil i batcher. Rett opp inndata og be om ny forhåndsvisning etter en utløpt eller brukt kode.

HTTP-forespørselskroppen er begrenset til 1 MiB; større forespørsler får HTTP 413. Grensen for antall transaksjonsrader kontrolleres separat.

## Konvensjoner for dato, valuta og parametere

Bruk JSON-tall for beløp, kurser, antall og gebyrer samt støttede ISO-valutakoder. Rapporter bruker basisvalutaen som standard. Handler bruker beholdningens valuta, og valgfritt kontantoppgjør krever en konto i samme valuta. Bruk ISO 8601 med tidssoneforskyvning for handelstidspunkter; uten forskyvning gjelder enhetens lokale tid. En ren YYYY-MM-DD ved en handel betyr kl. 12:00 lokal tid. Datointervallfiltre godtar YYYY-MM-DD, og utskriftsavstemming godtar også en IANA-tidssone. Prosenter oppgis som desimaltall, slik at 0,05 betyr 5 %.

Tabellene viser påkrevde og valgfrie felt, nøstede typer og oppgitte begrensninger. Utelatte verdier følger angitte standarder eller betingede regler: nye planer krever frekvens, CUSTOM-intervaller krever to datoer, og et tidsinnskudd krever nøyaktig én løpetids- eller utløpsangivelse. Sjekk verktøyets formål for gjeldende eiendels- eller posteringstype. På enheten returnerer `initialize` versjonen i `serverInfo.version`. [Last ned inndataskjemaer og annotasjoner](https://worthtrail.app/mcp/tools/schema.json).

To håndterere spesialiserer den delte beskrivelsen av valutafeltet i råskjemaet: På search_assets filtrerer det resultatene (ingen valutabegrensning når det utelates). Et utskriftsutbytte bruker beholdningens valuta som standard, også i en avstemmingsbatch. Tabellene dokumenterer disse reglene, mens de nedlastbare skjemaene bevarer de annonserte definisjonene.

## Transaksjonsbatcher, feil og nye forsøk

`record_batch_transactions` godtar 1–100 objekter, hvert med en `type` og tilhørende parametere fra enkeltverktøyet. Støttede typer er `buy`, `sell`, `cash_change`, `cash_interest`, `cash_fee` og `cash_transfer`. Kalleren bestemmer rekkefølgen. Enhver ugyldig rad returnerer `validation_failed`, nullbaserte radindekser og feil uten kode. Bekreftelse lagrer radene i rekkefølge; en feil under lagring gjenoppretter forrige porteføljetilstand. En vellykket batch loggføres og kan angres samlet. Atomisitet på tvers av batcher og gjenoppretting etter prosessavbrudd inngår ikke i garantien.

Vanlige handler og transaksjonsbatcher har ingen generell ekstern handels-ID, duplikatfilter eller idempotensnøkkel. Bekreftelseskoden hindrer gjenbruk av akkurat den koden, men en ny forhåndsvisning kan registrere de samme handlene to ganger. Sjekk logg og journal etter et tapt svar. Utskriftsutbytter og avstemming har derimot egne regler for nye forsøk via `reference` og `batch_id`: Et samsvarende nytt forsøk kan returnere `already_recorded` med `operation_id`, mens motstridende parametere avvises. Hvert radarray ved avstemming godtar maksimalt 1 000 oppføringer. `add_market_assets` åpner opptil 50 børsnoterte beholdninger med egen kontroll mot dupliserte symboler.

## Ett kjøp, fra forhåndsvisning til bekreftelse

Bytt ut eksempel-UUID-en med en reell beholdning som er åpnet før handelsdatoen, og send forhåndsvisningskallet først.

````
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "record_buy",
    "arguments": {
      "asset_id": "00000000-0000-4000-8000-000000000001",
      "quantity": 10,
      "price": 125,
      "fee": 1,
      "date": "2026-06-02T10:30:00-04:00"
    }
  }
}
````

Kontroller antall, kurs, gebyrer, tidspunkt og beholdningsendring i structuredContent.preview. Etter godkjenning erstatter du CODE_FROM_PREVIEW med den gyldige bekreftelseskoden fra svaret, mens beholdnings-ID og alle handelsparametere forblir uendret.

````
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "record_buy",
    "arguments": {
      "asset_id": "00000000-0000-4000-8000-000000000001",
      "quantity": 10,
      "price": 125,
      "fee": 1,
      "date": "2026-06-02T10:30:00-04:00",
      "confirmation": "CODE_FROM_PREVIEW"
    }
  }
}
````

Ved suksess sjekker du status og change_id, og kaller deretter list_transactions med samme asset_id. For batchinnlegging gjelder de samme to trinnene for hele items-arrayet, inkludert rekkefølgen.

## Støttede valutakoder

AED · AFN · ALL · AMD · AOA · ARS · AUD · AZN · BAM · BBD · BDT · BHD · BMD · BND · BOB · BRL · BSD · BTN · BWP · BYN · BZD · CAD · CDF · CHF · CLP · CNY · COP · CRC · CVE · CZK · DKK · DOP · DZD · EGP · EUR · FJD · GBP · GEL · GHS · GMD · GTQ · GYD · HKD · HNL · HUF · IDR · ILS · INR · IQD · ISK · JMD · JOD · JPY · KES · KGS · KHR · KRW · KWD · KYD · KZT · LAK · LBP · LKR · LRD · LYD · MAD · MDL · MGA · MKD · MMK · MNT · MOP · MRU · MUR · MVR · MWK · MXN · MYR · MZN · NAD · NGN · NIO · NOK · NPR · NZD · OMR · PAB · PEN · PGK · PHP · PKR · PLN · PYG · QAR · RON · RSD · RUB · RWF · SAR · SBD · SCR · SEK · SGD · SLE · SRD · STN · SZL · THB · TJS · TMT · TND · TOP · TRY · TTD · TWD · TZS · UAH · UGX · USD · UYU · UZS · VES · VND · VUV · XAF · XCD · XOF · YER · ZAR · ZMW · ZWG

## Relaterte guider

- [Se formuen og registrer handler](https://worthtrail.app/no/mcp/)
- [Legg inn en oversikt over historiske handler i én kontrollert batch](https://worthtrail.app/no/guides/bulk-investment-transactions/)
- [Versjonshistorikk](https://worthtrail.app/no/changelog/)

[Last ned i App Store](https://apps.apple.com/app/id6777620163)

Oppdatert 2026-12-11
