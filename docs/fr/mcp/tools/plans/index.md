[HTML](https://worthtrail.app/fr/mcp/tools/plans/)

# Dettes, dépôts à terme et plans périodiques

Dettes, dépôts à terme et plans périodiques – autorisations, paramètres, résultats et exemples d’appel. Vérifié pour la version v1.4.69. Consultez les [règles relatives aux autorisations, aux réponses, aux erreurs et aux nouvelles tentatives](https://worthtrail.app/fr/mcp/tools/#protocol).

## Outils de cette page

- [`add_liability`](https://worthtrail.app/fr/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/fr/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/fr/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/fr/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/fr/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/fr/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/fr/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/fr/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/fr/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/fr/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/fr/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/fr/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/fr/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/fr/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/fr/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/fr/mcp/tools/plans/#update_liability)

## `add_liability`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : création d'un passif à son solde d'ouverture et dans sa devise.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- |
| `balance` | number Obligatoire | Montant dû (0 est autorisé pour une carte de crédit ou une marge de crédit remboursée). minimum = 0 |
| `currency` | string Obligatoire | Code de devise ISO. |
| `name` | string Obligatoire | Nom de la responsabilité. maxLength = 100 / minLength = 1 |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `notes` | string Facultatif | Notes facultatives affichées dans WorthTrail. maxLength = 500 |
| `tags` | object Facultatif | Balises facultatives comme {"tag group": "tag"}, par nom ou identifiant de list_tags ; null efface un groupe et les groupes laissés de côté conservent leur étiquette. Un groupe ou un tag qui n'existe pas encore est créé d'abord avec save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "add_liability",
  "arguments": {
    "name": "Loan",
    "currency": "USD",
    "balance": 10000
  }
}
````

## `delete_liability`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : suppression définitive d'un passif, de son historique de transactions et du plan de remboursement automatique.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Obligatoire | À partir du list_liabilities. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient le solde du passif et les enregistrements des remboursements, des augmentations et des corrections.

Champs de résultat (le cas échéant) · `liability` · `balance` · `state` · `transactions`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- |
| `liability_id` | string Obligatoire | À partir du list_liabilities. |
| `limit` | integer Facultatif | La valeur par défaut est 50. maximum = 500 / minimum = 1 |

### Exemple d’appel · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient des occurrences paginées de plans d'investissement et de remboursement.

Champs de résultat (le cas échéant) · `runs` · `next_offset`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- |
| `end_date` | string Facultatif | À payer au plus tard ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Facultatif | La valeur par défaut est 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Facultatif | Lignes à sauter, pour la page suivante. La valeur par défaut est 0. minimum = 0 |
| `plan_id` | string Facultatif | Seuls les exécutions de ce plan, à partir de list_recurring_plans. |
| `plan_kind` | string Facultatif |  investment · repayment |
| `start_date` | string Facultatif | À payer à compter de ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemple d’appel · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient des plans d'investissement et de remboursement, incluant éventuellement des plans terminés.

Champs de résultat (le cas échéant) · `plans`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `include_ended` | boolean Facultatif | Énumérez également les plans terminés. La valeur par défaut est false. |

### Exemple d’appel · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient des événements paginés du cycle de vie du dépôt, notamment les intérêts et le règlement.

Champs de résultat (le cas échéant) · `events` · `next_offset`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- |
| `asset_id` | string Facultatif | Uniquement les événements de ce dépôt. |
| `limit` | integer Facultatif | La valeur par défaut est 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Facultatif | Lignes à sauter, pour la page suivante. La valeur par défaut est 0. minimum = 0 |

### Exemple d’appel · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient les dépôts à terme, le principal, les taux, les échéances et les détails de règlement.

Champs de résultat (le cas échéant) · `term_deposits`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- |
| `include_closed` | boolean Facultatif | Répertoriez également les dépôts arrivés à échéance, retirés et renouvelés. La valeur par défaut est false. |

### Exemple d’appel · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : l'ouverture d'un dépôt à terme. Fournissez une durée ou une date d’échéance et un taux annuel fractionnaire.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- |
| `annual_rate` | number Obligatoire | Taux annuel nominal en fraction : 0.0215 est 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Obligatoire | Code de devise ISO. |
| `name` | string Obligatoire | Nom du produit. maxLength = 100 / minLength = 1 |
| `principal` | number Obligatoire |  exclusiveMinimum = 0 |
| `at_maturity` | string Facultatif | La valeur par défaut est confirm_manually : WorthTrail demande à l'utilisateur de confirmer le montant. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Facultatif | Compte espèces facultatif d’où provient le capital. |
| `institution` | string Facultatif | Banque ou fournisseur facultatif. maxLength = 100 |
| `interest_destination` | string Facultatif | Choisissez où le paiement des intérêts est crédité. Pour cash_account, précisez payout_cash_account_id. La valeur par défaut est add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Facultatif | La valeur par défaut est at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Facultatif |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Facultatif | Notes facultatives affichées dans WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Facultatif | Compte espèces qui reçoit les intérêts et le paiement à l'échéance. |
| `start_date` | string Facultatif | YYYY-MM-DD ; par défaut, c'est aujourd'hui. Cela ne peut pas être dans le futur. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Facultatif | Balises facultatives comme {"tag group": "tag"}, par nom ou identifiant de list_tags ; null efface un groupe et les groupes laissés de côté conservent leur étiquette. Un groupe ou un tag qui n'existe pas encore est créé d'abord avec save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Facultatif |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Facultatif |  maximum = 600 / minimum = 1 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "open_term_deposit",
  "arguments": {
    "name": "Six-month deposit",
    "currency": "USD",
    "principal": 1000,
    "annual_rate": 0.02,
    "term_months": 6
  }
}
````

## `record_liability_increase`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : augmenter un passif existant d'un montant positif.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoire | Montant ajouté à la dette. exclusiveMinimum = 0 |
| `liability_id` | string Obligatoire | Un passif actif, à partir du list_liabilities. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_liability_increase",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 250
  }
}
````

## `record_liability_repayment`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : un remboursement et un approvisionnement optionnel à partir d'un compte espèces.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obligatoire | Montant remboursé ; pas plus que ce qui est dû. exclusiveMinimum = 0 |
| `liability_id` | string Obligatoire | Un passif actif, à partir du list_liabilities. |
| `cash_account_id` | string Facultatif | Compte espèces facultatif d’où provient le remboursement. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_liability_repayment",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200
  }
}
````

## `save_investment_plan`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : un plan d'investissement nouveau ou mis à jour. Les nouveaux plans nécessitent la position d'investissement et un montant ou une quantité.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Facultatif | Argent par achat, ou unités avec fixed_quantity. Requis pour un nouveau plan. exclusiveMinimum = 0 |
| `amount_mode` | string Facultatif | Investissez un montant fixe (par défaut) ou achetez un nombre fixe d’unités. fixed_amount · fixed_quantity |
| `asset_id` | string Facultatif | La position pour acheter, à partir du list_positions. Requis pour un nouveau plan. |
| `cash_account_id` | string Facultatif | Compte espèces facultatif dans la même devise que celle qui paie ; null le supprime lors de l'édition. |
| `day_of_month` | integer Facultatif | Pour le mois ; un mois plus court utilise son dernier jour. La valeur par défaut est le jour de la date de début. maximum = 31 / minimum = 1 |
| `end_date` | string | null Facultatif | Dernier jour facultatif, YYYY-MM-DD ; null le supprime lors de l'édition. |
| `fixed_price` | number Facultatif | Achetez à ce prix à chaque fois au lieu du prix du marché. Obligatoire pour les actifs valorisés manuellement. exclusiveMinimum = 0 |
| `frequency` | string Facultatif | Requis pour un nouveau plan. daily · weekly · biweekly · monthly |
| `plan_id` | string Facultatif | Plan optionnel à modifier, à partir du list_recurring_plans. |
| `start_date` | string Facultatif | Premier jour, YYYY-MM-DD ; aujourd'hui ou plus tard. La valeur par défaut est aujourd'hui pour un nouveau plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Facultatif | Heure locale HH:mm. La valeur par défaut est 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Facultatif | 1 est dimanche… 7 est samedi, hebdomadaire et bihebdomadaire. La valeur par défaut est le jour de la semaine de la date de début. maximum = 7 / minimum = 1 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "save_investment_plan",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "amount": 100,
    "frequency": "monthly"
  }
}
````

## `save_repayment_plan`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : un plan de remboursement nouveau ou mis à jour. Les nouveaux régimes nécessitent un passif et un montant.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `allows_negative_cash` | boolean Facultatif | Continuez à payer lorsque le compte de trésorerie descend en dessous de zéro. La valeur par défaut est false. |
| `amount` | number Facultatif | Montant remboursé à chaque fois. Requis pour un nouveau plan. exclusiveMinimum = 0 |
| `cash_account_id` | string Facultatif | Compte espèces facultatif dans la même devise que celle qui paie ; null le supprime lors de l'édition. |
| `day_of_month` | integer Facultatif | Pour le mois ; un mois plus court utilise son dernier jour. La valeur par défaut est le jour de la date de début. maximum = 31 / minimum = 1 |
| `end_date` | string | null Facultatif | Dernier jour facultatif, YYYY-MM-DD ; null le supprime lors de l'édition. |
| `frequency` | string Facultatif | Requis pour un nouveau plan. daily · weekly · biweekly · monthly |
| `liability_id` | string Facultatif | À partir du list_liabilities. Requis pour un nouveau plan. |
| `plan_id` | string Facultatif | Plan optionnel à modifier, à partir du list_recurring_plans. |
| `start_date` | string Facultatif | Premier jour, YYYY-MM-DD ; aujourd'hui ou plus tard. La valeur par défaut est aujourd'hui pour un nouveau plan. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Facultatif | Heure locale HH:mm. La valeur par défaut est 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Facultatif | 1 est dimanche… 7 est samedi, hebdomadaire et bihebdomadaire. La valeur par défaut est le jour de la semaine de la date de début. maximum = 7 / minimum = 1 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "save_repayment_plan",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200,
    "frequency": "monthly"
  }
}
````

## `set_liability_balance`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : une correction du solde réellement dû.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `balance` | number Obligatoire | Le montant dû à cette date. minimum = 0 |
| `liability_id` | string Obligatoire | À partir du list_liabilities. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "set_liability_balance",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "balance": 8500
  }
}
````

## `set_plan_state`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : pause, reprise ou fin d'un plan récurrent.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `plan_id` | string Obligatoire | À partir du list_recurring_plans. |
| `state` | string Obligatoire |  paused · active · ended |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "set_plan_state",
  "arguments": {
    "plan_id": "00000000-0000-4000-8000-000000000007",
    "state": "paused"
  }
}
````

## `settle_term_deposit`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : échéance ou retrait anticipé. Pour un retrait partiel, précisez le montant du capital à retirer.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoire | Le dépôt est de asset_id, à partir de list_term_deposits. |
| `kind` | string Obligatoire |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Facultatif | Compte espèces optionnel dans la même devise que celle qui reçoit l'argent. |
| `date` | string Facultatif | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `fee` | number Facultatif |  minimum = 0 |
| `interest` | number Facultatif | Montant des intérêts payés lors du règlement du dépôt à terme. minimum = 0 |
| `note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `penalty` | number Facultatif | Pénalité de retrait anticipé, le cas échéant. minimum = 0 |
| `principal` | number Facultatif | Capital souscrit ; par défaut, c'est tout cela. Requis pour partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "settle_term_deposit",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "kind": "partial_withdrawal",
    "principal": 100
  }
}
````

## `update_liability`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : modification du nom d'un passif, de la date de début, des notes ou des balises.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Obligatoire | À partir du list_liabilities. |
| `name` | string Facultatif | Nouveau nom. maxLength = 100 / minLength = 1 |
| `notes` | string Facultatif | Notes facultatives affichées dans WorthTrail. maxLength = 500 |
| `start_date` | string Facultatif | Heure de début du solde d'ouverture : ISO 8601 (heure locale sans décalage), ou YYYY-MM-DD pour midi. Omettre pour conserver le début actuel. Ne peut pas être plus tard que maintenant, la première entrée ultérieure ou tout plan de remboursement automatique démarre. |
| `tags` | object Facultatif | Balises facultatives comme {"tag group": "tag"}, par nom ou identifiant de list_tags ; null efface un groupe et les groupes laissés de côté conservent leur étiquette. Un groupe ou un tag qui n'existe pas encore est créé d'abord avec save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Guides associés

- [Référence des outils MCP](https://worthtrail.app/fr/mcp/tools/)
- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Historique des versions du portefeuille et de MCP](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
