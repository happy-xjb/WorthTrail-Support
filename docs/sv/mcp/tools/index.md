[HTML](https://worthtrail.app/sv/mcp/tools/)

# WorthTrail MCP-verktygsreferens

Den här referensen bygger på `tools/list`-katalogen i WorthTrail 1.4.69. Hitta ett verktyg utifrån uppgift och använd ID:n från din egen portfölj för att bygga anropet.

## Hitta ett verktyg efter uppgift

- [Portfölj, utveckling och snapshots](https://worthtrail.app/sv/mcp/tools/portfolio/) (19) [`create_snapshot`](https://worthtrail.app/sv/mcp/tools/portfolio/#create_snapshot), [`delete_snapshots`](https://worthtrail.app/sv/mcp/tools/portfolio/#delete_snapshots), [`get_allocation`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_allocation), [`get_asset_history`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_asset_history), [`get_cost_basis`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_cost_basis), [`get_daily_earnings`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_daily_earnings), [`get_data_status`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_data_status), [`get_drawdown`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_drawdown), [`get_exchange_rates`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_exchange_rates), [`get_fire`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_fire), [`get_net_worth`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_net_worth), [`get_performance`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_performance), [`get_snapshot_detail`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_snapshot_detail), [`get_snapshots`](https://worthtrail.app/sv/mcp/tools/portfolio/#get_snapshots), [`list_liabilities`](https://worthtrail.app/sv/mcp/tools/portfolio/#list_liabilities), [`list_positions`](https://worthtrail.app/sv/mcp/tools/portfolio/#list_positions), [`list_snapshot_records`](https://worthtrail.app/sv/mcp/tools/portfolio/#list_snapshot_records), [`set_base_currency`](https://worthtrail.app/sv/mcp/tools/portfolio/#set_base_currency), [`update_fire_settings`](https://worthtrail.app/sv/mcp/tools/portfolio/#update_fire_settings)
- [Investeringstransaktioner och likvidkonton](https://worthtrail.app/sv/mcp/tools/transactions/) (15) [`correct_holding`](https://worthtrail.app/sv/mcp/tools/transactions/#correct_holding), [`delete_transaction`](https://worthtrail.app/sv/mcp/tools/transactions/#delete_transaction), [`list_history`](https://worthtrail.app/sv/mcp/tools/transactions/#list_history), [`list_transactions`](https://worthtrail.app/sv/mcp/tools/transactions/#list_transactions), [`record_batch_transactions`](https://worthtrail.app/sv/mcp/tools/transactions/#record_batch_transactions), [`record_buy`](https://worthtrail.app/sv/mcp/tools/transactions/#record_buy), [`record_cash_change`](https://worthtrail.app/sv/mcp/tools/transactions/#record_cash_change), [`record_cash_fee`](https://worthtrail.app/sv/mcp/tools/transactions/#record_cash_fee), [`record_cash_interest`](https://worthtrail.app/sv/mcp/tools/transactions/#record_cash_interest), [`record_cash_transfer`](https://worthtrail.app/sv/mcp/tools/transactions/#record_cash_transfer), [`record_corporate_action`](https://worthtrail.app/sv/mcp/tools/transactions/#record_corporate_action), [`record_sell`](https://worthtrail.app/sv/mcp/tools/transactions/#record_sell), [`record_unit_yield`](https://worthtrail.app/sv/mcp/tools/transactions/#record_unit_yield), [`update_cash_transaction`](https://worthtrail.app/sv/mcp/tools/transactions/#update_cash_transaction), [`update_transaction`](https://worthtrail.app/sv/mcp/tools/transactions/#update_transaction)
- [Innehav, konton och taggar](https://worthtrail.app/sv/mcp/tools/assets/) (17) [`add_cash_account`](https://worthtrail.app/sv/mcp/tools/assets/#add_cash_account), [`add_manual_asset`](https://worthtrail.app/sv/mcp/tools/assets/#add_manual_asset), [`add_market_asset`](https://worthtrail.app/sv/mcp/tools/assets/#add_market_asset), [`add_market_assets`](https://worthtrail.app/sv/mcp/tools/assets/#add_market_assets), [`close_position`](https://worthtrail.app/sv/mcp/tools/assets/#close_position), [`delete_asset`](https://worthtrail.app/sv/mcp/tools/assets/#delete_asset), [`delete_asset_price`](https://worthtrail.app/sv/mcp/tools/assets/#delete_asset_price), [`delete_tag_group`](https://worthtrail.app/sv/mcp/tools/assets/#delete_tag_group), [`list_asset_prices`](https://worthtrail.app/sv/mcp/tools/assets/#list_asset_prices), [`list_closed_positions`](https://worthtrail.app/sv/mcp/tools/assets/#list_closed_positions), [`list_deleted_records`](https://worthtrail.app/sv/mcp/tools/assets/#list_deleted_records), [`list_tags`](https://worthtrail.app/sv/mcp/tools/assets/#list_tags), [`record_asset_price`](https://worthtrail.app/sv/mcp/tools/assets/#record_asset_price), [`save_tag_group`](https://worthtrail.app/sv/mcp/tools/assets/#save_tag_group), [`search_assets`](https://worthtrail.app/sv/mcp/tools/assets/#search_assets), [`update_asset`](https://worthtrail.app/sv/mcp/tools/assets/#update_asset), [`update_closing_record`](https://worthtrail.app/sv/mcp/tools/assets/#update_closing_record)
- [Utdelningar och utdragsavstämning](https://worthtrail.app/sv/mcp/tools/income/) (12) [`get_dividend_forecast`](https://worthtrail.app/sv/mcp/tools/income/#get_dividend_forecast), [`get_dividend_settings`](https://worthtrail.app/sv/mcp/tools/income/#get_dividend_settings), [`get_reconciliation`](https://worthtrail.app/sv/mcp/tools/income/#get_reconciliation), [`list_dividend_events`](https://worthtrail.app/sv/mcp/tools/income/#list_dividend_events), [`list_dividends`](https://worthtrail.app/sv/mcp/tools/income/#list_dividends), [`record_reconciliation`](https://worthtrail.app/sv/mcp/tools/income/#record_reconciliation), [`record_statement_dividend`](https://worthtrail.app/sv/mcp/tools/income/#record_statement_dividend), [`set_dividend_basis_tag_group`](https://worthtrail.app/sv/mcp/tools/income/#set_dividend_basis_tag_group), [`set_dividend_ignored`](https://worthtrail.app/sv/mcp/tools/income/#set_dividend_ignored), [`update_dividend_default`](https://worthtrail.app/sv/mcp/tools/income/#update_dividend_default), [`update_dividend_record`](https://worthtrail.app/sv/mcp/tools/income/#update_dividend_record), [`update_dividend_setting`](https://worthtrail.app/sv/mcp/tools/income/#update_dividend_setting)
- [Skulder, fasträntekonton och regelbundna planer](https://worthtrail.app/sv/mcp/tools/plans/) (16) [`add_liability`](https://worthtrail.app/sv/mcp/tools/plans/#add_liability), [`delete_liability`](https://worthtrail.app/sv/mcp/tools/plans/#delete_liability), [`list_liability_transactions`](https://worthtrail.app/sv/mcp/tools/plans/#list_liability_transactions), [`list_plan_occurrences`](https://worthtrail.app/sv/mcp/tools/plans/#list_plan_occurrences), [`list_recurring_plans`](https://worthtrail.app/sv/mcp/tools/plans/#list_recurring_plans), [`list_term_deposit_events`](https://worthtrail.app/sv/mcp/tools/plans/#list_term_deposit_events), [`list_term_deposits`](https://worthtrail.app/sv/mcp/tools/plans/#list_term_deposits), [`open_term_deposit`](https://worthtrail.app/sv/mcp/tools/plans/#open_term_deposit), [`record_liability_increase`](https://worthtrail.app/sv/mcp/tools/plans/#record_liability_increase), [`record_liability_repayment`](https://worthtrail.app/sv/mcp/tools/plans/#record_liability_repayment), [`save_investment_plan`](https://worthtrail.app/sv/mcp/tools/plans/#save_investment_plan), [`save_repayment_plan`](https://worthtrail.app/sv/mcp/tools/plans/#save_repayment_plan), [`set_liability_balance`](https://worthtrail.app/sv/mcp/tools/plans/#set_liability_balance), [`set_plan_state`](https://worthtrail.app/sv/mcp/tools/plans/#set_plan_state), [`settle_term_deposit`](https://worthtrail.app/sv/mcp/tools/plans/#settle_term_deposit), [`update_liability`](https://worthtrail.app/sv/mcp/tools/plans/#update_liability)
- [Optionskontrakt och avveckling](https://worthtrail.app/sv/mcp/tools/options/) (4) [`add_option_position`](https://worthtrail.app/sv/mcp/tools/options/#add_option_position), [`record_option_assignment`](https://worthtrail.app/sv/mcp/tools/options/#record_option_assignment), [`record_option_expiration`](https://worthtrail.app/sv/mcp/tools/options/#record_option_expiration), [`search_option_chain`](https://worthtrail.app/sv/mcp/tools/options/#search_option_chain)
- [Agentändringar och säkerhetskopior](https://worthtrail.app/sv/mcp/tools/access/) (4) [`get_backup_status`](https://worthtrail.app/sv/mcp/tools/access/#get_backup_status), [`list_agent_changes`](https://worthtrail.app/sv/mcp/tools/access/#list_agent_changes), [`undo_agent_change`](https://worthtrail.app/sv/mcp/tools/access/#undo_agent_change), [`upload_backup`](https://worthtrail.app/sv/mcp/tools/access/#upload_backup)

## Anslutning, behörigheter och svar

Slå på Agentåtkomst, lås upp WorthTrail och vänta tills journalen har laddats. Skicka autentiserade förfrågningar till Macens loopback-slutpunkt eller den aktiva LAN-slutpunkten på iPhone eller iPad. Varje POST till `/mcp` kräver aktuellt Bearer-token. Skrivanrop kräver dessutom ”Tillåt agenter att registrera ändringar”. Discovery listar alla verktygsdefinitioner även när skrivning är avstängd. Den kostnadsfria gränsen omfattar tio sammanlagda tillgångar, likvidkonton och skulder; transaktioner på befintliga innehav förbrukar inget utrymme.

Exemplen visar `params` för ett JSON-RPC-anrop till `tools/call`. Byt ut exempel-UUID:er, datum och belopp mot uppslagna ID:n och verkliga utdragsuppgifter. Lyckade läsanrop returnerar JSON i `result.structuredContent` och en textversion i `content`. Varje verktygspost beskriver sitt resultat. Vid sidindelade läsningar skickar du `next_offset` som nästa förskjutning tills värdet är null.

En skrivförhandsgranskning returnerar `status: needs_confirmation`, `preview`, `confirmation` och `expires_in_seconds`. Klienten visar förhandsgranskningen, inhämtar ditt godkännande och skickar samma verktyg och parametrar igen med engångskoden. Koder gäller som standard i tio minuter (2, 5, 10, 30 eller 60 minuter kan väljas). Servern kontrollerar token, inställningar, parametrar och kod; mänskligt godkännande sker i klienten. En lyckad ändring returnerar normalt `status: recorded`, förhandsgranskningen, `change_id` och `can_undo`. Ångra skapar inget nytt ändrings-ID.

Ett ogiltigt token ger HTTP 401; en avvisad origin eller värd ger HTTP 403. Parameter- och låsfel returnerar `result.isError` med ett felmeddelande. Ett okänt verktygsnamn ger JSON-RPC −32602. Kontrollera även den strukturerade statusen vid batchvalideringsfel. Rätta indata och begär en ny förhandsgranskning efter en utgången eller använd kod.

HTTP-förfrågans innehåll är begränsat till 1 MiB; större förfrågningar får HTTP 413. Gränsen för antal transaktionsrader kontrolleras separat.

## Konventioner för datum, valuta och parametrar

Använd JSON-tal för belopp, kurser, antal och avgifter samt stödda ISO-valutakoder. Rapporter använder basvalutan som standard. Affärer använder innehavets valuta och valfri likvidavräkning kräver ett likvidkonto i samma valuta. Använd ISO 8601 med tidszonsförskjutning för affärstidpunkter; utan förskjutning gäller enhetens lokala tid. Ett rent YYYY-MM-DD vid en affär betyder kl. 12:00 lokal tid. Datumintervallfilter godtar YYYY-MM-DD och utdragsavstämning godtar även en IANA-tidszon. Procentsatser anges som decimaltal, så 0,05 betyder 5 %.

Tabellerna visar obligatoriska och valfria fält, nästlade typer och dokumenterade begränsningar. Utelämnade värden följer angivna standarder eller villkorliga regler: nya planer kräver frekvens, CUSTOM-intervall kräver två datum och ett fasträntekonto kräver exakt en löptids- eller förfalloangivelse. Kontrollera verktygets syfte för aktuell tillgångs- eller posttyp. På enheten returnerar `initialize` versionen i `serverInfo.version`. [Ladda ned indatascheman och annoteringar](https://worthtrail.app/mcp/tools/schema.json).

Två hanterare preciserar den gemensamma beskrivningen av valutafältet i råschemat: på search_assets filtrerar det resultaten (ingen valutabegränsning om det utelämnas). En utdragsutdelning använder som standard innehavets valuta, även i en avstämningsbatch. Tabellerna dokumenterar dessa regler medan de nedladdningsbara schemana behåller de annonserade definitionerna.

## Transaktionsbatchar, fel och omförsök

`record_batch_transactions` tar emot 1–100 objekt, vart och ett med en `type` och motsvarande parametrar från enkelverktyget. Stödda typer är `buy`, `sell`, `cash_change`, `cash_interest`, `cash_fee` och `cash_transfer`. Anroparen styr ordningen. Varje ogiltig rad returnerar `validation_failed`, nollbaserade radindex och fel utan kod. Bekräftelse bokför raderna i ordning; ett fel vid lagring återställer portföljens tidigare tillstånd. En lyckad batch loggas och kan ångras samlat. Atomicitet mellan separata batchar och återhämtning efter processavbrott ingår inte i garantin.

Vanliga affärer och transaktionsbatchar saknar generellt externt affärs-ID, dubblettfilter och idempotensnyckel. Bekräftelsekoden hindrar återuppspelning av just den koden, men en ny förhandsgranskning kan registrera samma affärer två gånger. Kontrollera logg och journal efter ett förlorat svar. Utdragsutdelningar och avstämning har däremot särskild omförsökssemantik via `reference` och `batch_id`: ett matchande omförsök kan returnera `already_recorded` med `operation_id`, medan motstridiga parametrar avvisas. Varje radarray vid avstämning godtar högst 1 000 poster. `add_market_assets` öppnar upp till 50 börsnoterade innehav med egen dubblettkontroll på symboler.

## Ett köp, från förhandsgranskning till bekräftelse

Ersätt exempel-UUID:n med ett verkligt innehav öppnat före affärsdatumet och skicka förhandsgranskningsanropet först.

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

Kontrollera antal, kurs, avgifter, tidpunkt och innehavsförändring i structuredContent.preview. Efter godkännande ersätter du CODE_FROM_PREVIEW med den giltiga bekräftelsekoden från svaret, medan innehavs-ID och alla affärsparametrar förblir oförändrade.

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

Vid lyckat anrop kontrollerar du status och change_id och anropar sedan list_transactions med samma asset_id. Vid batchinmatning gäller samma två steg för hela items-arrayen, inklusive ordningen.

## Valutakoder som stöds

AED · AFN · ALL · AMD · AOA · ARS · AUD · AZN · BAM · BBD · BDT · BHD · BMD · BND · BOB · BRL · BSD · BTN · BWP · BYN · BZD · CAD · CDF · CHF · CLP · CNY · COP · CRC · CVE · CZK · DKK · DOP · DZD · EGP · EUR · FJD · GBP · GEL · GHS · GMD · GTQ · GYD · HKD · HNL · HUF · IDR · ILS · INR · IQD · ISK · JMD · JOD · JPY · KES · KGS · KHR · KRW · KWD · KYD · KZT · LAK · LBP · LKR · LRD · LYD · MAD · MDL · MGA · MKD · MMK · MNT · MOP · MRU · MUR · MVR · MWK · MXN · MYR · MZN · NAD · NGN · NIO · NOK · NPR · NZD · OMR · PAB · PEN · PGK · PHP · PKR · PLN · PYG · QAR · RON · RSD · RUB · RWF · SAR · SBD · SCR · SEK · SGD · SLE · SRD · STN · SZL · THB · TJS · TMT · TND · TOP · TRY · TTD · TWD · TZS · UAH · UGX · USD · UYU · UZS · VES · VND · VUV · XAF · XCD · XOF · YER · ZAR · ZMW · ZWG

## Relaterade guider

- [Se ditt innehav och registrera affärer](https://worthtrail.app/sv/mcp/)
- [Registrera ett kontoutdrag med historiska affärer i en granskad batch](https://worthtrail.app/sv/guides/bulk-investment-transactions/)
- [Versionshistorik](https://worthtrail.app/sv/changelog/)

[Ladda ner på App Store](https://apps.apple.com/app/id6777620163)

Uppdaterad 2026-12-11
