[HTML](https://worthtrail.app/fr/mcp/tools/)

# Référence des outils MCP

Ce guide reprend le catalogue `tools/list` de WorthTrail 1.4.69. Choisissez un outil selon la tâche, puis utilisez les identifiants de votre portefeuille pour préparer l’appel.

## Choisir un outil par tâche

- [Portefeuille, performances et instantanés](https://worthtrail.app/fr/mcp/tools/portfolio/) (19) [`create_snapshot`](https://worthtrail.app/fr/mcp/tools/portfolio/#create_snapshot), [`delete_snapshots`](https://worthtrail.app/fr/mcp/tools/portfolio/#delete_snapshots), [`get_allocation`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_allocation), [`get_asset_history`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_asset_history), [`get_cost_basis`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_cost_basis), [`get_daily_earnings`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_daily_earnings), [`get_data_status`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_data_status), [`get_drawdown`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_drawdown), [`get_exchange_rates`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_exchange_rates), [`get_fire`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_fire), [`get_net_worth`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_net_worth), [`get_performance`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_performance), [`get_snapshot_detail`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_snapshot_detail), [`get_snapshots`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_snapshots), [`list_liabilities`](https://worthtrail.app/fr/mcp/tools/portfolio/#list_liabilities), [`list_positions`](https://worthtrail.app/fr/mcp/tools/portfolio/#list_positions), [`list_snapshot_records`](https://worthtrail.app/fr/mcp/tools/portfolio/#list_snapshot_records), [`set_base_currency`](https://worthtrail.app/fr/mcp/tools/portfolio/#set_base_currency), [`update_fire_settings`](https://worthtrail.app/fr/mcp/tools/portfolio/#update_fire_settings)
- [Opérations sur titres et mouvements d’espèces](https://worthtrail.app/fr/mcp/tools/transactions/) (15) [`correct_holding`](https://worthtrail.app/fr/mcp/tools/transactions/#correct_holding), [`delete_transaction`](https://worthtrail.app/fr/mcp/tools/transactions/#delete_transaction), [`list_history`](https://worthtrail.app/fr/mcp/tools/transactions/#list_history), [`list_transactions`](https://worthtrail.app/fr/mcp/tools/transactions/#list_transactions), [`record_batch_transactions`](https://worthtrail.app/fr/mcp/tools/transactions/#record_batch_transactions), [`record_buy`](https://worthtrail.app/fr/mcp/tools/transactions/#record_buy), [`record_cash_change`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_change), [`record_cash_fee`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_fee), [`record_cash_interest`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_interest), [`record_cash_transfer`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_transfer), [`record_corporate_action`](https://worthtrail.app/fr/mcp/tools/transactions/#record_corporate_action), [`record_sell`](https://worthtrail.app/fr/mcp/tools/transactions/#record_sell), [`record_unit_yield`](https://worthtrail.app/fr/mcp/tools/transactions/#record_unit_yield), [`update_cash_transaction`](https://worthtrail.app/fr/mcp/tools/transactions/#update_cash_transaction), [`update_transaction`](https://worthtrail.app/fr/mcp/tools/transactions/#update_transaction)
- [Positions, comptes et étiquettes](https://worthtrail.app/fr/mcp/tools/assets/) (17) [`add_cash_account`](https://worthtrail.app/fr/mcp/tools/assets/#add_cash_account), [`add_manual_asset`](https://worthtrail.app/fr/mcp/tools/assets/#add_manual_asset), [`add_market_asset`](https://worthtrail.app/fr/mcp/tools/assets/#add_market_asset), [`add_market_assets`](https://worthtrail.app/fr/mcp/tools/assets/#add_market_assets), [`close_position`](https://worthtrail.app/fr/mcp/tools/assets/#close_position), [`delete_asset`](https://worthtrail.app/fr/mcp/tools/assets/#delete_asset), [`delete_asset_price`](https://worthtrail.app/fr/mcp/tools/assets/#delete_asset_price), [`delete_tag_group`](https://worthtrail.app/fr/mcp/tools/assets/#delete_tag_group), [`list_asset_prices`](https://worthtrail.app/fr/mcp/tools/assets/#list_asset_prices), [`list_closed_positions`](https://worthtrail.app/fr/mcp/tools/assets/#list_closed_positions), [`list_deleted_records`](https://worthtrail.app/fr/mcp/tools/assets/#list_deleted_records), [`list_tags`](https://worthtrail.app/fr/mcp/tools/assets/#list_tags), [`record_asset_price`](https://worthtrail.app/fr/mcp/tools/assets/#record_asset_price), [`save_tag_group`](https://worthtrail.app/fr/mcp/tools/assets/#save_tag_group), [`search_assets`](https://worthtrail.app/fr/mcp/tools/assets/#search_assets), [`update_asset`](https://worthtrail.app/fr/mcp/tools/assets/#update_asset), [`update_closing_record`](https://worthtrail.app/fr/mcp/tools/assets/#update_closing_record)
- [Dividendes et rapprochement des relevés](https://worthtrail.app/fr/mcp/tools/income/) (12) [`get_dividend_forecast`](https://worthtrail.app/fr/mcp/tools/income/#get_dividend_forecast), [`get_dividend_settings`](https://worthtrail.app/fr/mcp/tools/income/#get_dividend_settings), [`get_reconciliation`](https://worthtrail.app/fr/mcp/tools/income/#get_reconciliation), [`list_dividend_events`](https://worthtrail.app/fr/mcp/tools/income/#list_dividend_events), [`list_dividends`](https://worthtrail.app/fr/mcp/tools/income/#list_dividends), [`record_reconciliation`](https://worthtrail.app/fr/mcp/tools/income/#record_reconciliation), [`record_statement_dividend`](https://worthtrail.app/fr/mcp/tools/income/#record_statement_dividend), [`set_dividend_basis_tag_group`](https://worthtrail.app/fr/mcp/tools/income/#set_dividend_basis_tag_group), [`set_dividend_ignored`](https://worthtrail.app/fr/mcp/tools/income/#set_dividend_ignored), [`update_dividend_default`](https://worthtrail.app/fr/mcp/tools/income/#update_dividend_default), [`update_dividend_record`](https://worthtrail.app/fr/mcp/tools/income/#update_dividend_record), [`update_dividend_setting`](https://worthtrail.app/fr/mcp/tools/income/#update_dividend_setting)
- [Dettes, dépôts à terme et plans périodiques](https://worthtrail.app/fr/mcp/tools/plans/) (16) [`add_liability`](https://worthtrail.app/fr/mcp/tools/plans/#add_liability), [`delete_liability`](https://worthtrail.app/fr/mcp/tools/plans/#delete_liability), [`list_liability_transactions`](https://worthtrail.app/fr/mcp/tools/plans/#list_liability_transactions), [`list_plan_occurrences`](https://worthtrail.app/fr/mcp/tools/plans/#list_plan_occurrences), [`list_recurring_plans`](https://worthtrail.app/fr/mcp/tools/plans/#list_recurring_plans), [`list_term_deposit_events`](https://worthtrail.app/fr/mcp/tools/plans/#list_term_deposit_events), [`list_term_deposits`](https://worthtrail.app/fr/mcp/tools/plans/#list_term_deposits), [`open_term_deposit`](https://worthtrail.app/fr/mcp/tools/plans/#open_term_deposit), [`record_liability_increase`](https://worthtrail.app/fr/mcp/tools/plans/#record_liability_increase), [`record_liability_repayment`](https://worthtrail.app/fr/mcp/tools/plans/#record_liability_repayment), [`save_investment_plan`](https://worthtrail.app/fr/mcp/tools/plans/#save_investment_plan), [`save_repayment_plan`](https://worthtrail.app/fr/mcp/tools/plans/#save_repayment_plan), [`set_liability_balance`](https://worthtrail.app/fr/mcp/tools/plans/#set_liability_balance), [`set_plan_state`](https://worthtrail.app/fr/mcp/tools/plans/#set_plan_state), [`settle_term_deposit`](https://worthtrail.app/fr/mcp/tools/plans/#settle_term_deposit), [`update_liability`](https://worthtrail.app/fr/mcp/tools/plans/#update_liability)
- [Contrats d’options et règlement](https://worthtrail.app/fr/mcp/tools/options/) (4) [`add_option_position`](https://worthtrail.app/fr/mcp/tools/options/#add_option_position), [`record_option_assignment`](https://worthtrail.app/fr/mcp/tools/options/#record_option_assignment), [`record_option_expiration`](https://worthtrail.app/fr/mcp/tools/options/#record_option_expiration), [`search_option_chain`](https://worthtrail.app/fr/mcp/tools/options/#search_option_chain)
- [Modifications de l’agent et sauvegardes](https://worthtrail.app/fr/mcp/tools/access/) (4) [`get_backup_status`](https://worthtrail.app/fr/mcp/tools/access/#get_backup_status), [`list_agent_changes`](https://worthtrail.app/fr/mcp/tools/access/#list_agent_changes), [`undo_agent_change`](https://worthtrail.app/fr/mcp/tools/access/#undo_agent_change), [`upload_backup`](https://worthtrail.app/fr/mcp/tools/access/#upload_backup)

## Connexion, autorisations et réponses

Activez Accès des agents, déverrouillez WorthTrail et attendez que le grand livre se charge. Envoyez des requêtes authentifiées au point de terminaison de bouclage Mac ou au point de terminaison LAN iPhone ou iPad actif. Chaque POST vers `/mcp` nécessite le jeton Bearer actuel. Les écritures nécessitent également Autoriser les agents à enregistrer des modifications. Discovery répertorie toutes les définitions d'outils même si l'enregistrement est désactivé. La provision gratuite couvre dix actifs, comptes de trésorerie et passifs combinés. Les transactions sur les positions existantes ne consomment pas d'article.

Des exemples montrent le `params` d'un JSON-RPC `tools/call`. Remplacez les UUID, les dates et les montants illustratifs par les identifiants recherchés et les détails réels du relevé. Les lectures réussies renvoient JSON en `result.structuredContent` et un rendu de texte en `content`. Chaque entrée d'outil décrit son résultat. Pour les lectures paginées, transmettez `next_offset` comme décalage suivant jusqu'à null.

Un aperçu d'écriture renvoie `status: needs_confirmation`, `preview`, `confirmation` et `expires_in_seconds`. L'application client affiche l'aperçu, obtient votre approbation et envoie le même outil et les mêmes arguments ainsi que le code à usage unique. Les codes sont par défaut de dix minutes, avec 2, 5, 10, 30 et 60 minutes disponibles. Le serveur vérifie le jeton, les paramètres, les arguments et le code. L'approbation humaine a lieu dans l'application client. Un changement réussi renvoie normalement `status: recorded`, son aperçu, `change_id` et `can_undo`. L'annulation elle-même ne crée pas de nouvel ID de modification.

Un jeton non valide renvoie HTTP 401. Une origine ou un hôte rejeté renvoie 403. L'argument de l'outil et les échecs de verrouillage renvoient `result.isError` et un message. Un nom d'outil inconnu est JSON-RPC −32602. Inspectez également l’état structuré pour détecter les erreurs de validation par lots. Corrigez la saisie et prévisualisez à nouveau après un code expiré ou utilisé.

Le corps de la requête HTTP est limité à 1 MiB. Les requêtes plus importantes renvoient 413. La limite de lignes de transaction est vérifiée séparément.

## Conventions de date, de devise et d'argument

Utilisez les chiffres JSON pour les montants, les prix, les quantités et les frais. Utilisez les codes de devise ISO pris en charge. Les rapports sont par défaut dans la devise de base. Les transactions utilisent la devise de la position d'investissement et le règlement en espèces facultatif nécessite une devise de compte correspondante. Utilisez ISO 8601 avec un décalage pour un horodatage d'échange. Sans décalage, l'heure locale de l'appareil s'applique. Un simple YYYY-MM-DD sur un échange signifie midi local. Les filtres de plage de dates acceptent YYYY-MM-DD. Le rapprochement des relevés accepte également un fuseau horaire IANA. Les pourcentages sont des fractions, donc 0.05 signifie 5%.

Les tableaux incluent des champs obligatoires et facultatifs, des types imbriqués et des contraintes annoncées. Les valeurs omises suivent les valeurs par défaut indiquées ou les règles conditionnelles du gestionnaire. Les nouveaux plans ont besoin d'une fréquence, les plages CUSTOM ont besoin de deux dates et un dépôt a besoin d'exactement une durée ou une spécification d'échéance. Vérifiez l'objectif de l'outil pour l'actif ou le type d'enregistrement concerné. Sur votre appareil, `initialize` renvoie `serverInfo.version`. [Téléchargez les schémas d'entrée et les annotations](https://worthtrail.app/mcp/tools/schema.json).

Deux gestionnaires spécialisent la description du champ de devise partagée dans le schéma brut. Sur search_assets, il filtre les résultats, sans restriction de devise en cas d'omission. Un relevé de dividendes utilise par défaut la devise de la position d'investissement, y compris dans un lot de rapprochement. Les tableaux documentent ces règles de gestionnaire. Les schémas téléchargeables conservent les définitions annoncées.

## Lots de transactions, échecs et tentatives

`record_batch_transactions` accepte 1–100 objets. Chacun a un `type` et les arguments correspondants à un seul outil. Les types pris en charge sont `buy`, `sell`, `cash_change`, `cash_interest`, `cash_fee` et `cash_transfer`. L'appelant fournit la commande. Toute ligne non valide renvoie `validation_failed`, des index de ligne de base zéro et des erreurs sans code. La confirmation valide les lignes dans l'ordre. Une erreur de validation générée restaure l’état précédent du portefeuille. Un lot réussi est enregistré et peut être annulé en bloc. L'atomicité des lots croisés et la récupération après l'arrêt du processus ne sont pas couvertes par cette garantie.

Les transactions ordinaires et les lots de transactions n'ont pas d'identifiant général de commerce externe, de filtre en double ou de clé d'idempotence. Le code de confirmation empêche la relecture de ce code. Un nouvel aperçu peut enregistrer deux fois les mêmes transactions. Vérifiez le journal et le grand livre après une réponse perdue. Les dividendes et le rapprochement des déclarations ont une sémantique de nouvelle tentative spécifique pour `reference` et `batch_id`. Une nouvelle tentative de correspondance peut renvoyer `already_recorded` avec `operation_id`. Les arguments contradictoires sont rejetés. Chaque tableau de lignes de réconciliation accepte au maximum 1,000 entrées. `add_market_assets` s'ouvre aux 50 titres cotés avec ses propres vérifications de symboles en double.

## Un seul achat, de l'aperçu à la confirmation

Remplacez l'exemple d'UUID par un avoir réel ouvert avant la date de transaction. Envoyez d’abord la demande d’aperçu.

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

Vérifiez les unités, le prix, les frais, le temps et le changement de position d'investissement dans structuredContent.preview. Après approbation, remplacez CODE_FROM_PREVIEW par la confirmation non expirée de cette réponse. Gardez l'ID de la position d'investissement et tous les arguments commerciaux identiques.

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

En cas de succès, vérifiez le statut et change_id, puis appelez list_transactions avec le même asset_id. Pour la saisie par lots, les deux mêmes étapes s'appliquent à l'ensemble du tableau d'éléments, y compris son ordre.

## Codes de devise pris en charge

AED · AFN · ALL · AMD · AOA · ARS · AUD · AZN · BAM · BBD · BDT · BHD · BMD · BND · BOB · BRL · BSD · BTN · BWP · BYN · BZD · CAD · CDF · CHF · CLP · CNY · COP · CRC · CVE · CZK · DKK · DOP · DZD · EGP · EUR · FJD · GBP · GEL · GHS · GMD · GTQ · GYD · HKD · HNL · HUF · IDR · ILS · INR · IQD · ISK · JMD · JOD · JPY · KES · KGS · KHR · KRW · KWD · KYD · KZT · LAK · LBP · LKR · LRD · LYD · MAD · MDL · MGA · MKD · MMK · MNT · MOP · MRU · MUR · MVR · MWK · MXN · MYR · MZN · NAD · NGN · NIO · NOK · NPR · NZD · OMR · PAB · PEN · PGK · PHP · PKR · PLN · PYG · QAR · RON · RSD · RUB · RWF · SAR · SBD · SCR · SEK · SGD · SLE · SRD · STN · SZL · THB · TJS · TMT · TND · TOP · TRY · TTD · TWD · TZS · UAH · UGX · USD · UYU · UZS · VES · VND · VUV · XAF · XCD · XOF · YER · ZAR · ZMW · ZWG

## Guides associés

- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Saisir en lot les opérations d’un relevé de courtier](https://worthtrail.app/fr/guides/bulk-investment-transactions/)
- [Historique des versions du portefeuille et de MCP](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
