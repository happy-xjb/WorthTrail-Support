[HTML](https://worthtrail.app/fr/mcp/tools/options/)

# Contrats d’options et règlement

Contrats d’options et règlement : autorisations, paramètres, résultats et exemples d’appels. Vérifié pour v1.4.69. Consultez les [règles communes d’autorisation, de réponse, d’erreur et de réessai](https://worthtrail.app/fr/mcp/tools/#protocol).

## Outils sur cette page

- [`add_option_position`](https://worthtrail.app/fr/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/fr/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/fr/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/fr/mcp/tools/options/#search_option_chain)

## `add_option_position`

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise une position d’option acheteuse ou vendeuse depuis un résultat de recherche ou des caractéristiques saisies manuellement. Renvoie asset_id.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `premium` | number Obligatoire | Prime d'exécution par action dans la devise du contrat. minimum = 0 |
| `quantity` | integer Obligatoire | Nombre entier de contrats non nul. Positif = long (acheter pour ouvrir), négatif = court (vendre pour ouvrir). |
| `cash_account_id` | string Facultatif | Compte espèces facultatif dans la même devise. Paies longues (quantité × prime × multiplicateur + frais) ; short reçoit (|qté| × prime × multiplicateur − frais). |
| `currency` | string Facultatif | Code ISO de la devise du contrat lors de la saisie manuelle. La valeur par défaut est USD. |
| `current_price` | number Facultatif | Prime d'option actuelle facultative par action pour les contrats saisis manuellement ou rétrospectivement. Par défaut, l'outil utilise la valeur de premium. minimum = 0 |
| `date` | string Facultatif | Date et heure de l’opération : ISO 8601 (heure locale sans décalage) ou YYYY-MM-DD pour midi ce jour-là. Par défaut maintenant. Ne peut pas être dans le futur. |
| `expiration` | string Facultatif | Date d'expiration YYYY-MM-DD (obligatoire lorsque result_id est omis). Les dates passées sont autorisées pour le remplissage historique. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Facultatif | Commission/frais d'ouverture optionnels dans la devise du contrat. minimum = 0 |
| `multiplier` | number Facultatif | Multiplicateur de contrat (actions par contrat) lors de la saisie manuelle. La valeur par défaut est 100. exclusiveMinimum = 0 |
| `name` | string Facultatif | Remplacement facultatif du nom d’affichage. maxLength = 100 |
| `notes` | string Facultatif | Notes facultatives affichées dans WorthTrail. maxLength = 500 |
| `result_id` | string Facultatif | À partir de search_option_chain pour les contrats en direct suivis du marché. Omettre lors de la saisie manuelle des champs du contrat. |
| `side` | string Facultatif | Utilisez call pour une option d'achat ou put pour une option de vente. Obligatoire si vous omettez result_id. call · put |
| `strike` | number Facultatif | Prix d'exercice par action (obligatoire lorsque result_id est omis). exclusiveMinimum = 0 |
| `tags` | object Facultatif | Étiquettes facultatives comme {"tag group": "tag"}, par nom ou identifiant de list_tags ; null efface un groupe et les groupes laissés de côté conservent leur étiquette. Un groupe ou un tag qui n'existe pas encore est créé d'abord avec save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Facultatif | Symbole sous-jacent (obligatoire lorsque result_id est omis), par ex. DMLA. maxLength = 30 / minLength = 1 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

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

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise une assignation ou un exercice, la livraison du sous-jacent et le règlement espèces optionnel. Respectez le sous-jacent et le sens du contrat.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `asset_id` | string Obligatoire | La position d'option ouverte, à partir du list_positions. |
| `adjust_stock_cost_by_premium` | boolean Facultatif | Lors de l’achat d’actions, intégrer la prime nette de l’option dans le prix de revient de l’action (convention IBKR) et fixer le gain/perte réalisé de l’option à 0. Par défaut : true. |
| `cash_account_id` | string Facultatif | Compte espèces facultatif dans la même devise qui paie les actions acquises ou reçoit le produit de la vente. |
| `create_manual_underlying` | boolean Facultatif | Réglez sur true pour créer un stock d'actions valorisé manuellement (pas de source de données de marché) lors de l'achat d'actions sans underlying_asset_id ou underlying_result_id. La valeur par défaut est false. |
| `date` | string Facultatif | Date et heure de l’opération : ISO 8601 (heure locale sans décalage) ou YYYY-MM-DD pour midi ce jour-là. Par défaut maintenant. Ne peut pas être dans le futur. |
| `kind` | string Facultatif | La valeur par défaut est assignment pour les positions courtes sur options et exercise pour les positions longues sur options. assignment · exercise |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `stock_fee` | number Facultatif | Commission facultative sur la partie livraison du stock. minimum = 0 |
| `underlying_asset_id` | string Facultatif | Détention ouverte existante de l'action sous-jacente pour ajouter ou vendre des actions. Obligatoire lors de la vente d'actions ; lors de l'achat d'actions, transmettez l'un des underlying_asset_id, underlying_result_id ou create_manual_underlying : true. |
| `underlying_result_id` | string Facultatif | À partir de search_assets, utilisé lors de l'achat d'actions, il crée une nouvelle position boursière suivie par le marché (échange exact et source de données). |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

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

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise la clôture sans valeur d’une option expirée, avec frais optionnels.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `asset_id` | string Obligatoire | La position d'option ouverte, à partir du list_positions. |
| `date` | string Facultatif | Date et heure de l’opération : ISO 8601 (heure locale sans décalage) ou YYYY-MM-DD pour midi ce jour-là. Par défaut maintenant. Ne peut pas être dans le futur. |
| `fee` | number Facultatif | Frais d’expiration/règlement facultatifs dans la devise du contrat. minimum = 0 |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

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

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie les dates d’expiration et contrats d’options correspondants pour un sous-jacent, avec leurs identifiants de résultat.

Champs renvoyés (le cas échéant) · `underlying` · `expirations` · `contracts`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `underlying` | string Obligatoire | Symbole boursier sous-jacent, tel que AMD, KO, META ou AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Facultatif | Date d'expiration facultative (YYYY-MM-DD). Omettez de répertorier les expirations disponibles et la chaîne la plus proche. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Facultatif | Filtre de prix d’exercice maximum en option. minimum = 0 |
| `min_strike` | number Facultatif | Filtre de prix d'exercice minimum en option. minimum = 0 |
| `side` | string Facultatif | Pour filtrer les contrats d'options, utilisez call ou put. call · put |
| `source` | string Facultatif | Source de données optionnelle. La valeur par défaut est yahooFinance. yahooFinance · webull |

### Exemple d’appel · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## Guides associés

- [Référence des outils MCP WorthTrail](https://worthtrail.app/fr/mcp/tools/)
- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Historique des versions](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
