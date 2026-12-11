[HTML](https://worthtrail.app/de/mcp/tools/)

# MCP-Werkzeugreferenz

Grundlage ist der Katalog `tools/list` aus WorthTrail 1.4.69. Wählen Sie ein Werkzeug und verwenden Sie für den Aufruf die IDs aus Ihrem eigenen Portfolio.

## Werkzeug nach Aufgabe auswählen

- [Portfolio, Wertentwicklung und Snapshots](https://worthtrail.app/de/mcp/tools/portfolio/) (19) [`create_snapshot`](https://worthtrail.app/de/mcp/tools/portfolio/#create_snapshot), [`delete_snapshots`](https://worthtrail.app/de/mcp/tools/portfolio/#delete_snapshots), [`get_allocation`](https://worthtrail.app/de/mcp/tools/portfolio/#get_allocation), [`get_asset_history`](https://worthtrail.app/de/mcp/tools/portfolio/#get_asset_history), [`get_cost_basis`](https://worthtrail.app/de/mcp/tools/portfolio/#get_cost_basis), [`get_daily_earnings`](https://worthtrail.app/de/mcp/tools/portfolio/#get_daily_earnings), [`get_data_status`](https://worthtrail.app/de/mcp/tools/portfolio/#get_data_status), [`get_drawdown`](https://worthtrail.app/de/mcp/tools/portfolio/#get_drawdown), [`get_exchange_rates`](https://worthtrail.app/de/mcp/tools/portfolio/#get_exchange_rates), [`get_fire`](https://worthtrail.app/de/mcp/tools/portfolio/#get_fire), [`get_net_worth`](https://worthtrail.app/de/mcp/tools/portfolio/#get_net_worth), [`get_performance`](https://worthtrail.app/de/mcp/tools/portfolio/#get_performance), [`get_snapshot_detail`](https://worthtrail.app/de/mcp/tools/portfolio/#get_snapshot_detail), [`get_snapshots`](https://worthtrail.app/de/mcp/tools/portfolio/#get_snapshots), [`list_liabilities`](https://worthtrail.app/de/mcp/tools/portfolio/#list_liabilities), [`list_positions`](https://worthtrail.app/de/mcp/tools/portfolio/#list_positions), [`list_snapshot_records`](https://worthtrail.app/de/mcp/tools/portfolio/#list_snapshot_records), [`set_base_currency`](https://worthtrail.app/de/mcp/tools/portfolio/#set_base_currency), [`update_fire_settings`](https://worthtrail.app/de/mcp/tools/portfolio/#update_fire_settings)
- [Wertpapiergeschäfte und Kontobuchungen](https://worthtrail.app/de/mcp/tools/transactions/) (15) [`correct_holding`](https://worthtrail.app/de/mcp/tools/transactions/#correct_holding), [`delete_transaction`](https://worthtrail.app/de/mcp/tools/transactions/#delete_transaction), [`list_history`](https://worthtrail.app/de/mcp/tools/transactions/#list_history), [`list_transactions`](https://worthtrail.app/de/mcp/tools/transactions/#list_transactions), [`record_batch_transactions`](https://worthtrail.app/de/mcp/tools/transactions/#record_batch_transactions), [`record_buy`](https://worthtrail.app/de/mcp/tools/transactions/#record_buy), [`record_cash_change`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_change), [`record_cash_fee`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_fee), [`record_cash_interest`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_interest), [`record_cash_transfer`](https://worthtrail.app/de/mcp/tools/transactions/#record_cash_transfer), [`record_corporate_action`](https://worthtrail.app/de/mcp/tools/transactions/#record_corporate_action), [`record_sell`](https://worthtrail.app/de/mcp/tools/transactions/#record_sell), [`record_unit_yield`](https://worthtrail.app/de/mcp/tools/transactions/#record_unit_yield), [`update_cash_transaction`](https://worthtrail.app/de/mcp/tools/transactions/#update_cash_transaction), [`update_transaction`](https://worthtrail.app/de/mcp/tools/transactions/#update_transaction)
- [Positionen, Konten und Tags](https://worthtrail.app/de/mcp/tools/assets/) (17) [`add_cash_account`](https://worthtrail.app/de/mcp/tools/assets/#add_cash_account), [`add_manual_asset`](https://worthtrail.app/de/mcp/tools/assets/#add_manual_asset), [`add_market_asset`](https://worthtrail.app/de/mcp/tools/assets/#add_market_asset), [`add_market_assets`](https://worthtrail.app/de/mcp/tools/assets/#add_market_assets), [`close_position`](https://worthtrail.app/de/mcp/tools/assets/#close_position), [`delete_asset`](https://worthtrail.app/de/mcp/tools/assets/#delete_asset), [`delete_asset_price`](https://worthtrail.app/de/mcp/tools/assets/#delete_asset_price), [`delete_tag_group`](https://worthtrail.app/de/mcp/tools/assets/#delete_tag_group), [`list_asset_prices`](https://worthtrail.app/de/mcp/tools/assets/#list_asset_prices), [`list_closed_positions`](https://worthtrail.app/de/mcp/tools/assets/#list_closed_positions), [`list_deleted_records`](https://worthtrail.app/de/mcp/tools/assets/#list_deleted_records), [`list_tags`](https://worthtrail.app/de/mcp/tools/assets/#list_tags), [`record_asset_price`](https://worthtrail.app/de/mcp/tools/assets/#record_asset_price), [`save_tag_group`](https://worthtrail.app/de/mcp/tools/assets/#save_tag_group), [`search_assets`](https://worthtrail.app/de/mcp/tools/assets/#search_assets), [`update_asset`](https://worthtrail.app/de/mcp/tools/assets/#update_asset), [`update_closing_record`](https://worthtrail.app/de/mcp/tools/assets/#update_closing_record)
- [Dividenden und Abgleich mit der Abrechnung](https://worthtrail.app/de/mcp/tools/income/) (12) [`get_dividend_forecast`](https://worthtrail.app/de/mcp/tools/income/#get_dividend_forecast), [`get_dividend_settings`](https://worthtrail.app/de/mcp/tools/income/#get_dividend_settings), [`get_reconciliation`](https://worthtrail.app/de/mcp/tools/income/#get_reconciliation), [`list_dividend_events`](https://worthtrail.app/de/mcp/tools/income/#list_dividend_events), [`list_dividends`](https://worthtrail.app/de/mcp/tools/income/#list_dividends), [`record_reconciliation`](https://worthtrail.app/de/mcp/tools/income/#record_reconciliation), [`record_statement_dividend`](https://worthtrail.app/de/mcp/tools/income/#record_statement_dividend), [`set_dividend_basis_tag_group`](https://worthtrail.app/de/mcp/tools/income/#set_dividend_basis_tag_group), [`set_dividend_ignored`](https://worthtrail.app/de/mcp/tools/income/#set_dividend_ignored), [`update_dividend_default`](https://worthtrail.app/de/mcp/tools/income/#update_dividend_default), [`update_dividend_record`](https://worthtrail.app/de/mcp/tools/income/#update_dividend_record), [`update_dividend_setting`](https://worthtrail.app/de/mcp/tools/income/#update_dividend_setting)
- [Verbindlichkeiten, Festgeld und Sparpläne](https://worthtrail.app/de/mcp/tools/plans/) (16) [`add_liability`](https://worthtrail.app/de/mcp/tools/plans/#add_liability), [`delete_liability`](https://worthtrail.app/de/mcp/tools/plans/#delete_liability), [`list_liability_transactions`](https://worthtrail.app/de/mcp/tools/plans/#list_liability_transactions), [`list_plan_occurrences`](https://worthtrail.app/de/mcp/tools/plans/#list_plan_occurrences), [`list_recurring_plans`](https://worthtrail.app/de/mcp/tools/plans/#list_recurring_plans), [`list_term_deposit_events`](https://worthtrail.app/de/mcp/tools/plans/#list_term_deposit_events), [`list_term_deposits`](https://worthtrail.app/de/mcp/tools/plans/#list_term_deposits), [`open_term_deposit`](https://worthtrail.app/de/mcp/tools/plans/#open_term_deposit), [`record_liability_increase`](https://worthtrail.app/de/mcp/tools/plans/#record_liability_increase), [`record_liability_repayment`](https://worthtrail.app/de/mcp/tools/plans/#record_liability_repayment), [`save_investment_plan`](https://worthtrail.app/de/mcp/tools/plans/#save_investment_plan), [`save_repayment_plan`](https://worthtrail.app/de/mcp/tools/plans/#save_repayment_plan), [`set_liability_balance`](https://worthtrail.app/de/mcp/tools/plans/#set_liability_balance), [`set_plan_state`](https://worthtrail.app/de/mcp/tools/plans/#set_plan_state), [`settle_term_deposit`](https://worthtrail.app/de/mcp/tools/plans/#settle_term_deposit), [`update_liability`](https://worthtrail.app/de/mcp/tools/plans/#update_liability)
- [Optionskontrakte und Abwicklung](https://worthtrail.app/de/mcp/tools/options/) (4) [`add_option_position`](https://worthtrail.app/de/mcp/tools/options/#add_option_position), [`record_option_assignment`](https://worthtrail.app/de/mcp/tools/options/#record_option_assignment), [`record_option_expiration`](https://worthtrail.app/de/mcp/tools/options/#record_option_expiration), [`search_option_chain`](https://worthtrail.app/de/mcp/tools/options/#search_option_chain)
- [Änderungsprotokoll und Backups](https://worthtrail.app/de/mcp/tools/access/) (4) [`get_backup_status`](https://worthtrail.app/de/mcp/tools/access/#get_backup_status), [`list_agent_changes`](https://worthtrail.app/de/mcp/tools/access/#list_agent_changes), [`undo_agent_change`](https://worthtrail.app/de/mcp/tools/access/#undo_agent_change), [`upload_backup`](https://worthtrail.app/de/mcp/tools/access/#upload_backup)

## Verbindung, Berechtigungen und Antworten

Schalten Sie Agent-Zugriff ein, entsperren Sie WorthTrail und warten Sie, bis das Hauptbuch geladen ist. Senden Sie authentifizierte Anfragen an den Mac-Loopback-Endpunkt oder den aktiven iPhone oder iPad LAN-Endpunkt. Jeder POST an `/mcp` erfordert den aktuellen Bearer-Token. Für Schreibvorgänge ist außerdem Agents Änderungen erfassen lassen erforderlich. Discovery listet alle Werkzeugdefinitionen auf, auch wenn die Aufzeichnung ausgeschaltet ist. Der Freibetrag umfasst zehn kombinierte Vermögenswerte, Geldkonten und Verbindlichkeiten. Transaktionen auf bestehende Positionen verbrauchen keinen Artikel.

Beispiele zeigen das `params` eines JSON-RPC `tools/call`. Ersetzen Sie beispielhafte UUIDs, Daten und Beträge durch nachgeschlagene IDs und tatsächliche Kontoauszugsdetails. Erfolgreiche Lesevorgänge geben JSON in `result.structuredContent` und eine Textwiedergabe in `content` zurück. Jeder Werkzeugeintrag beschreibt sein Ergebnis. Übergeben Sie für ausgelagerte Lesevorgänge `next_offset` als nächsten Offset bis null.

Eine Schreibvorschau gibt `status: needs_confirmation`, `preview`, `confirmation` und `expires_in_seconds` zurück. Die Client-Anwendung zeigt die Vorschau an, holt Ihre Genehmigung ein und sendet das gleiche Tool und die gleichen Argumente sowie den Einmalcode. Die Codes sind standardmäßig auf zehn Minuten eingestellt, wobei 2, 5, 10, 30 und 60 Minuten verfügbar sind. Der Server überprüft das Token, die Einstellungen, die Argumente und den Code. Die menschliche Genehmigung erfolgt in der Kundenanwendung. Eine erfolgreiche Änderung gibt normalerweise `status: recorded`, seine Vorschau, `change_id` und `can_undo` zurück. Durch das Rückgängigmachen selbst wird keine neue Änderungs-ID erstellt.

Ein ungültiges Token gibt HTTP 401 zurück. Ein abgelehnter Ursprung oder Host gibt 403 zurück. Tool-Argument- und Sperrfehler geben `result.isError` und eine Meldung zurück. Ein unbekannter Werkzeugname ist JSON-RPC −32602. Überprüfen Sie auch den strukturierten Status auf Batch-Validierungsfehler. Korrigieren Sie die Eingabe und zeigen Sie nach einem abgelaufenen oder verwendeten Code erneut eine Vorschau an.

Der HTTP-Anfragetext ist auf 1 MiB beschränkt. Größere Anfragen geben 413 zurück. Das Transaktionszeilenlimit wird separat geprüft.

## Datums-, Währungs- und Argumentkonventionen

Verwenden Sie JSON-Zahlen für Beträge, Preise, Mengen und Gebühren. Verwenden Sie unterstützte ISO-Währungscodes. Bei der Berichterstellung wird standardmäßig die Basiswährung verwendet. Für den Handel wird die Währung der Anlageposition verwendet und für die optionale Barabwicklung ist eine entsprechende Kontowährung erforderlich. Verwenden Sie ISO 8601 mit einem Offset für einen Handelszeitstempel. Ohne Offset gilt die lokale Gerätezeit. Eine bloße YYYY-MM-DD bei einem Trade bedeutet lokale Mittagszeit. Datumsbereichsfilter akzeptieren YYYY-MM-DD. Der Kontoauszugsabgleich akzeptiert auch eine Zeitzone von IANA. Prozentsätze sind Brüche, daher bedeutet 0.05 5%.

Tabellen umfassen erforderliche und optionale Felder, verschachtelte Typen und angekündigte Einschränkungen. Ausgelassene Werte folgen den angegebenen Standardwerten oder den bedingten Regeln des Handlers. Neue Pläne benötigen eine Häufigkeit, CUSTOM Bereiche benötigen zwei Termine und eine Einzahlung benötigt genau eine Laufzeit- oder Laufzeitangabe. Überprüfen Sie den Werkzeugzweck für die entsprechende Asset- oder Datensatzart. Auf Ihrem Gerät gibt `initialize` `serverInfo.version` zurück. [Laden Sie die Eingabeschemata und Anmerkungen herunter](https://worthtrail.app/mcp/tools/schema.json).

Zwei Handler spezialisieren die Beschreibung des gemeinsamen Währungsfelds im Rohschema. Bei search_assets werden Ergebnisse gefiltert, ohne Währungseinschränkung, wenn sie weggelassen wird. Bei einem Dividendenauszug wird standardmäßig die Währung der Anlageposition verwendet, auch innerhalb eines Abgleichsstapels. Die Tabellen dokumentieren diese Handlerregeln. Die herunterladbaren Schemata behalten die angekündigten Definitionen bei.

## Transaktionsstapel, Fehler und Wiederholungsversuche

`record_batch_transactions` akzeptiert 1–100 Objekte. Jedes hat ein `type` und die entsprechenden Einzeltool-Argumente. Unterstützte Typen sind `buy`, `sell`, `cash_change`, `cash_interest`, `cash_fee` und `cash_transfer`. Der Anrufer liefert die Bestellung. Jede ungültige Zeile gibt `validation_failed`, nullbasierte Zeilenindizes und Fehler ohne Code zurück. Durch die Bestätigung werden die Zeilen der Reihe nach festgeschrieben. Ein ausgelöster Commit-Fehler stellt den vorherigen Portfoliostatus wieder her. Eine erfolgreiche Charge wird protokolliert und kann als Einheit rückgängig gemacht werden. Chargenübergreifende Atomizität und Wiederherstellung nach Prozessbeendigung fallen nicht unter diese Garantie.

Gewöhnliche Trades und Transaktionsstapel haben keine allgemeine externe Trade-ID, keinen Duplikatfilter oder Idempotenzschlüssel. Der Bestätigungscode verhindert die Wiedergabe dieses Codes. Eine neue Vorschau kann dieselben Trades zweimal erfassen. Überprüfen Sie das Protokoll und das Hauptbuch nach einer verlorenen Antwort. Abrechnungsdividenden und -abgleich haben eine spezifische Wiederholungssemantik für `reference` und `batch_id`. Ein passender Wiederholungsversuch kann `already_recorded` mit `operation_id` zurückgeben. Widersprüchliche Argumente werden zurückgewiesen. Jedes Abgleichszeilen-Array akzeptiert höchstens 1,000 Einträge. `add_market_assets` öffnet sich für 50 börsennotierte Bestände mit eigenen Duplikat-Symbol-Prüfungen.

## Ein Kauf, von der Vorschau bis zur Bestätigung

Ersetzen Sie die Beispiel-UUID durch einen tatsächlichen Bestand, der vor dem Handelsdatum eröffnet wurde. Senden Sie zuerst die Vorschauanfrage.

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

Überprüfen Sie Einheiten, Preis, Gebühren, Zeit und die Änderung der Anlageposition in structuredContent.preview. Ersetzen Sie nach der Genehmigung CODE_FROM_PREVIEW durch die nicht abgelaufene Bestätigung aus dieser Antwort. Halten Sie die Anlagepositions-ID und alle Handelsargumente identisch.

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

Überprüfen Sie bei Erfolg den Status und change_id und rufen Sie dann list_transactions mit demselben asset_id auf. Für die Stapeleingabe gelten dieselben zwei Schritte für das gesamte Artikelarray, einschließlich seiner Bestellung.

## Unterstützte Währungscodes

AED · AFN · ALL · AMD · AOA · ARS · AUD · AZN · BAM · BBD · BDT · BHD · BMD · BND · BOB · BRL · BSD · BTN · BWP · BYN · BZD · CAD · CDF · CHF · CLP · CNY · COP · CRC · CVE · CZK · DKK · DOP · DZD · EGP · EUR · FJD · GBP · GEL · GHS · GMD · GTQ · GYD · HKD · HNL · HUF · IDR · ILS · INR · IQD · ISK · JMD · JOD · JPY · KES · KGS · KHR · KRW · KWD · KYD · KZT · LAK · LBP · LKR · LRD · LYD · MAD · MDL · MGA · MKD · MMK · MNT · MOP · MRU · MUR · MVR · MWK · MXN · MYR · MZN · NAD · NGN · NIO · NOK · NPR · NZD · OMR · PAB · PEN · PGK · PHP · PKR · PLN · PYG · QAR · RON · RSD · RUB · RWF · SAR · SBD · SCR · SEK · SGD · SLE · SRD · STN · SZL · THB · TJS · TMT · TND · TOP · TRY · TTD · TWD · TZS · UAH · UGX · USD · UYU · UZS · VES · VND · VUV · XAF · XCD · XOF · YER · ZAR · ZMW · ZWG

## Weiterführende Anleitungen

- [Bestände abfragen und Wertpapiergeschäfte erfassen](https://worthtrail.app/de/mcp/)
- [Historische Wertpapiergeschäfte aus einer Abrechnung gesammelt erfassen](https://worthtrail.app/de/guides/bulk-investment-transactions/)
- [Versionsverlauf für Portfolio und MCP](https://worthtrail.app/de/changelog/)

[Im App Store laden](https://apps.apple.com/app/id6777620163)

Aktualisiert am 2026-12-11
