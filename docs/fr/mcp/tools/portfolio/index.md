[HTML](https://worthtrail.app/fr/mcp/tools/portfolio/)

# Portefeuille, performances et instantanés

Portefeuille, performances et instantanés : autorisations, paramètres, résultats et exemples d’appels. Vérifié pour v1.4.69. Consultez les [règles communes d’autorisation, de réponse, d’erreur et de réessai](https://worthtrail.app/fr/mcp/tools/#protocol).

## Outils sur cette page

- [`create_snapshot`](https://worthtrail.app/fr/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/fr/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/fr/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/fr/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/fr/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/fr/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/fr/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/fr/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise l’enregistrement d’un instantané manuel pour aujourd’hui, en remplaçant tout instantané manuel antérieur du jour.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise la suppression d’instantanés par identifiants. Opération irréversible ; l’historique automatique peut être régénéré.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `snapshot_ids` | array[string] Obligatoire | Identifiants de list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "delete_snapshots",
  "arguments": {
    "snapshot_ids": [
      "00000000-0000-4000-8000-000000000004"
    ]
  }
}
````

## `get_allocation`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie les actifs, passifs, valeur nette et pondérations de chaque étiquette d’un groupe, y compris les éléments non étiquetés.

Champs renvoyés (le cas échéant) · `tag_group` · `total_assets` · `groups`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `tag_group_id` | string Obligatoire | À partir du list_tags. |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |

### Exemple d’appel · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie les quantités, cours, prix de revient, valorisations et dividendes en attente datés d’un actif ouvert, clôturé ou supprimé.

Champs renvoyés (le cas échéant) · `asset_id` · `days` · `next_offset`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `asset_id` | string Obligatoire | À partir de list_positions, list_closed_positions ou d'un instantané. |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |
| `end_date` | string Facultatif | Dernier jour inclus. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Facultatif | La valeur par défaut est 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Facultatif | Lignes à sauter, pour la page suivante. La valeur par défaut est 0. minimum = 0 |
| `start_date` | string Facultatif | Premier jour inclus. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemple d’appel · tools/call

````
{
  "name": "get_asset_history",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 30
  }
}
````

## `get_cost_basis`

Lecture · activer Accès des agents et déverrouiller l’app

Liste les positions avec prix de revient, leur coût, leur valeur de marché, leurs gains ou pertes réalisés et latents, ainsi que les résultats des positions clôturées.

Champs renvoyés (le cas échéant) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |

### Exemple d’appel · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie les périodes calendaires avec gains, rendement et valeur finale, avec en option la contribution de chaque actif et passif.

Champs renvoyés (le cas échéant) · `period` · `scope` · `periods` · `next_offset`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `asset_id` | string Facultatif | Utilisé lorsque scope = asset. |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |
| `end_date` | string Facultatif | Uniquement les périodes commençant au plus tard à ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Facultatif | Énumérez également la contribution de chaque actif et passif. Jusqu'à 400 périodes par appel. |
| `limit` | integer Facultatif | La valeur par défaut est 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Facultatif | Lignes à sauter, pour la page suivante. La valeur par défaut est 0. minimum = 0 |
| `period` | string Facultatif | Valeur par défaut : day. day · week · month · year |
| `scope` | string Facultatif | La valeur par défaut est net_worth. Pour asset, prévoir asset_id pour une position ouverte ou fermée. Pour tag, indiquez tag_group_id. Pour sélectionner une seule étiquette dans ce groupe, indiquez également tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Facultatif | Uniquement les règles commençant à partir de ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Facultatif | Utilisé lorsque scope = tag. Récupérez l'ID avec list_tags. |
| `tag_id` | string Facultatif | Lorsque scope = tag, spécifiez l'ID d'une étiquette dans le groupe ou omettez ce champ pour sélectionner l'ensemble du groupe. |

### Exemple d’appel · tools/call

````
{
  "name": "get_daily_earnings",
  "arguments": {
    "period": "month",
    "include_contributions": true,
    "limit": 12
  }
}
````

## `get_data_status`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie l’état des cotations, les sources activées, les lacunes d’historique et l’avancement du recalcul.

Champs renvoyés (le cas échéant) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Aucun paramètre d’entrée.

### Exemple d’appel · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie le drawdown actuel et maximal ainsi que chaque phase de baisse avec ses dates de pic, de creux et de reprise.

Champs renvoyés (le cas échéant) · `current_drawdown` · `maximum_drawdown` · `declines`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `range` | string Obligatoire | 1W, 1M, 3M, 6M et 1Y se terminent maintenant ; MTD et YTD commencent au mois ou à l'année ; ALL couvre toute l'histoire ; CUSTOM a besoin de start_date et end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Facultatif | Utilisé lorsque scope = asset. |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |
| `end_date` | string Facultatif | Dernier jour d'une plage CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Facultatif | Renvoie aussi le drawdown quotidien. Par défaut false. |
| `scope` | string Facultatif | La valeur par défaut est net_worth. Pour asset, prévoir asset_id pour une position ouverte ou fermée. Pour tag, indiquez tag_group_id. Pour sélectionner une seule étiquette dans ce groupe, indiquez également tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Facultatif | Premier jour d'une gamme CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Facultatif | Utilisé lorsque scope = tag. Récupérez l'ID avec list_tags. |
| `tag_id` | string Facultatif | Lorsque scope = tag, spécifiez l'ID d'une étiquette dans le groupe ou omettez ce champ pour sélectionner l'ensemble du groupe. |

### Exemple d’appel · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie les taux de change par USD et dans la devise de référence avec leur source. Une date permet d’interroger les taux archivés.

Champs renvoyés (le cas échéant) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `date` | string Facultatif | Une date passée ; utilise les taux de change de l’enregistrement quotidien de ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemple d’appel · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie les hypothèses FIRE, le périmètre, l’objectif, les revenus passifs et l’estimation d’avancement.

Champs renvoyés (le cas échéant) · `settings` · `counted_scope` · `counted` · `passive_income`

Aucun paramètre d’entrée.

### Exemple d’appel · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie le patrimoine net, les actifs, les passifs, le nombre d’éléments ainsi que les gains et pertes des positions dotées d’un prix de revient.

Champs renvoyés (le cas échéant) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |

### Exemple d’appel · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie les valeurs de début et de fin, la variation et le rendement d’investissement. En cas d’historique insuffisant, certains champs peuvent être null. CUSTOM exige les deux dates.

Champs renvoyés (le cas échéant) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `range` | string Obligatoire | 1W, 1M, 3M, 6M et 1Y se terminent maintenant ; MTD et YTD commencent au mois ou à l'année ; ALL couvre toute l'histoire ; CUSTOM a besoin de start_date et end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Facultatif | Utilisé lorsque scope = asset. |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |
| `curve` | string Facultatif | value (par défaut) trace la valeur du périmètre ; earnings trace les gains et pertes cumulés depuis le premier jour, comme le graphique des gains et pertes. value · earnings |
| `end_date` | string Facultatif | Dernier jour d'une plage CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Facultatif | Renvoyez également chaque point du graphique. La valeur par défaut est false. |
| `scope` | string Facultatif | La valeur par défaut est net_worth. Pour asset, prévoir asset_id pour une position ouverte ou fermée. Pour tag, indiquez tag_group_id. Pour sélectionner une seule étiquette dans ce groupe, indiquez également tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Facultatif | Premier jour d'une gamme CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Facultatif | Utilisé lorsque scope = tag. Récupérez l'ID avec list_tags. |
| `tag_id` | string Facultatif | Lorsque scope = tag, spécifiez l'ID d'une étiquette dans le groupe ou omettez ce champ pour sélectionner l'ensemble du groupe. |

### Exemple d’appel · tools/call

````
{
  "name": "get_performance",
  "arguments": {
    "range": "1M",
    "include_points": true
  }
}
````

## `get_snapshot_detail`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie les positions, dettes, taux de change, sources de cours et complétude d’un instantané donné.

Champs renvoyés (le cas échéant) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |
| `date` | string Facultatif | Une date ; l’enregistrement quotidien de ce jour est utilisé. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Facultatif | Un enregistrement du list_snapshot_records. |

### Exemple d’appel · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie les valeurs datées du patrimoine net, des actifs et des passifs ainsi que le nombre de jours sources. max_points limite le nombre de points renvoyés.

Champs renvoyés (le cas échéant) · `currency` · `day_count` · `points`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |
| `end_date` | string Facultatif | Dernier jour inclus. La valeur par défaut est aujourd'hui. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Facultatif | La valeur par défaut est 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Facultatif | Premier jour inclus. La valeur par défaut est l'enregistrement le plus ancien. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemple d’appel · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie le solde total des passifs dans la devise de rapport ainsi que chaque passif individuel.

Champs renvoyés (le cas échéant) · `currency` · `total` · `liabilities`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |

### Exemple d’appel · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Lecture · activer Accès des agents et déverrouiller l’app

Liste les positions ouvertes et comptes espèces avec identifiants, devise d’origine, quantités, valorisations, prix de revient, pondérations et étiquettes. Le paramètre currency choisit la devise de rapport.

Champs renvoyés (le cas échéant) · `currency` · `as_of` · `positions`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `category` | string Facultatif | Uniquement les postes de cette catégorie. `custom` couvre les espèces, les dépôts et les actifs évalués manuellement. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |

### Exemple d’appel · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Lecture · activer Accès des agents et déverrouiller l’app

Liste les identifiants et sources des instantanés datés pour consultation détaillée ou suppression.

Champs renvoyés (le cas échéant) · `currency` · `records`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `end_date` | string Facultatif | Dernier jour, le YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Facultatif | La valeur par défaut est 100. maximum = 500 / minimum = 1 |
| `start_date` | string Facultatif | Premier jour, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemple d’appel · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise le changement de devise de rapport du portefeuille.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `currency` | string Obligatoire | Code de devise ISO 4217, tel que USD ou CNY. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise une modification des hypothèses FIRE. Indiquez les dépenses annuelles en devise de référence et les taux sous forme décimale.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `annual_contribution` | number | null Facultatif | Ajouté chaque année, dans la devise de base ; null est automatique (ce qui est venu de l'extérieur au cours des douze derniers mois). minimum = 0 |
| `annual_spending` | number Facultatif | Dépenses annuelles dans la devise de base. exclusiveMinimum = 0 |
| `birth_year` | integer | null Facultatif | Avec plan_to_age, prévoyez cet âge ; les deux null à planifier uniquement en fonction du taux de retrait. |
| `expected_return` | number Facultatif | Rendement annuel sous forme de fraction, pour la projection uniquement. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Facultatif | Considérez les dividendes des douze prochains mois comme un revenu passif. |
| `include_interest` | boolean Facultatif | Considérez les intérêts des dépôts à terme des douze prochains mois comme un revenu passif. |
| `plan_to_age` | integer | null Facultatif | Âge cible pour la projection financière. Il doit dépasser l'âge actuel. |
| `withdrawal_rate` | number Facultatif | Taux de retrait en valeur décimale. La règle des 4 % correspond à 0.04. Choisissez 0.03, 0.035, 0.04 ou un autre taux. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Guides associés

- [Référence des outils MCP WorthTrail](https://worthtrail.app/fr/mcp/tools/)
- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Historique des versions](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
