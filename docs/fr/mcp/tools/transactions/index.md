[HTML](https://worthtrail.app/fr/mcp/tools/transactions/)

# Opérations sur titres et mouvements d’espèces

Opérations sur titres et mouvements d’espèces – autorisations, paramètres, résultats et exemples d’appel. Vérifié pour la version v1.4.69. Consultez les [règles relatives aux autorisations, aux réponses, aux erreurs et aux nouvelles tentatives](https://worthtrail.app/fr/mcp/tools/#protocol).

## Outils de cette page

- [`correct_holding`](https://worthtrail.app/fr/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/fr/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/fr/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/fr/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/fr/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/fr/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/fr/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/fr/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/fr/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/fr/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/fr/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/fr/mcp/tools/transactions/#update_transaction)

## `correct_holding`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : une correction datée de la quantité réelle détenue ou de son coût déclaré par le courtier.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- |
| `asset_id` | string Obligatoire | Une exploitation, à partir de list_positions. |
| `average_cost` | number Facultatif | Coût moyen par unité dans la devise de l'actif. minimum = 0 |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `diluted_cost` | number Facultatif | Coût unitaire dilué dans la devise du bien, au lieu de average_cost. minimum = 0 |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `quantity` | number Facultatif | Nombre total de parts effectivement détenues à la date indiquée. En cas d'omission, la quantité reste inchangée et seul le coût est corrigé. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "correct_holding",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 20,
    "average_cost": 125
  }
}
````

## `delete_transaction`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : suppression d'un enregistrement de participation, de trésorerie ou de passif éligible et recalcul de son solde. Cette suppression est irréversible.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obligatoire | À partir du list_transactions ou du list_liability_transactions. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient une chronologie paginée à l’échelle du portefeuille filtrée par date, détention, responsabilité, catégorie ou type.

Champs de résultat (le cas échéant) · `records` · `next_offset`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- |
| `asset_id` | string Facultatif | Uniquement les enregistrements impliquant cet actif, ouverts ou fermés. |
| `category` | string Facultatif |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Facultatif | Au plus tard ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Facultatif |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Facultatif | Uniquement les enregistrements impliquant cette responsabilité. |
| `limit` | integer Facultatif | La valeur par défaut est 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Facultatif | Lignes à sauter, pour la page suivante. La valeur par défaut est 0. minimum = 0 |
| `start_date` | string Facultatif | À compter de ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemple d’appel · tools/call

````
{
  "name": "list_history",
  "arguments": {
    "start_date": "2026-06-01",
    "end_date": "2026-06-30"
  }
}
````

## `list_transactions`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient des transactions et des corrections pour un avoir ou des entrées pour un compte de trésorerie, y compris les identifiants des enregistrements.

Champs de résultat (le cas échéant) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoire | Un compte de dépôt ou d'espèces ouvert ou fermé, à partir du list_positions ou du list_closed_positions. |
| `limit` | integer Facultatif | La valeur par défaut est 50. maximum = 500 / minimum = 1 |

### Exemple d’appel · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Écriture · autoriser la saisie et confirmer l’aperçu

Vérifie les transactions 1–100 dans l'ordre fourni. Le résultat contient un aperçu pour chaque ligne, soit validation_failed. Le lot entier utilise une seule confirmation et produit une entrée dans le journal des modifications de l'agent.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- |
| `items` | array[object] Obligatoire | Liste des transactions par ordre d'exécution. Chaque ligne nécessite type (cash_change, cash_interest, cash_fee, cash_transfer, buy ou sell) et les paramètres de l'outil individuel correspondant. Omettez confirmation à l’intérieur de chaque ligne. maxItems = 100 / minItems = 1 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_batch_transactions",
  "arguments": {
    "items": [
      {
        "type": "buy",
        "asset_id": "00000000-0000-4000-8000-000000000001",
        "quantity": 5,
        "price": 80,
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "date": "2026-06-02"
      },
      {
        "type": "cash_fee",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 2,
        "date": "2026-06-03"
      },
      {
        "type": "cash_interest",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 4,
        "date": "2026-06-04"
      }
    ]
  }
}
````

## `record_buy`

Écriture · autoriser la saisie et confirmer l’aperçu

Affiche un aperçu d'un achat d'actions ou d'une souscription confirmée à des parts de fonds dans une position existante. Précisez le prix d'exécution lors de l'enregistrement des frais ou du règlement via un compte espèces dans la même devise.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoire | La holding, à partir du list_positions. |
| `quantity` | number Obligatoire | Unités échangées. exclusiveMinimum = 0 |
| `cash_account_id` | string Facultatif | Compte espèces facultatif dans la même devise qui paie un achat ou reçoit une vente. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `fee` | number Facultatif | Frais de transaction optionnels (commission/taxe) dans la devise de la position d'investissement. Ajoute au coût d'achat et aux sorties de fonds ; soustrait de la vente le gain réalisé et le produit en espèces. Nécessite un prix. minimum = 0 |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `price` | number Facultatif | Prix optionnel par part dans la devise de la position d'investissement. Sans cela, la situation d’investissement change, mais pas son coût moyen, et une vente n’enregistre aucun gain réalisé. Obligatoire avec cash_account_id. minimum = 0 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_buy",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 10,
    "price": 125,
    "fee": 1,
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "date": "2026-06-02T10:30:00-04:00"
  }
}
````

## `record_cash_change`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : un dépôt ou un retrait en espèces dans la devise du compte. Utilisez un montant signé.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoire | Montant signé dans la devise du compte. |
| `cash_account_id` | string Obligatoire | Identifiant du compte espèces. Utilisez list_positions et sélectionnez un enregistrement avec kind = cash. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_cash_change",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 500
  }
}
````

## `record_cash_fee`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : une dépense d'investissement autonome déduite de la trésorerie. Fournissez un montant de frais positif.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoire | Montant des frais positif dans la devise du compte. exclusiveMinimum = 0 |
| `cash_account_id` | string Obligatoire | ID du compte sur lequel les frais sont déduits. Utilisez list_positions et sélectionnez un enregistrement avec kind = cash. |
| `asset_id` | string Facultatif | La détention facultative concerne ces frais (par exemple, des frais de garde ADR). |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_cash_fee",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 2
  }
}
````

## `record_cash_interest`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : des intérêts positifs crédités à la trésorerie et inclus dans les revenus de placement.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoire | Montant des intérêts positifs dans la devise du compte. exclusiveMinimum = 0 |
| `cash_account_id` | string Obligatoire | Identifiant du compte crédité des intérêts. Utilisez list_positions et sélectionnez un enregistrement avec kind = cash. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_cash_interest",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 4
  }
}
````

## `record_cash_transfer`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : transfert d'argent lié ou FX jambes et commission. La destination de ravitaillement continue pour FX.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoire | Montant sortant du compte source dans la devise source. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Obligatoire | Le compte où l'argent sort. |
| `to_cash_account_id` | string Obligatoire | Le compte sur lequel l’argent arrive. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `fee` | number Facultatif | Virement optionnel ou FX commission payée dans la devise du compte à frais. Compte comme une dépense d’investissement et s’annule atomiquement avec le transfert. minimum = 0 |
| `fee_account` | string Facultatif | Le compte a facturé les frais. Pour la conversion de devises, la valeur par défaut est destination. Pour les virements dans la même devise, la valeur par défaut est source. source · destination |
| `fee_cash_account_id` | string Facultatif | Compte espèces tiers facultatif payant les frais (par exemple, USD commission sur un échange HKD→CNY). Remplace fee_account. |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `received_amount` | number Facultatif | Montant arrivant sur le compte de destination dans sa devise. Requis pour les échanges entre devises ; omettre (ou faire correspondre le montant) pour les transferts dans la même devise. exclusiveMinimum = 0 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_cash_transfer",
  "arguments": {
    "from_cash_account_id": "00000000-0000-4000-8000-000000000002",
    "to_cash_account_id": "00000000-0000-4000-8000-000000000003",
    "amount": 100,
    "received_amount": 720
  }
}
````

## `record_corporate_action`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer l'évolution suivante : un fractionnement, un reverse split ou une émission bonus sur une participation éligible en utilisant la date ex et le ratio.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoire | Une holding cotée, à partir du list_positions. |
| `denominator` | integer Obligatoire | Nombre d'actions avant l'OST : 1 pour un fractionnement de 3 pour 1, 5 pour un regroupement de 1 pour 5, ou 10 pour 2 actions gratuites pour 10 détenues. Doit différer de numerator. minimum = 1 |
| `ex_date` | string Obligatoire | La date ex-date (YYYY-MM-DD) à laquelle l'émission du partage ou du bonus prend effet. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Obligatoire | Actions post-action (par exemple 3 pour un partage de 3 pour 1, 1 pour un partage inversé de 1 pour 5, 12 pour un bonus de 10 pour 2). minimum = 1 |
| `kind` | string Facultatif | Type d’opération sur titres facultatif. La valeur par défaut est split si numerator > denominator, sinon reverse_split. split · reverse_split · bonus_issue |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_corporate_action",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "ex_date": "2026-06-02",
    "numerator": 3,
    "denominator": 1
  }
}
````

## `record_sell`

Écriture · autoriser la saisie et confirmer l’aperçu

Affiche un aperçu d'une vente d'actions ou d'un rachat de parts de fonds. La quantité ne peut excéder les unités détenues. Si vous précisez le prix d'exécution et que le coût est connu, l'outil calcule le gain ou la perte réalisé.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoire | La holding, à partir du list_positions. |
| `quantity` | number Obligatoire | Unités échangées. exclusiveMinimum = 0 |
| `cash_account_id` | string Facultatif | Compte espèces facultatif dans la même devise qui paie un achat ou reçoit une vente. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `fee` | number Facultatif | Frais de transaction optionnels (commission/taxe) dans la devise de la position d'investissement. Ajoute au coût d'achat et aux sorties de fonds ; soustrait de la vente le gain réalisé et le produit en espèces. Nécessite un prix. minimum = 0 |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `price` | number Facultatif | Prix optionnel par part dans la devise de la position d'investissement. Sans cela, la situation d’investissement change, mais pas son coût moyen, et une vente n’enregistre aucun gain réalisé. Obligatoire avec cash_account_id. minimum = 0 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_sell",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 3,
    "price": 130,
    "fee": 1
  }
}
````

## `record_unit_yield`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : les revenus perçus sous forme d'unités de détention supplémentaires.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoire | Une exploitation, à partir de list_positions. |
| `quantity` | number Obligatoire | Unités reçues. exclusiveMinimum = 0 |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_unit_yield",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 0.5
  }
}
````

## `update_cash_transaction`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : modification d'une entrée de trésorerie prise en charge ou d'un transfert FX lié. Les champs valides dépendent de leur type.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obligatoire | Un identifiant d'entrée de fonds de list_transactions. |
| `amount` | number Facultatif | Nouveau montant dans la devise de l'entrée. Pour manualAdjustment, utilisez un montant signé. Pour openingBalance, utilisez zéro ou un montant positif. Les virements et échanges de devises nécessitent un montant positif. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `fee` | number | null Facultatif | Pour les virements ou FX échanges uniquement : nouveau montant des frais dans la devise du compte de frais ; null ou 0 supprime les frais attachés. minimum = 0 |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `received_amount` | number Facultatif | Pour les échanges cross-devises FX uniquement : nouveau montant reçu dans la devise de destination. exclusiveMinimum = 0 |
| `sent_amount` | number Facultatif | Pour les échanges cross-devises FX uniquement : nouveau montant envoyé dans la devise source. exclusiveMinimum = 0 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "update_cash_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "amount": 480
  }
}
````

## `update_transaction`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : modification d'une transaction, maintien d'une correction ou rendement unitaire. Les champs modifiables dépendent du type d'enregistrement.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obligatoire | Une correction d'achat, de vente ou de détention, à partir du list_transactions. |
| `action` | string Facultatif | En cas d'omission, la direction commerciale existante est conservée. Omettez ce champ pour une correction de position. buy · sell |
| `average_cost` | number | null Facultatif | Le coût moyen par unité d'une correction de détention ; null laisse à déterminer au prix du marché. Uniquement pour une correction de position d'investissement. minimum = 0 |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `fee` | number | null Facultatif | Frais de transaction dans la devise de l'actif ; null ou 0 l'efface. Par défaut, les frais actuels. Pas pour une correction de la position d’investissement. minimum = 0 |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `price` | number | null Facultatif | Prix unitaire dans la devise de l'actif ; null l'efface. La valeur par défaut est le prix actuel. Pas pour une correction de la position d’investissement. minimum = 0 |
| `quantity` | number Facultatif | Les unités d'une transaction (au-dessus de zéro) ou la position d'investissement définie par une correction. La valeur par défaut est celle actuelle. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "update_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "quantity": 4,
    "price": 120
  }
}
````

## Guides associés

- [Référence des outils MCP](https://worthtrail.app/fr/mcp/tools/)
- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Historique des versions du portefeuille et de MCP](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
