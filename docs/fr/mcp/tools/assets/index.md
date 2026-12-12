[HTML](https://worthtrail.app/fr/mcp/tools/assets/)

# Positions, comptes et étiquettes

Positions, comptes et étiquettes : autorisations, paramètres, résultats et exemples d’appels. Vérifié pour v1.4.69. Consultez les [règles communes d’autorisation, de réponse, d’erreur et de réessai](https://worthtrail.app/fr/mcp/tools/#protocol).

## Outils sur cette page

- [`add_cash_account`](https://worthtrail.app/fr/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/fr/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/fr/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/fr/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/fr/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/fr/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/fr/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/fr/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/fr/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/fr/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/fr/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/fr/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/fr/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/fr/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/fr/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/fr/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/fr/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise la création d’un compte espèces avec solde initial et devise. Renvoie asset_id après validation.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `balance` | number Obligatoire | Solde dans cette devise. |
| `currency` | string Obligatoire | Code de devise ISO, tel que CNY ou USD. |
| `name` | string Obligatoire | Nom du compte. maxLength = 100 / minLength = 1 |
| `date` | string Facultatif | Date et heure de l’opération : ISO 8601 (heure locale sans décalage) ou YYYY-MM-DD pour midi ce jour-là. Par défaut maintenant. Ne peut pas être dans le futur. |
| `notes` | string Facultatif | Notes facultatives affichées dans WorthTrail. maxLength = 500 |
| `tags` | object Facultatif | Étiquettes facultatives comme {"tag group": "tag"}, par nom ou identifiant de list_tags ; null efface un groupe et les groupes laissés de côté conservent leur étiquette. Un groupe ou un tag qui n'existe pas encore est créé d'abord avec save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "add_cash_account",
  "arguments": {
    "name": "Broker A cash",
    "currency": "USD",
    "balance": 2500
  }
}
````

## `add_manual_asset`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise la création d’un actif valorisé manuellement. Renvoie asset_id après validation.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `currency` | string Obligatoire | Code de devise ISO. |
| `name` | string Obligatoire | Nom de l'actif. maxLength = 100 / minLength = 1 |
| `price` | number Obligatoire | Valeur actuelle par unité. exclusiveMinimum = 0 |
| `quantity` | number Obligatoire | Parts détenues ; 1 pour un seul article. exclusiveMinimum = 0 |
| `average_cost` | number Facultatif | Coût optionnel par unité. minimum = 0 |
| `date` | string Facultatif | Date et heure de l’opération : ISO 8601 (heure locale sans décalage) ou YYYY-MM-DD pour midi ce jour-là. Par défaut maintenant. Ne peut pas être dans le futur. |
| `notes` | string Facultatif | Notes facultatives affichées dans WorthTrail. maxLength = 500 |
| `symbol` | string Facultatif | Code court facultatif ; par défaut le nom. maxLength = 20 |
| `tags` | object Facultatif | Étiquettes facultatives comme {"tag group": "tag"}, par nom ou identifiant de list_tags ; null efface un groupe et les groupes laissés de côté conservent leur étiquette. Un groupe ou un tag qui n'existe pas encore est créé d'abord avec save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "add_manual_asset",
  "arguments": {
    "name": "Property",
    "currency": "USD",
    "quantity": 1,
    "price": 200000
  }
}
````

## `add_market_asset`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise l’ouverture d’une position cotée à partir d’un résultat de recherche, en signalant les symboles déjà détenus. Renvoie asset_id après validation.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `quantity` | number Obligatoire | Unités détenues. exclusiveMinimum = 0 |
| `result_id` | string Obligatoire | De search_assets, comme yahooFinance-ETN. |
| `allow_duplicate` | boolean Facultatif | La valeur par défaut est false, qui refuse une annonce déjà détenue. true ajoute une position distincte de la même annonce, comme celle d'un autre compte. |
| `average_cost` | number Facultatif | Coût moyen facultatif par unité dans la devise de l'actif. Sans cela, aucun coût ni gain n’est suivi. Obligatoire avec cash_account_id, où il s'agit du prix d'achat. minimum = 0 |
| `cash_account_id` | string Facultatif | Compte espèces facultatif dans la même devise que celle utilisée pour le paiement. |
| `date` | string Facultatif | Lorsque vous avez commencé à détenir l'actif : ISO 8601, ou YYYY-MM-DD pour midi, heure locale. La valeur par défaut est maintenant. |
| `fee` | number Facultatif | Frais de transaction d'ouverture facultatifs dans la devise de l'actif. S'ajoute au coût de base initial et aux sorties de fonds. Nécessite average_cost. minimum = 0 |
| `name` | string Facultatif | Nom facultatif à afficher à la place du nom du marché. maxLength = 100 |
| `notes` | string Facultatif | Notes facultatives affichées dans WorthTrail. maxLength = 500 |
| `tags` | object Facultatif | Étiquettes facultatives comme {"tag group": "tag"}, par nom ou identifiant de list_tags ; null efface un groupe et les groupes laissés de côté conservent leur étiquette. Un groupe ou un tag qui n'existe pas encore est créé d'abord avec save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "add_market_asset",
  "arguments": {
    "result_id": "yahooFinance-ETN",
    "quantity": 5,
    "average_cost": 80
  }
}
````

## `add_market_assets`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Vérifie jusqu’à 50 positions cotées d’ouverture. Une validation renvoie asset_ids ; un aperçu rejeté renvoie status rejected avec les détails sans code.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `items` | array[object] Obligatoire |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Obligatoire | Unités détenues. exclusiveMinimum = 0 |
| `items[].result_id` | string Obligatoire | De search_assets, comme yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Facultatif | La valeur par défaut est false, qui refuse une annonce déjà détenue. true ajoute une position distincte de la même annonce, comme celle d'un autre compte. |
| `items[].average_cost` | number Facultatif | Coût moyen facultatif par unité dans la devise de l'actif. Sans cela, aucun coût ni gain n’est suivi. Obligatoire avec cash_account_id, où il s'agit du prix d'achat. minimum = 0 |
| `items[].cash_account_id` | string Facultatif | Compte espèces facultatif dans la même devise que celle utilisée pour le paiement. |
| `items[].date` | string Facultatif | Lorsque vous avez commencé à détenir l'actif : ISO 8601, ou YYYY-MM-DD pour midi, heure locale. La valeur par défaut est maintenant. |
| `items[].fee` | number Facultatif | Frais de transaction d'ouverture facultatifs dans la devise de l'actif. S'ajoute au coût de base initial et aux sorties de fonds. Nécessite average_cost. minimum = 0 |
| `items[].name` | string Facultatif | Nom facultatif à afficher à la place du nom du marché. maxLength = 100 |
| `items[].notes` | string Facultatif | Notes facultatives affichées dans WorthTrail. maxLength = 500 |
| `items[].tags` | object Facultatif | Étiquettes facultatives comme {"tag group": "tag"}, par nom ou identifiant de list_tags ; null efface un groupe et les groupes laissés de côté conservent leur étiquette. Un groupe ou un tag qui n'existe pas encore est créé d'abord avec save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "add_market_assets",
  "arguments": {
    "items": [
      {
        "result_id": "yahooFinance-ETN",
        "quantity": 5,
        "average_cost": 80
      }
    ]
  }
}
````

## `close_position`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise la clôture complète d’une position, avec règlement optionnel sur un compte espèces. La date de clôture doit être postérieure aux opérations existantes.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `asset_id` | string Obligatoire | Une position ouverte (pas d'espèces ni de dépôt à terme), à partir du list_positions. |
| `cash_account_id` | string Facultatif | Compte espèces facultatif dans la même devise que celle qui reçoit le produit. |
| `date` | string Facultatif | Date et heure de l’opération : ISO 8601 (heure locale sans décalage) ou YYYY-MM-DD pour midi ce jour-là. Par défaut maintenant. Ne peut pas être dans le futur. |
| `fee` | number Facultatif | Frais de transaction facultatifs pour la clôture de la position, dans la devise de cette position. minimum = 0 |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `price` | number Facultatif | Prix unitaire ; par défaut, le prix actuel. minimum = 0 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "close_position",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 130
  }
}
````

## `delete_asset`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise la suppression définitive d’une position, d’un compte espèces ou d’un dépôt à terme ainsi que de son historique.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `asset_id` | string Obligatoire | À partir du list_positions. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise la suppression d’un prix manuel identifié par son actif et son identifiant d’enregistrement.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `asset_id` | string Obligatoire | L'actif valorisé manuellement. |
| `record_id` | string Obligatoire | À partir du list_asset_prices. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "delete_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "record_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `delete_tag_group`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise la suppression d’un groupe et le retrait de ses étiquettes sur toutes les positions et passifs. Opération irréversible.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `group_id` | string Obligatoire | À partir du list_tags. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie l’historique des prix et les identifiants d’un actif valorisé manuellement.

Champs renvoyés (le cas échéant) · `asset` · `currency` · `current_price` · `prices`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `asset_id` | string Obligatoire | Un actif valorisé manuellement, à partir de list_positions. |

### Exemple d’appel · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Lecture · activer Accès des agents et déverrouiller l’app

Liste les positions clôturées et dépôts à terme réglés avec date de clôture et résultat réalisé disponible.

Champs renvoyés (le cas échéant) · `positions` · `next_offset`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `end_date` | string Facultatif | Fermé au plus tard ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Facultatif | La valeur par défaut est 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Facultatif | Lignes à sauter, pour la page suivante. La valeur par défaut est 0. minimum = 0 |
| `start_date` | string Facultatif | Fermé à partir de ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemple d’appel · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie l’historique paginé des actifs et passifs supprimés et des écritures associées.

Champs renvoyés (le cas échéant) · `records` · `next_offset`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `limit` | integer Facultatif | La valeur par défaut est 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Facultatif | Lignes à sauter, pour la page suivante. La valeur par défaut est 0. minimum = 0 |

### Exemple d’appel · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie les groupes d’étiquettes, noms d’étiquettes et identifiants pour classer par compte ou autre critère.

Champs renvoyés (le cas échéant) · `groups`

Aucun paramètre d’entrée.

### Exemple d’appel · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise l’enregistrement d’un prix unitaire manuel à une date donnée. La valorisation la plus récente peut définir le cours actuel.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `asset_id` | string Obligatoire | Un actif valorisé manuellement, à partir de list_positions. |
| `price` | number Obligatoire | Valeur par unité dans la devise de l'actif. exclusiveMinimum = 0 |
| `date` | string Facultatif | Le jour, YYYY-MM-DD. La valeur par défaut est aujourd'hui ; ne peut pas être dans le futur ou avant l’ajout de l’actif. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 205000
  }
}
````

## `save_tag_group`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise la création ou la modification d’un groupe d’étiquettes et de l’ordre de ses étiquettes.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `name` | string Obligatoire | Nom du groupe, tel que Compte ou Risque. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Obligatoire | Les tags du groupe, dans l'ordre. maxItems = 50 / minItems = 1 |
| `group_id` | string Facultatif | Groupe facultatif à modifier, à partir du list_tags. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "save_tag_group",
  "arguments": {
    "name": "Broker",
    "tags": [
      "Broker A",
      "Broker B"
    ]
  }
}
````

## `search_assets`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie les instruments financiers correspondants et leurs identifiants de résultat. La source et la devise affinent la recherche.

Champs renvoyés (le cas échéant) · `results`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `query` | string Obligatoire | Un symbole ou un nom, tel que AAPL, D ou 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Facultatif | Filtre de devise facultatif pour les résultats de recherche. |
| `source` | string Facultatif | Filtre de source de données facultatif pour rechercher uniquement cette source. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Exemple d’appel · tools/call

````
{
  "name": "search_assets",
  "arguments": {
    "query": "AAPL",
    "currency": "USD"
  }
}
````

## `update_asset`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise la modification du nom, des étiquettes, de la note ou de la date d’ajout d’une position.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `asset_id` | string Obligatoire | À partir du list_positions. |
| `added_date` | string Facultatif | Lorsque vous avez commencé à détenir l'actif (début du solde d'un compte espèces), ISO 8601 ou YYYY-MM-DD (midi, heure locale). Il peut se déplacer plus tôt, ou plus tard seulement jusqu'à sa première transaction ou entrée en espèces. Le déplacer ne déplace pas la transaction qui a ouvert la position ; changez cela avec update_transaction. |
| `name` | string Facultatif | Nouveau nom. Pour un actif de marché, une chaîne vide renvoie au nom du marché. maxLength = 100 |
| `notes` | string Facultatif | Notes facultatives affichées dans WorthTrail. maxLength = 500 |
| `tags` | object Facultatif | Étiquettes facultatives comme {"tag group": "tag"}, par nom ou identifiant de list_tags ; null efface un groupe et les groupes laissés de côté conservent leur étiquette. Un groupe ou un tag qui n'existe pas encore est créé d'abord avec save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "update_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "name": "Broker A holding"
  }
}
````

## `update_closing_record`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise la modification d’une position clôturée avec recalcul de la plus-value réalisée et du mouvement espèces lié.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `asset_id` | string Obligatoire | Une position fermée, à partir du list_closed_positions. |
| `date` | string Facultatif | Date et heure de l’opération : ISO 8601 (heure locale sans décalage) ou YYYY-MM-DD pour midi ce jour-là. Par défaut maintenant. Ne peut pas être dans le futur. |
| `fee` | number | null Facultatif | Frais de transaction de clôture mis à jour dans la devise de la position ; passez null pour effacer. S'applique uniquement lorsqu'une transaction de clôture existe. minimum = 0 |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `price` | number Facultatif | Prix de clôture mis à jour par unité dans la devise de la position. minimum = 0 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Guides associés

- [Référence des outils MCP WorthTrail](https://worthtrail.app/fr/mcp/tools/)
- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Historique des versions](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
