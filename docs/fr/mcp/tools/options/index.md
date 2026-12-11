[HTML](https://worthtrail.app/fr/mcp/tools/options/)

# Contrats d’options et règlement

Contrats d’options et règlement – autorisations, paramètres, résultats et exemples d’appel. Vérifié pour la version v1.4.69. Consultez les [règles relatives aux autorisations, aux réponses, aux erreurs et aux nouvelles tentatives](https://worthtrail.app/fr/mcp/tools/#protocol).

## Outils de cette page

- [`add_option_position`](https://worthtrail.app/fr/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/fr/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/fr/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/fr/mcp/tools/options/#search_option_chain)

## `add_option_position`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : une position longue ou courte à partir d'un résultat de recherche ou de conditions contractuelles fournies. La réponse contient asset_id.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- |
| `premium` | number Obligatoire | Prime d'exécution par action dans la devise du contrat. minimum = 0 |
| `quantity` | integer Obligatoire | Nombre entier de contrats non nul. Positif = long (acheter pour ouvrir), négatif = court (vendre pour ouvrir). |
| `cash_account_id` | string Facultatif | Compte espèces facultatif dans la même devise. Paies longues (quantité × prime × multiplicateur + frais) ; short reçoit (|qté| × prime × multiplicateur − frais). |
| `currency` | string Facultatif | Code ISO de la devise du contrat lors de la saisie manuelle. La valeur par défaut est USD. |
| `current_price` | number Facultatif | Prime d'option actuelle facultative par action pour les contrats saisis manuellement ou rétrospectivement. Par défaut, l'outil utilise la valeur de premium. minimum = 0 |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `expiration` | string Facultatif | Date d'expiration YYYY-MM-DD (obligatoire lorsque result_id est omis). Les dates passées sont autorisées pour le remplissage historique. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Facultatif | Commission/frais d'ouverture optionnels dans la devise du contrat. minimum = 0 |
| `multiplier` | number Facultatif | Multiplicateur de contrat (actions par contrat) lors de la saisie manuelle. La valeur par défaut est 100. exclusiveMinimum = 0 |
| `name` | string Facultatif | Remplacement facultatif du nom d’affichage. maxLength = 100 |
| `notes` | string Facultatif | Notes facultatives affichées dans WorthTrail. maxLength = 500 |
| `result_id` | string Facultatif | À partir de search_option_chain pour les contrats en direct suivis du marché. Omettre lors de la saisie manuelle des champs du contrat. |
| `side` | string Facultatif | Utilisez call pour une option d'achat ou put pour une option de vente. Obligatoire si vous omettez result_id. call · put |
| `strike` | number Facultatif | Prix d'exercice par action (obligatoire lorsque result_id est omis). exclusiveMinimum = 0 |
| `tags` | object Facultatif | Balises facultatives comme {"tag group": "tag"}, par nom ou identifiant de list_tags ; null efface un groupe et les groupes laissés de côté conservent leur étiquette. Un groupe ou un tag qui n'existe pas encore est créé d'abord avec save_tag_group. additionalProperties = {"type": ["string", "null"]} |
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

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : cession ou exercice, livraison sous-jacente et règlement en espèces optionnel. Faites correspondre la direction du sous-jacent et du contrat.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoire | La position d'option ouverte, à partir du list_positions. |
| `adjust_stock_cost_by_premium` | boolean Facultatif | Lors de l'achat d'actions, incluez la prime nette de l'option dans la base de coût de l'action (convention IBKR) et fixez le P&L réalisé de l'option à 0. La valeur par défaut est true. |
| `cash_account_id` | string Facultatif | Compte de trésorerie facultatif dans la même devise qui paie les actions acquises ou reçoit le produit de la vente. |
| `create_manual_underlying` | boolean Facultatif | Réglez sur true pour créer un stock d'actions valorisé manuellement (pas de source de données de marché) lors de l'achat d'actions sans underlying_asset_id ou underlying_result_id. La valeur par défaut est false. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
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

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : clôture d'une option expirée sans valeur, éventuellement moyennant des frais.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoire | La position d'option ouverte, à partir du list_positions. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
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

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient les expirations d'options et les contrats correspondants pour un sous-jacent, avec les ID des résultats de recherche.

Champs de résultat (le cas échéant) · `underlying` · `expirations` · `contracts`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- |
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

- [Référence des outils MCP](https://worthtrail.app/fr/mcp/tools/)
- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Historique des versions du portefeuille et de MCP](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
