[HTML](https://worthtrail.app/fr/mcp/tools/)

# Référence des outils MCP WorthTrail

Cette référence s’appuie sur le catalogue `tools/list` de WorthTrail 1.4.69. Trouvez un outil selon la tâche visée, puis utilisez les identifiants de votre propre portefeuille pour construire l’appel.

## Choisir un outil par tâche

- [Portefeuille, performances et instantanés](https://worthtrail.app/fr/mcp/tools/portfolio/) (19) [`create_snapshot`](https://worthtrail.app/fr/mcp/tools/portfolio/#create_snapshot), [`delete_snapshots`](https://worthtrail.app/fr/mcp/tools/portfolio/#delete_snapshots), [`get_allocation`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_allocation), [`get_asset_history`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_asset_history), [`get_cost_basis`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_cost_basis), [`get_daily_earnings`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_daily_earnings), [`get_data_status`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_data_status), [`get_drawdown`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_drawdown), [`get_exchange_rates`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_exchange_rates), [`get_fire`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_fire), [`get_net_worth`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_net_worth), [`get_performance`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_performance), [`get_snapshot_detail`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_snapshot_detail), [`get_snapshots`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_snapshots), [`list_liabilities`](https://worthtrail.app/fr/mcp/tools/portfolio/#list_liabilities), [`list_positions`](https://worthtrail.app/fr/mcp/tools/portfolio/#list_positions), [`list_snapshot_records`](https://worthtrail.app/fr/mcp/tools/portfolio/#list_snapshot_records), [`set_base_currency`](https://worthtrail.app/fr/mcp/tools/portfolio/#set_base_currency), [`update_fire_settings`](https://worthtrail.app/fr/mcp/tools/portfolio/#update_fire_settings)
- [Opérations d’investissement et comptes espèces](https://worthtrail.app/fr/mcp/tools/transactions/) (15) [`correct_holding`](https://worthtrail.app/fr/mcp/tools/transactions/#correct_holding), [`delete_transaction`](https://worthtrail.app/fr/mcp/tools/transactions/#delete_transaction), [`list_history`](https://worthtrail.app/fr/mcp/tools/transactions/#list_history), [`list_transactions`](https://worthtrail.app/fr/mcp/tools/transactions/#list_transactions), [`record_batch_transactions`](https://worthtrail.app/fr/mcp/tools/transactions/#record_batch_transactions), [`record_buy`](https://worthtrail.app/fr/mcp/tools/transactions/#record_buy), [`record_cash_change`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_change), [`record_cash_fee`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_fee), [`record_cash_interest`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_interest), [`record_cash_transfer`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_transfer), [`record_corporate_action`](https://worthtrail.app/fr/mcp/tools/transactions/#record_corporate_action), [`record_sell`](https://worthtrail.app/fr/mcp/tools/transactions/#record_sell), [`record_unit_yield`](https://worthtrail.app/fr/mcp/tools/transactions/#record_unit_yield), [`update_cash_transaction`](https://worthtrail.app/fr/mcp/tools/transactions/#update_cash_transaction), [`update_transaction`](https://worthtrail.app/fr/mcp/tools/transactions/#update_transaction)
- [Positions, comptes et étiquettes](https://worthtrail.app/fr/mcp/tools/assets/) (17) [`add_cash_account`](https://worthtrail.app/fr/mcp/tools/assets/#add_cash_account), [`add_manual_asset`](https://worthtrail.app/fr/mcp/tools/assets/#add_manual_asset), [`add_market_asset`](https://worthtrail.app/fr/mcp/tools/assets/#add_market_asset), [`add_market_assets`](https://worthtrail.app/fr/mcp/tools/assets/#add_market_assets), [`close_position`](https://worthtrail.app/fr/mcp/tools/assets/#close_position), [`delete_asset`](https://worthtrail.app/fr/mcp/tools/assets/#delete_asset), [`delete_asset_price`](https://worthtrail.app/fr/mcp/tools/assets/#delete_asset_price), [`delete_tag_group`](https://worthtrail.app/fr/mcp/tools/assets/#delete_tag_group), [`list_asset_prices`](https://worthtrail.app/fr/mcp/tools/assets/#list_asset_prices), [`list_closed_positions`](https://worthtrail.app/fr/mcp/tools/assets/#list_closed_positions), [`list_deleted_records`](https://worthtrail.app/fr/mcp/tools/assets/#list_deleted_records), [`list_tags`](https://worthtrail.app/fr/mcp/tools/assets/#list_tags), [`record_asset_price`](https://worthtrail.app/fr/mcp/tools/assets/#record_asset_price), [`save_tag_group`](https://worthtrail.app/fr/mcp/tools/assets/#save_tag_group), [`search_assets`](https://worthtrail.app/fr/mcp/tools/assets/#search_assets), [`update_asset`](https://worthtrail.app/fr/mcp/tools/assets/#update_asset), [`update_closing_record`](https://worthtrail.app/fr/mcp/tools/assets/#update_closing_record)
- [Dividendes et rapprochement de relevés](https://worthtrail.app/fr/mcp/tools/income/) (12) [`get_dividend_forecast`](https://worthtrail.app/fr/mcp/tools/income/#get_dividend_forecast), [`get_dividend_settings`](https://worthtrail.app/fr/mcp/tools/income/#get_dividend_settings), [`get_reconciliation`](https://worthtrail.app/fr/mcp/tools/income/#get_reconciliation), [`list_dividend_events`](https://worthtrail.app/fr/mcp/tools/income/#list_dividend_events), [`list_dividends`](https://worthtrail.app/fr/mcp/tools/income/#list_dividends), [`record_reconciliation`](https://worthtrail.app/fr/mcp/tools/income/#record_reconciliation), [`record_statement_dividend`](https://worthtrail.app/fr/mcp/tools/income/#record_statement_dividend), [`set_dividend_basis_tag_group`](https://worthtrail.app/fr/mcp/tools/income/#set_dividend_basis_tag_group), [`set_dividend_ignored`](https://worthtrail.app/fr/mcp/tools/income/#set_dividend_ignored), [`update_dividend_default`](https://worthtrail.app/fr/mcp/tools/income/#update_dividend_default), [`update_dividend_record`](https://worthtrail.app/fr/mcp/tools/income/#update_dividend_record), [`update_dividend_setting`](https://worthtrail.app/fr/mcp/tools/income/#update_dividend_setting)
- [Passifs, dépôts à terme et plans programmés](https://worthtrail.app/fr/mcp/tools/plans/) (16) [`add_liability`](https://worthtrail.app/fr/mcp/tools/plans/#add_liability), [`delete_liability`](https://worthtrail.app/fr/mcp/tools/plans/#delete_liability), [`list_liability_transactions`](https://worthtrail.app/fr/mcp/tools/plans/#list_liability_transactions), [`list_plan_occurrences`](https://worthtrail.app/fr/mcp/tools/plans/#list_plan_occurrences), [`list_recurring_plans`](https://worthtrail.app/fr/mcp/tools/plans/#list_recurring_plans), [`list_term_deposit_events`](https://worthtrail.app/fr/mcp/tools/plans/#list_term_deposit_events), [`list_term_deposits`](https://worthtrail.app/fr/mcp/tools/plans/#list_term_deposits), [`open_term_deposit`](https://worthtrail.app/fr/mcp/tools/plans/#open_term_deposit), [`record_liability_increase`](https://worthtrail.app/fr/mcp/tools/plans/#record_liability_increase), [`record_liability_repayment`](https://worthtrail.app/fr/mcp/tools/plans/#record_liability_repayment), [`save_investment_plan`](https://worthtrail.app/fr/mcp/tools/plans/#save_investment_plan), [`save_repayment_plan`](https://worthtrail.app/fr/mcp/tools/plans/#save_repayment_plan), [`set_liability_balance`](https://worthtrail.app/fr/mcp/tools/plans/#set_liability_balance), [`set_plan_state`](https://worthtrail.app/fr/mcp/tools/plans/#set_plan_state), [`settle_term_deposit`](https://worthtrail.app/fr/mcp/tools/plans/#settle_term_deposit), [`update_liability`](https://worthtrail.app/fr/mcp/tools/plans/#update_liability)
- [Contrats d’options et règlement](https://worthtrail.app/fr/mcp/tools/options/) (4) [`add_option_position`](https://worthtrail.app/fr/mcp/tools/options/#add_option_position), [`record_option_assignment`](https://worthtrail.app/fr/mcp/tools/options/#record_option_assignment), [`record_option_expiration`](https://worthtrail.app/fr/mcp/tools/options/#record_option_expiration), [`search_option_chain`](https://worthtrail.app/fr/mcp/tools/options/#search_option_chain)
- [Journal des modifications et sauvegardes](https://worthtrail.app/fr/mcp/tools/access/) (4) [`get_backup_status`](https://worthtrail.app/fr/mcp/tools/access/#get_backup_status), [`list_agent_changes`](https://worthtrail.app/fr/mcp/tools/access/#list_agent_changes), [`undo_agent_change`](https://worthtrail.app/fr/mcp/tools/access/#undo_agent_change), [`upload_backup`](https://worthtrail.app/fr/mcp/tools/access/#upload_backup)

## Connexion, autorisations et réponses

Activez Accès des agents, déverrouillez WorthTrail et attendez le chargement complet du journal. Envoyez des requêtes authentifiées au point de terminaison loopback du Mac ou au point de terminaison réseau local actif de l’iPhone ou de l’iPad. Chaque requête POST vers `/mcp` exige le jeton Bearer en cours. Les écritures exigent également « Autoriser les agents à enregistrer des modifications ». La découverte liste toutes les définitions d’outils même lorsque l’écriture est désactivée. La formule gratuite couvre dix actifs, comptes espèces et passifs cumulés ; les opérations sur des positions existantes ne consomment pas d’emplacement supplémentaire.

Les exemples présentent l’objet `params` d’un appel JSON-RPC `tools/call`. Remplacez les UUID, dates et montants d’illustration par des identifiants consultés et les données réelles de votre relevé. Les lectures réussies renvoient du JSON dans `result.structuredContent` ainsi qu’une version texte dans `content`. Chaque fiche décrit les champs renvoyés. Pour les lectures paginées, transmettez `next_offset` comme décalage suivant jusqu’à obtenir null.

Un aperçu d’écriture renvoie `status: needs_confirmation`, `preview`, `confirmation` et `expires_in_seconds`. Le client affiche l’aperçu, recueille votre accord et renvoie le même outil avec des paramètres identiques accompagnés du code à usage unique. Les codes expirent par défaut au bout de dix minutes (choix possibles : 2, 5, 10, 30 ou 60 minutes). Le serveur contrôle le jeton, les réglages, les paramètres et le code ; la validation humaine se déroule dans le client. Une modification réussie renvoie généralement `status: recorded`, son aperçu, `change_id` et `can_undo`. L’annulation ne crée pas de nouvel identifiant de modification.

Un jeton invalide renvoie HTTP 401 ; une origine ou un hôte refusé renvoie HTTP 403. Les erreurs de paramètres ou de verrouillage renvoient `result.isError` accompagné d’un message. Un nom d’outil inconnu renvoie JSON-RPC −32602. Examinez aussi le statut structuré en cas d’erreur de validation d’un lot. Corrigez les données puis demandez un nouvel aperçu si un code est expiré ou déjà utilisé.

Le corps d’une requête HTTP est limité à 1 Mio ; les requêtes plus volumineuses reçoivent HTTP 413. La limite du nombre de lignes de transaction est contrôlée séparément.

## Conventions de dates, devises et paramètres

Utilisez des nombres JSON pour les montants, cours, quantités et frais, ainsi que les codes de devises ISO pris en charge. Les rapports utilisent par défaut la devise de référence. Les opérations utilisent la devise de la position, et un règlement optionnel sur compte espèces exige un compte dans la même devise. Utilisez le format ISO 8601 avec décalage horaire pour l’horodatage d’une opération ; sans décalage, l’heure locale de l’appareil s’applique. Une simple date YYYY-MM-DD correspond à midi heure locale. Les filtres de plage de dates acceptent YYYY-MM-DD, et le rapprochement de relevés accepte aussi un fuseau horaire IANA. Les pourcentages s’expriment sous forme décimale : 0,05 signifie 5 %.

Les tableaux détaillent champs obligatoires et optionnels, types imbriqués et contraintes déclarées. Les valeurs omises suivent les valeurs par défaut indiquées ou les règles conditionnelles du gestionnaire : les nouveaux plans exigent une fréquence, les plages CUSTOM demandent deux dates et un dépôt à terme requiert exactement une durée ou une date d’échéance. Vérifiez la finalité de l’outil selon la nature de l’actif ou de l’écriture. Sur votre appareil, `initialize` renvoie `serverInfo.version`. [Télécharger les schémas d’entrée et les annotations](https://worthtrail.app/mcp/tools/schema.json).

Deux gestionnaires précisent la description générique du champ devise dans le schéma brut : sur search_assets, il filtre les résultats (aucune restriction de devise s’il est omis). Un dividende issu d’un relevé utilise par défaut la devise de la position, y compris au sein d’un lot de rapprochement. Les tableaux documentent ces règles, tandis que les schémas téléchargeables conservent les définitions publiées.

## Lots d’opérations, erreurs et nouvelles tentatives

`record_batch_transactions` accepte de 1 à 100 objets, chacun doté d’un `type` et des paramètres correspondants de l’outil unitaire. Les types pris en charge sont `buy`, `sell`, `cash_change`, `cash_interest`, `cash_fee` et `cash_transfer`. L’appelant fixe l’ordre. Toute ligne invalide renvoie `validation_failed`, les indices de ligne à partir de zéro et les erreurs sans code de confirmation. La confirmation applique les lignes dans l’ordre ; une erreur lors de l’enregistrement restaure l’état antérieur du portefeuille. Un lot réussi est consigné et peut être annulé en bloc. L’atomicité entre plusieurs lots et la reprise après arrêt brutal du processus ne sont pas garanties.

Les opérations ordinaires et les lots de transactions ne disposent ni d’identifiant externe générique, ni de filtre anti-doublon, ni de clé d’idempotence. Le code de confirmation empêche uniquement de rejouer ce code précis ; un nouvel aperçu peut enregistrer deux fois les mêmes opérations. Vérifiez le journal des modifications et l’historique après une réponse perdue. Les dividendes de relevé et le rapprochement disposent en revanche d’une sémantique de réessai dédiée via `reference` et `batch_id` : une nouvelle tentative identique peut renvoyer `already_recorded` avec `operation_id`, tandis que des paramètres contradictoires sont rejetés. Chaque tableau de lignes de rapprochement accepte au plus 1 000 entrées. `add_market_assets` crée jusqu’à 50 positions cotées avec son propre contrôle des doublons de symboles.

## Un achat, de l’aperçu à la confirmation

Remplacez l’UUID d’exemple par une véritable position ouverte avant la date de l’opération, puis envoyez d’abord la demande d’aperçu.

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

Vérifiez la quantité, le cours, les frais, l’horodatage et la variation de position dans structuredContent.preview. Après votre accord, remplacez CODE_FROM_PREVIEW par le code de confirmation encore valide issu de cette réponse, en conservant strictement à l’identique l’identifiant de la position et tous les paramètres de l’opération.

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

En cas de succès, vérifiez status et change_id, puis appelez list_transactions avec le même asset_id. Pour une saisie par lots, les deux mêmes étapes s’appliquent à l’ensemble du tableau items, ordre compris.

## Codes de devises pris en charge

AED · AFN · ALL · AMD · AOA · ARS · AUD · AZN · BAM · BBD · BDT · BHD · BMD · BND · BOB · BRL · BSD · BTN · BWP · BYN · BZD · CAD · CDF · CHF · CLP · CNY · COP · CRC · CVE · CZK · DKK · DOP · DZD · EGP · EUR · FJD · GBP · GEL · GHS · GMD · GTQ · GYD · HKD · HNL · HUF · IDR · ILS · INR · IQD · ISK · JMD · JOD · JPY · KES · KGS · KHR · KRW · KWD · KYD · KZT · LAK · LBP · LKR · LRD · LYD · MAD · MDL · MGA · MKD · MMK · MNT · MOP · MRU · MUR · MVR · MWK · MXN · MYR · MZN · NAD · NGN · NIO · NOK · NPR · NZD · OMR · PAB · PEN · PGK · PHP · PKR · PLN · PYG · QAR · RON · RSD · RUB · RWF · SAR · SBD · SCR · SEK · SGD · SLE · SRD · STN · SZL · THB · TJS · TMT · TND · TOP · TRY · TTD · TWD · TZS · UAH · UGX · USD · UYU · UZS · VES · VND · VUV · XAF · XCD · XOF · YER · ZAR · ZMW · ZWG

## Guides associés

- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Enregistrer un relevé d’opérations historiques en un seul lot vérifié](https://worthtrail.app/fr/guides/bulk-investment-transactions/)
- [Historique des versions](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
