[HTML](https://worthtrail.app/fr/mcp/tools/portfolio/)

# Portefeuille, performances et instantanés

Portefeuille, performances et instantanés – autorisations, paramètres, résultats et exemples d’appel. Vérifié pour la version v1.4.69. Consultez les [règles relatives aux autorisations, aux réponses, aux erreurs et aux nouvelles tentatives](https://worthtrail.app/fr/mcp/tools/#protocol).

## Outils de cette page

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

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : enregistrement de l'instantané manuel d'aujourd'hui, remplacement d'un enregistrement manuel antérieur pour aujourd'hui.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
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

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : suppression par ID d'instantané. Cela ne peut pas être annulé. L'historique automatique peut se recharger.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- |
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

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient les actifs et passifs des membres, la valeur nette et les pondérations pour chaque balise d'un groupe, y compris les éléments non balisés.

Champs de résultat (le cas échéant) · `tag_group` · `total_assets` · `groups`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- |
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

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient des quantités datées, des prix, un coût, une valeur et des dividendes en attente pour un actif ouvert, fermé ou supprimé.

Champs de résultat (le cas échéant) · `asset_id` · `days` · `next_offset`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- |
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

Lecture · activer l’accès des agents et déverrouiller l’app

Répertorie le coût et la valeur marchande des positions avec un coût d'achat enregistré, leurs gains ou pertes réalisés et non réalisés, ainsi que les gains ou pertes des positions fermées.

Champs de résultat (le cas échéant) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |

### Exemple d’appel · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient des périodes calendaires avec les gains, le rendement et la valeur finale, incluant éventuellement les cotisations.

Champs de résultat (le cas échéant) · `period` · `scope` · `periods` · `next_offset`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- |
| `asset_id` | string Facultatif | Utilisé lorsque scope = asset. |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |
| `end_date` | string Facultatif | Uniquement les périodes commençant au plus tard à ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Facultatif | Énumérez également la contribution de chaque actif et passif. Jusqu'à 400 périodes par appel. |
| `limit` | integer Facultatif | La valeur par défaut est 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Facultatif | Lignes à sauter, pour la page suivante. La valeur par défaut est 0. minimum = 0 |
| `period` | string Facultatif | Valeur par défaut : day. day · week · month · year |
| `scope` | string Facultatif | La valeur par défaut est net_worth. Pour asset, prévoir asset_id pour une position ouverte ou fermée. Pour tag, indiquez tag_group_id. Pour sélectionner une seule balise dans ce groupe, indiquez également tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Facultatif | Uniquement les règles commençant à partir de ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Facultatif | Utilisé lorsque scope = tag. Récupérez l'ID avec list_tags. |
| `tag_id` | string Facultatif | Lorsque scope = tag, spécifiez l'ID d'une balise dans le groupe ou omettez ce champ pour sélectionner l'ensemble du groupe. |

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

Lecture · activer l’accès des agents et déverrouiller l’app

Affiche l'état des prix du marché, les sources de données de marché activées, les lacunes dans les données historiques et les progrès réalisés pour combler ces lacunes.

Champs de résultat (le cas échéant) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Cet outil ne prend aucun paramètre d'entrée.

### Exemple d’appel · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Lecture · activer l’accès des agents et déverrouiller l’app

Affiche le rabattement actuel et maximum ainsi que les dates du pic, du creux et de la reprise pour chaque baisse.

Champs de résultat (le cas échéant) · `current_drawdown` · `maximum_drawdown` · `declines`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string Obligatoire | 1W, 1M, 3M, 6M et 1Y se terminent maintenant ; MTD et YTD commencent au mois ou à l'année ; ALL couvre toute l'histoire ; CUSTOM a besoin de start_date et end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Facultatif | Utilisé lorsque scope = asset. |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |
| `end_date` | string Facultatif | Dernier jour d'une plage CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Facultatif | Renvoyez également le prélèvement de chaque jour. La valeur par défaut est false. |
| `scope` | string Facultatif | La valeur par défaut est net_worth. Pour asset, prévoir asset_id pour une position ouverte ou fermée. Pour tag, indiquez tag_group_id. Pour sélectionner une seule balise dans ce groupe, indiquez également tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Facultatif | Premier jour d'une gamme CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Facultatif | Utilisé lorsque scope = tag. Récupérez l'ID avec list_tags. |
| `tag_id` | string Facultatif | Lorsque scope = tag, spécifiez l'ID d'une balise dans le groupe ou omettez ce champ pour sélectionner l'ensemble du groupe. |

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

Lecture · activer l’accès des agents et déverrouiller l’app

Affiche les taux de change par rapport au dollar américain et à la devise de base et identifie leur source. Spécifiez une date pour récupérer les taux de change historiques stockés.

Champs de résultat (le cas échéant) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string Facultatif | Un jour passé ; les tarifs de son record quotidien. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemple d’appel · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient FIRE hypothèses, portée, objectif, revenus passifs et estimations de progrès.

Champs de résultat (le cas échéant) · `settings` · `counted_scope` · `counted` · `passive_income`

Cet outil ne prend aucun paramètre d'entrée.

### Exemple d’appel · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Lecture · activer l’accès des agents et déverrouiller l’app

Indique la valeur nette, les actifs, les dettes, le nombre de positions et le résultat des positions dont le coût d’acquisition est renseigné.

Champs de résultat (le cas échéant) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- |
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

Lecture · activer l’accès des agents et déverrouiller l’app

Affiche les évaluations de début et de fin, la variation de valeur et le retour sur investissement. Si les données historiques sont insuffisantes, certains champs peuvent être null. Pour CUSTOM, précisez les deux dates.

Champs de résultat (le cas échéant) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- |
| `range` | string Obligatoire | 1W, 1M, 3M, 6M et 1Y se terminent maintenant ; MTD et YTD commencent au mois ou à l'année ; ALL couvre toute l'histoire ; CUSTOM a besoin de start_date et end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Facultatif | Utilisé lorsque scope = asset. |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |
| `curve` | string Facultatif | Utilisez value (par défaut) pour tracer la valeur totale des positions sélectionnées. Utilisez earnings pour tracer le profit ou la perte cumulé depuis le premier jour. value · earnings |
| `end_date` | string Facultatif | Dernier jour d'une plage CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Facultatif | Renvoyez également chaque point du graphique. La valeur par défaut est false. |
| `scope` | string Facultatif | La valeur par défaut est net_worth. Pour asset, prévoir asset_id pour une position ouverte ou fermée. Pour tag, indiquez tag_group_id. Pour sélectionner une seule balise dans ce groupe, indiquez également tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Facultatif | Premier jour d'une gamme CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Facultatif | Utilisé lorsque scope = tag. Récupérez l'ID avec list_tags. |
| `tag_id` | string Facultatif | Lorsque scope = tag, spécifiez l'ID d'une balise dans le groupe ou omettez ce champ pour sélectionner l'ensemble du groupe. |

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

Lecture · activer l’accès des agents et déverrouiller l’app

Affiche les positions, les encours et les taux de change dans l'instantané sélectionné, les sources de ses prix et si ses données sont complètes.

Champs de résultat (le cas échéant) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |
| `date` | string Facultatif | Un jour ; son enregistrement quotidien est utilisé. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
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

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient la valeur nette datée, les valeurs de l'actif et du passif ainsi que le nombre de jours sources. max_points contrôle l'échantillonnage.

Champs de résultat (le cas échéant) · `currency` · `day_count` · `points`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- |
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

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient le solde total du passif dans la devise de reporting et les enregistrements de passif individuels.

Champs de résultat (le cas échéant) · `currency` · `total` · `liabilities`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Facultatif | Code de devise ISO dans lequel déclarer les montants. La valeur par défaut est la devise de base de l'utilisateur. |

### Exemple d’appel · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Lecture · activer l’accès des agents et déverrouiller l’app

Répertorie les positions d'investissement ouvertes et les comptes de trésorerie avec leurs identifiants, devises d'origine, quantités, valorisations, coûts, pondérations et étiquettes de portefeuille. Utilisez currency pour sélectionner la devise de déclaration des montants.

Champs de résultat (le cas échéant) · `currency` · `as_of` · `positions`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- |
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

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient des identifiants d'enregistrement datés et des sources pour les détails ou la suppression de l'instantané.

Champs de résultat (le cas échéant) · `currency` · `records`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- |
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

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d’enregistrer le changement suivant : changer la devise de reporting du portefeuille.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- |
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

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : un changement dans les hypothèses FIRE. Utilisez les dépenses annuelles dans la devise de base et les taux sous forme de fractions.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- |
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

- [Référence des outils MCP](https://worthtrail.app/fr/mcp/tools/)
- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Historique des versions du portefeuille et de MCP](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
