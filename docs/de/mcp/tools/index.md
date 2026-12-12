[HTML](https://worthtrail.app/de/mcp/tools/)

# WorthTrail MCP-Tool-Referenz

Diese Referenz basiert auf dem `tools/list`-Katalog von WorthTrail 1.4.69. Wählen Sie ein Tool nach Aufgabe und nutzen Sie die IDs aus Ihrem eigenen Portfolio für den Aufruf.

## Tool nach Aufgabe auswählen

- [Portfolio, Wertentwicklung und Snapshots](https://worthtrail.app/de/mcp/tools/portfolio/) (19) [`create_snapshot`](https://worthtrail.app/de/mcp/tools/portfolio/#create_snapshot), [`delete_snapshots`](https://worthtrail.app/de/mcp/tools/portfolio/#delete_snapshots), [`get_allocation`](https://worthtrail.app/de/mcp/tools/portfolio/#get_allocation), [`get_asset_history`](https://worthtrail.app/de/mcp/tools/portfolio/#get_asset_history), [`get_cost_basis`](https://worthtrail.app/de/mcp/tools/portfolio/#get_cost_basis), [`get_daily_earnings`](https://worthtrail.app/de/mcp/tools/portfolio/#get_daily_earnings), [`get_data_status`](https://worthtrail.app/de/mcp/tools/portfolio/#get_data_status), [`get_drawdown`](https://worthtrail.app/de/mcp/tools/portfolio/#get_drawdown), [`get_exchange_rates`](https://worthtrail.app/de/mcp/tools/portfolio/#get_exchange_rates), [`get_fire`](https://worthtrail.app/de/mcp/tools/portfolio/#get_fire), [`get_net_worth`](https://worthtrail.app/de/mcp/tools/portfolio/#get_net_worth), [`get_performance`](https://worthtrail.app/de/mcp/tools/portfolio/#get_performance), [`get_snapshot_detail`](https://worthtrail.app/de/mcp/tools/portfolio/#get_snapshot_detail), [`get_snapshots`](https://worthtrail.app/de/mcp/tools/portfolio/#get_snapshots), [`list_liabilities`](https://worthtrail.app/de/mcp/tools/portfolio/#list_liabilities), [`list_positions`](https://worthtrail.app/de/mcp/tools/portfolio/#list_positions), [`list_snapshot_records`](https://worthtrail.app/de/mcp/tools/portfolio/#list_snapshot_records), [`set_base_currency`](https://worthtrail.app/de/mcp/tools/portfolio/#set_base_currency), [`update_fire_settings`](https://worthtrail.app/de/mcp/tools/portfolio/#update_fire_settings)
- [Wertpapiergeschäfte und Verrechnungskonten](https://worthtrail.app/de/mcp/tools/transactions/) (15) [`correct_holding`](https://worthtrail.app/de/mcp/tools/transactions/#correct_holding), [`delete_transaction`](https://worthtrail.app/de/mcp/tools/transactions/#delete_transaction), [`list_history`](https://worthtrail.app/de/mcp/tools/transactions/#list_history), [`list_transactions`](https://worthtrail.app/de/mcp/tools/transactions/#list_transactions), [`record_batch_transactions`](https://worthtrail.app/de/mcp/tools/transactions/#record_batch_transactions), [`record_buy`](https://worthtrail.app/de/mcp/tools/transactions/#record_buy), [`record_cash_change`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_change), [`record_cash_fee`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_fee), [`record_cash_interest`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_interest), [`record_cash_transfer`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_transfer), [`record_corporate_action`](https://worthtrail.app/de/mcp/tools/transactions/#record_corporate_action), [`record_sell`](https://worthtrail.app/de/mcp/tools/transactions/#record_sell), [`record_unit_yield`](https://worthtrail.app/de/mcp/tools/transactions/#record_unit_yield), [`update_cash_transaction`](https://worthtrail.app/de/mcp/tools/transactions/#update_cash_transaction), [`update_transaction`](https://worthtrail.app/de/mcp/tools/transactions/#update_transaction)
- [Positionen, Konten und Tags](https://worthtrail.app/de/mcp/tools/assets/) (17) [`add_cash_account`](https://worthtrail.app/de/mcp/tools/assets/#add_cash_account), [`add_manual_asset`](https://worthtrail.app/de/mcp/tools/assets/#add_manual_asset), [`add_market_asset`](https://worthtrail.app/de/mcp/tools/assets/#add_market_asset), [`add_market_assets`](https://worthtrail.app/de/mcp/tools/assets/#add_market_assets), [`close_position`](https://worthtrail.app/de/mcp/tools/assets/#close_position), [`delete_asset`](https://worthtrail.app/de/mcp/tools/assets/#delete_asset), [`delete_asset_price`](https://worthtrail.app/de/mcp/tools/assets/#delete_asset_price), [`delete_tag_group`](https://worthtrail.app/de/mcp/tools/assets/#delete_tag_group), [`list_asset_prices`](https://worthtrail.app/de/mcp/tools/assets/#list_asset_prices), [`list_closed_positions`](https://worthtrail.app/de/mcp/tools/assets/#list_closed_positions), [`list_deleted_records`](https://worthtrail.app/de/mcp/tools/assets/#list_deleted_records), [`list_tags`](https://worthtrail.app/de/mcp/tools/assets/#list_tags), [`record_asset_price`](https://worthtrail.app/de/mcp/tools/assets/#record_asset_price), [`save_tag_group`](https://worthtrail.app/de/mcp/tools/assets/#save_tag_group), [`search_assets`](https://worthtrail.app/de/mcp/tools/assets/#search_assets), [`update_asset`](https://worthtrail.app/de/mcp/tools/assets/#update_asset), [`update_closing_record`](https://worthtrail.app/de/mcp/tools/assets/#update_closing_record)
- [Dividenden und Abrechnungsabgleich](https://worthtrail.app/de/mcp/tools/income/) (12) [`get_dividend_forecast`](https://worthtrail.app/de/mcp/tools/income/#get_dividend_forecast), [`get_dividend_settings`](https://worthtrail.app/de/mcp/tools/income/#get_dividend_settings), [`get_reconciliation`](https://worthtrail.app/de/mcp/tools/income/#get_reconciliation), [`list_dividend_events`](https://worthtrail.app/de/mcp/tools/income/#list_dividend_events), [`list_dividends`](https://worthtrail.app/de/mcp/tools/income/#list_dividends), [`record_reconciliation`](https://worthtrail.app/de/mcp/tools/income/#record_reconciliation), [`record_statement_dividend`](https://worthtrail.app/de/mcp/tools/income/#record_statement_dividend), [`set_dividend_basis_tag_group`](https://worthtrail.app/de/mcp/tools/income/#set_dividend_basis_tag_group), [`set_dividend_ignored`](https://worthtrail.app/de/mcp/tools/income/#set_dividend_ignored), [`update_dividend_default`](https://worthtrail.app/de/mcp/tools/income/#update_dividend_default), [`update_dividend_record`](https://worthtrail.app/de/mcp/tools/income/#update_dividend_record), [`update_dividend_setting`](https://worthtrail.app/de/mcp/tools/income/#update_dividend_setting)
- [Verbindlichkeiten, Festgeld und Sparpläne](https://worthtrail.app/de/mcp/tools/plans/) (16) [`add_liability`](https://worthtrail.app/de/mcp/tools/plans/#add_liability), [`delete_liability`](https://worthtrail.app/de/mcp/tools/plans/#delete_liability), [`list_liability_transactions`](https://worthtrail.app/de/mcp/tools/plans/#list_liability_transactions), [`list_plan_occurrences`](https://worthtrail.app/de/mcp/tools/plans/#list_plan_occurrences), [`list_recurring_plans`](https://worthtrail.app/de/mcp/tools/plans/#list_recurring_plans), [`list_term_deposit_events`](https://worthtrail.app/de/mcp/tools/plans/#list_term_deposit_events), [`list_term_deposits`](https://worthtrail.app/de/mcp/tools/plans/#list_term_deposits), [`open_term_deposit`](https://worthtrail.app/de/mcp/tools/plans/#open_term_deposit), [`record_liability_increase`](https://worthtrail.app/de/mcp/tools/plans/#record_liability_increase), [`record_liability_repayment`](https://worthtrail.app/de/mcp/tools/plans/#record_liability_repayment), [`save_investment_plan`](https://worthtrail.app/de/mcp/tools/plans/#save_investment_plan), [`save_repayment_plan`](https://worthtrail.app/de/mcp/tools/plans/#save_repayment_plan), [`set_liability_balance`](https://worthtrail.app/de/mcp/tools/plans/#set_liability_balance), [`set_plan_state`](https://worthtrail.app/de/mcp/tools/plans/#set_plan_state), [`settle_term_deposit`](https://worthtrail.app/de/mcp/tools/plans/#settle_term_deposit), [`update_liability`](https://worthtrail.app/de/mcp/tools/plans/#update_liability)
- [Optionskontrakte und Abwicklung](https://worthtrail.app/de/mcp/tools/options/) (4) [`add_option_position`](https://worthtrail.app/de/mcp/tools/options/#add_option_position), [`record_option_assignment`](https://worthtrail.app/de/mcp/tools/options/#record_option_assignment), [`record_option_expiration`](https://worthtrail.app/de/mcp/tools/options/#record_option_expiration), [`search_option_chain`](https://worthtrail.app/de/mcp/tools/options/#search_option_chain)
- [Änderungsprotokoll und Backups](https://worthtrail.app/de/mcp/tools/access/) (4) [`get_backup_status`](https://worthtrail.app/de/mcp/tools/access/#get_backup_status), [`list_agent_changes`](https://worthtrail.app/de/mcp/tools/access/#list_agent_changes), [`undo_agent_change`](https://worthtrail.app/de/mcp/tools/access/#undo_agent_change), [`upload_backup`](https://worthtrail.app/de/mcp/tools/access/#upload_backup)

## Verbindung, Berechtigungen und Antworten

Aktivieren Sie den Agent-Zugriff, entsperren Sie WorthTrail und warten Sie, bis das Journal vollständig geladen ist. Senden Sie authentifizierte Anfragen an den Mac-Loopback-Endpunkt oder den aktiven LAN-Endpunkt von iPhone oder iPad. Jedes POST an `/mcp` erfordert das aktuelle Bearer-Token. Schreibvorgänge setzen zusätzlich „Änderungen durch Agenten zulassen“ voraus. Die Tool-Erkennung listet alle Definitionen auch bei deaktivierter Schreibfreigabe auf. Die kostenlose Nutzung umfasst bis zu zehn kombinierte Vermögenswerte, Verrechnungskonten und Verbindlichkeiten; Transaktionen auf bestehenden Positionen zählen nicht als zusätzlicher Eintrag.

Die Beispiele zeigen das `params`-Objekt eines JSON-RPC-Aufrufs von `tools/call`. Ersetzen Sie Beispiel-UUIDs, Daten und Beträge durch abgefragte IDs und reale Abrechnungsdaten. Erfolgreiche Leseaufrufe liefern JSON in `result.structuredContent` sowie eine Textdarstellung in `content`. Jeder Tool-Eintrag beschreibt seine Rückgabefelder. Bei paginierten Abfragen übergeben Sie `next_offset` als nächsten Offset, bis der Wert null ist.

Eine Schreibvorschau liefert `status: needs_confirmation`, `preview`, `confirmation` und `expires_in_seconds`. Der Client zeigt die Vorschau an, holt Ihre Freigabe ein und sendet dasselbe Tool mit unveränderten Parametern plus Einmalcode erneut. Codes sind standardmäßig zehn Minuten gültig (wählbar: 2, 5, 10, 30 oder 60 Minuten). Der Server prüft Token, Einstellungen, Parameter und Code; die menschliche Freigabe erfolgt im Client. Eine erfolgreiche Änderung liefert in der Regel `status: recorded`, die Vorschau, `change_id` und `can_undo`. Ein Rückgängigmachen erzeugt keine neue Änderungs-ID.

Ein ungültiges Token liefert HTTP 401, eine abgelehnte Herkunft oder ein abgelehnter Host HTTP 403. Fehlerhafte Parameter oder Sperrkonflikte liefern `result.isError` samt Fehlermeldung. Ein unbekannter Tool-Name entspricht JSON-RPC −32602. Prüfen Sie bei Batch-Validierungsfehlern zusätzlich den strukturierten Status. Nach einem abgelaufenen oder bereits verwendeten Code korrigieren Sie die Eingabe und fordern eine neue Vorschau an.

Der HTTP-Anfragetext ist auf 1 MiB begrenzt; größere Anfragen werden mit HTTP 413 abgelehnt. Das Zeilenlimit für Transaktionen wird gesondert geprüft.

## Konventionen für Datum, Währung und Parameter

Verwenden Sie JSON-Zahlen für Beträge, Kurse, Stückzahlen und Gebühren sowie unterstützte ISO-Währungscodes. Berichte nutzen standardmäßig die Basiswährung. Wertpapiergeschäfte laufen in der Positionswährung; eine optionale Kontoverrechnung erfordert ein Konto in derselben Währung. Nutzen Sie ISO 8601 mit Zeitzonenversatz für Zeitstempel; ohne Versatz gilt die lokale Gerätezeit. Ein reines YYYY-MM-DD bei einer Transaktion entspricht 12:00 Uhr Ortszeit. Datumsfilter akzeptieren YYYY-MM-DD, der Abrechnungsabgleich zusätzlich eine IANA-Zeitzone. Prozentangaben werden als Dezimalbrüche übergeben, 0,05 entspricht also 5 %.

Die Tabellen dokumentieren Pflicht- und Wahlfelder, verschachtelte Typen sowie Vorgaben. Weggelassene Werte folgen den genannten Standardwerten oder bedingten Handler-Regeln: Neue Sparpläne benötigen eine Häufigkeit, CUSTOM-Zeiträume zwei Daten und ein Festgeld genau eine Laufzeit- oder Fälligkeitsangabe. Prüfen Sie den Tool-Zweck für die jeweilige Anlage- oder Buchungsart. Auf Ihrem Gerät liefert `initialize` die Version in `serverInfo.version`. [Eingabeschemas und Annotationen herunterladen](https://worthtrail.app/mcp/tools/schema.json).

Zwei Handler konkretisieren die allgemeine Beschreibung des Währungsfelds im Rohschema: Bei search_assets filtert es die Suchergebnisse (ohne Angabe erfolgt keine Währungseinschränkung). Eine Abrechnungsdividende verwendet standardmäßig die Positionswährung – auch innerhalb eines Abgleich-Batches. Die Tabellen dokumentieren diese Handler-Regeln; die herunterladbaren Schemas behalten die veröffentlichten Basisdefinitionen bei.

## Transaktions-Batches, Fehler und Wiederholungen

`record_batch_transactions` akzeptiert 1 bis 100 Objekte, jeweils mit einem `type` und den zugehörigen Parametern des Einzeltools. Unterstützt werden `buy`, `sell`, `cash_change`, `cash_interest`, `cash_fee` und `cash_transfer`. Die Reihenfolge bestimmt der Aufrufer. Jede ungültige Zeile liefert `validation_failed`, nullbasierte Zeilenindizes und Fehlermeldungen ohne Bestätigungscode. Bei Bestätigung werden die Zeilen der Reihe nach gebucht; ein Fehler beim Speichern stellt den vorherigen Portfoliozustand wieder her. Ein erfolgreicher Stapel wird protokolliert und lässt sich geschlossen rückgängig machen. Stapelübergreifende Atomizität und Wiederherstellung nach einem Prozessabbruch sind nicht garantiert.

Reguläre Transaktionen und Transaktions-Batches besitzen keine allgemeine externe Transaktions-ID, keinen Dublettenfilter und keinen Idempotenzschlüssel. Der Bestätigungscode verhindert lediglich die Wiederholung genau dieses Codes; eine neue Vorschau kann dieselben Transaktionen doppelt buchen. Prüfen Sie nach einer verlorenen Antwort stets Protokoll und Journal. Abrechnungsdividenden und der Abrechnungsabgleich bieten hingegen gezielte Wiederholungssemantik über `reference` und `batch_id`: Ein passender erneuter Versuch kann `already_recorded` mit `operation_id` zurückgeben, widersprüchliche Parameter werden abgelehnt. Jedes Zeilen-Array beim Abgleich fasst höchstens 1.000 Einträge. `add_market_assets` legt bis zu 50 börsengehandelte Positionen mit eigener Symbol-Dublettenprüfung an.

## Ein Kauf von der Vorschau bis zur Bestätigung

Ersetzen Sie die Beispiel-UUID durch eine echte Position, die vor dem Handelsdatum eröffnet wurde, und senden Sie zuerst die Vorschauanfrage.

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

Prüfen Sie Stückzahl, Kurs, Gebühren, Zeitpunkt und Bestandsänderung in structuredContent.preview. Ersetzen Sie nach Ihrer Freigabe CODE_FROM_PREVIEW durch den noch gültigen Bestätigungscode aus dieser Antwort und behalten Sie Positions-ID sowie sämtliche Handelsparameter unverändert bei.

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

Prüfen Sie bei Erfolg status und change_id und rufen Sie anschließend list_transactions mit derselben asset_id auf. Bei der Sammelerfassung gelten dieselben beiden Schritte für das gesamte items-Array einschließlich seiner Reihenfolge.

## Unterstützte Währungscodes

AED · AFN · ALL · AMD · AOA · ARS · AUD · AZN · BAM · BBD · BDT · BHD · BMD · BND · BOB · BRL · BSD · BTN · BWP · BYN · BZD · CAD · CDF · CHF · CLP · CNY · COP · CRC · CVE · CZK · DKK · DOP · DZD · EGP · EUR · FJD · GBP · GEL · GHS · GMD · GTQ · GYD · HKD · HNL · HUF · IDR · ILS · INR · IQD · ISK · JMD · JOD · JPY · KES · KGS · KHR · KRW · KWD · KYD · KZT · LAK · LBP · LKR · LRD · LYD · MAD · MDL · MGA · MKD · MMK · MNT · MOP · MRU · MUR · MVR · MWK · MXN · MYR · MZN · NAD · NGN · NIO · NOK · NPR · NZD · OMR · PAB · PEN · PGK · PHP · PKR · PLN · PYG · QAR · RON · RSD · RUB · RWF · SAR · SBD · SCR · SEK · SGD · SLE · SRD · STN · SZL · THB · TJS · TMT · TND · TOP · TRY · TTD · TWD · TZS · UAH · UGX · USD · UYU · UZS · VES · VND · VUV · XAF · XCD · XOF · YER · ZAR · ZMW · ZWG

## Weiterführende Anleitungen

- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Historische Abrechnungen in einem geprüften Stapel erfassen](https://worthtrail.app/de/guides/bulk-investment-transactions/)
- [Versionsverlauf](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
