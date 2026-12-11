[HTML](https://worthtrail.app/fr/mcp/tools/income/)

# Dividendes et rapprochement des relevés

Dividendes et rapprochement des relevés – autorisations, paramètres, résultats et exemples d’appel. Vérifié pour la version v1.4.69. Consultez les [règles relatives aux autorisations, aux réponses, aux erreurs et aux nouvelles tentatives](https://worthtrail.app/fr/mcp/tools/#protocol).

## Outils de cette page

- [`get_dividend_forecast`](https://worthtrail.app/fr/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/fr/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/fr/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/fr/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/fr/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/fr/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/fr/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/fr/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/fr/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/fr/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/fr/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/fr/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient les dividendes annoncés et estimés pour les douze prochains mois par mois, paiement et détention.

Champs de résultat (le cas échéant) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Cet outil ne prend aucun paramètre d'entrée.

### Exemple d’appel · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient les paramètres de comptabilisation des dividendes au niveau de la détention et par défaut.

Champs de résultat (le cas échéant) · `basis_tag_group` · `defaults` · `holdings`

Cet outil ne prend aucun paramètre d'entrée.

### Exemple d’appel · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient les quantités et les liquidités à la date limite du relevé ainsi que les différences par rapport aux attentes fournies.

Champs de résultat (le cas échéant) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- |
| `date` | string Obligatoire | Jour de clôture du relevé inclus. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Facultatif | Limitez les liquidités sur ce compte ; sans étiquette, inclure les titres réglés par son intermédiaire. |
| `expected_cash` | object Facultatif | ID de compte jusqu'au solde final prévu. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Facultatif | ID d'actif pour les unités de fin attendues. Les positions omises ne sont pas comparées. additionalProperties = {"type": "number"} |
| `limit` | integer Facultatif | La valeur par défaut est 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Facultatif | Lignes à sauter, pour la page suivante. La valeur par défaut est 0. minimum = 0 |
| `start_date` | string Facultatif | Premier jour de prise en charge des écritures comptables, inclus. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Facultatif | Étiquette de list_tags. |
| `time_zone` | string Facultatif | Fuseau horaire IANA, tel que America/New_York. La valeur par défaut est le fuseau horaire de reporting du portefeuille. |

### Exemple d’appel · tools/call

````
{
  "name": "get_reconciliation",
  "arguments": {
    "date": "2026-06-30",
    "time_zone": "America/New_York",
    "expected_cash": {
      "00000000-0000-4000-8000-000000000002": 500
    }
  }
}
````

## `list_dividend_events`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient les événements de dividendes du fournisseur et les montants par unité pour les avoirs.

Champs de résultat (le cas échéant) · `holdings`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Facultatif | Uniquement les événements de cet actif. |

### Exemple d’appel · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient des enregistrements de dividendes paginés par date ex-date, y compris les montants et l'état de comptabilisation.

Champs de résultat (le cas échéant) · `records` · `next_offset`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- |
| `asset_id` | string Facultatif | Uniquement les dividendes de cet actif. |
| `end_date` | string Facultatif | Ex-dividende au plus tard ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Facultatif | La valeur par défaut est 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Facultatif | Lignes à sauter, pour la page suivante. La valeur par défaut est 0. minimum = 0 |
| `start_date` | string Facultatif | Ex-dividende à compter de ce jour. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Facultatif |  pending · paid · ignored |

### Exemple d’appel · tools/call

````
{
  "name": "list_dividends",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 20
  }
}
````

## `record_reconciliation`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : les corrections d'instructions ensemble. Un batch_id stable permet une nouvelle tentative de correspondance. Le réutiliser avec différents arguments échoue.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `batch_id` | string Obligatoire | ID de déclaration ou de correction unique et stable. |
| `cash_entries` | array[object] Facultatif | — |
| `cash_entries[].amount` | number Obligatoire | — |
| `cash_entries[].date` | string Obligatoire | Quand cela s'est produit : ISO 8601 (heure locale s'il n'y a pas de décalage), ou YYYY-MM-DD pour midi ce jour-là. La valeur par défaut est maintenant. Cela ne peut pas être dans le futur. |
| `cash_entries[].cash_account_id` | string Facultatif | Compte caisse pour un nouvel ajustement. |
| `cash_entries[].cash_entry_id` | string Facultatif | Ajustement de trésorerie manuel existant à modifier. |
| `cash_entries[].note` | string Facultatif | Note facultative affichée en WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Facultatif | ID unique et stable pour un nouvel ajustement. |
| `date` | string Facultatif | Jour limite du relevé pour l’aperçu des liquidités. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Facultatif |  Arguments sur les dividendes en espèces à partir du update_dividend_record, sans confirmation ni du accept_provider_revision. |
| `dividends` | array[object] Facultatif | — |
| `dividends[].asset_id` | string Obligatoire | Holding ouvert ou fermé. |
| `dividends[].ex_dividend_date` | string Obligatoire | Date ex-dividende indiquée sur le relevé. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Obligatoire |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Obligatoire | Date de paiement indiquée sur le relevé. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Obligatoire | ID de dividende unique et stable. |
| `dividends[].withholding_amount` | number Obligatoire |  minimum = 0 |
| `dividends[].cash_account_id` | string Facultatif | Compte d'encaissement. Omettre pour le revenu seulement. |
| `dividends[].currency` | string Facultatif | Devise du dividende. Par défaut, la devise de la position est utilisée. |
| `dividends[].eligible_quantity` | number Facultatif |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Facultatif | Ajustements manuels existants pour le brut, les retenues et les frais, dans cet ordre. Omettez zéro jambe. |
| `dividends[].fees` | number Facultatif |  minimum = 0 |
| `dividends[].kind` | string Facultatif |  regular · special |
| `dividends[].record_id` | string Facultatif | Dossier de fournisseur existant à remplacer si nécessaire. |
| `expected_cash` | object Facultatif | ID du compte de trésorerie au solde final prévu. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Facultatif | Ignorez les enregistrements de fournisseur non modifiés dont le jour ex est postérieur à la clôture. S'applique à tous les fonds, sauf si tag_id est indiqué. |
| `tag_id` | string Facultatif | Limitez les actifs et les comptes concernés à cette balise à partir de list_tags. |
| `time_zone` | string Facultatif | Instruction IANA fuseau horaire, tel que America/New_York. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_reconciliation",
  "arguments": {
    "batch_id": "example-june-cash",
    "cash_entries": [
      {
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 5,
        "date": "2026-06-02",
        "reference": "example-cash-01"
      }
    ]
  }
}
````

## `record_statement_dividend`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : un relevé de dividende exact avec le montant brut, les retenues et les frais, remplaçant éventuellement un enregistrement de fournisseur correspondant.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoire | Holding ouvert ou fermé. |
| `ex_dividend_date` | string Obligatoire | Date ex-dividende indiquée sur le relevé. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Obligatoire |  exclusiveMinimum = 0 |
| `payment_date` | string Obligatoire | Date de paiement indiquée sur le relevé. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Obligatoire | ID de dividende unique et stable. |
| `withholding_amount` | number Obligatoire |  minimum = 0 |
| `cash_account_id` | string Facultatif | Compte d'encaissement. Omettre pour le revenu seulement. |
| `currency` | string Facultatif | Devise du dividende. Par défaut, la devise de la position est utilisée. |
| `eligible_quantity` | number Facultatif |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Facultatif | Ajustements manuels existants pour le brut, les retenues et les frais, dans cet ordre. Omettez zéro jambe. |
| `fees` | number Facultatif |  minimum = 0 |
| `kind` | string Facultatif |  regular · special |
| `record_id` | string Facultatif | Dossier de fournisseur existant à remplacer si nécessaire. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "record_statement_dividend",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "reference": "example-dividend-01",
    "ex_dividend_date": "2026-05-15",
    "payment_date": "2026-06-02",
    "gross_amount": 20,
    "withholding_amount": 3,
    "cash_account_id": "00000000-0000-4000-8000-000000000002"
  }
}
````

## `set_dividend_basis_tag_group`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : sélectionner le groupe de balises qui détermine les valeurs par défaut des dividendes.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tag_group_id` | string | null Obligatoire | De list_tags ; null pour aucun. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : ignorer ou restaurer un enregistrement de dividende.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- |
| `ignored` | boolean Obligatoire | — |
| `record_id` | string Obligatoire | À partir du list_dividends. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "set_dividend_ignored",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "ignored": true
  }
}
````

## `update_dividend_default`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : modification des paramètres de dividendes par défaut pour une balise ou des avoirs non balisés.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- |
| `default_id` | string Obligatoire | Utilisez un identifiant de balise du groupe qui détermine les paramètres de dividende, ou le littéral untagged. Voir get_dividend_settings. |
| `cash_accounts` | object Facultatif | Code devise → identifiant du compte de trésorerie dans cette devise, ou null pour l'effacer. Les devises laissées de côté conservent les leurs. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Facultatif |  cash · reinvested |
| `update_existing_records` | boolean Facultatif | Recalculez également les enregistrements existants au taux précédent. La valeur par défaut est false. |
| `withholding_rate` | number | null Facultatif | Taux de retenue à la source sous forme décimale. Utilisez null pour aucune retenue à la source. maximum = 1 / minimum = 0 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "update_dividend_default",
  "arguments": {
    "default_id": "untagged",
    "withholding_rate": 0.15
  }
}
````

## `update_dividend_record`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : modification des dates, de la comptabilisation ou des montants d'un dividende. Les relevés de compte acceptent également le montant brut exact, les retenues et les frais.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `record_id` | string Obligatoire | À partir du list_dividends. |
| `accept_provider_revision` | boolean Facultatif | Prenez plutôt les valeurs les plus récentes de la source de données ; ne passez rien d'autre. |
| `amount_per_unit` | number Facultatif | Dividende par part avant impôts, dans la devise de l'enregistrement. minimum = 0 |
| `cash_account_id` | string | null Facultatif | En espèces : le compte espèces sur lequel il est versé, dans la devise de l'enregistrement ; null l'enregistre uniquement comme revenu. Une réception différente du paramétrage de la position d'investissement s'applique uniquement à cet enregistrement. |
| `eligible_quantity` | number Facultatif | Parts admissibles le jour ex-dividende. minimum = 0 |
| `fees` | number Facultatif | Frais exacts sur un relevé de dividende. minimum = 0 |
| `gross_amount` | number Facultatif | Dividende brut total avant déductions, exactement comme indiqué sur le relevé de courtage. exclusiveMinimum = 0 |
| `payment_date` | string Facultatif | Le jour du paiement. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Facultatif |  cash · reinvested |
| `reinvested_quantity` | number | null Facultatif | Pour reinvested, précisez combien d’unités ont été achetées avec le dividende. Utilisez null pour calculer la quantité à partir du cours de clôture à la date de paiement. exclusiveMinimum = 0 |
| `withholding_amount` | number Facultatif | Montant exact de l'impôt retenu sur le dividende, tel qu'indiqué sur le relevé de courtage. minimum = 0 |
| `withholding_rate` | number Facultatif | Taux de retenue à la source sous forme décimale, par ex. 0.1 pour 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "update_dividend_record",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "payment_date": "2026-06-03"
  }
}
````

## `update_dividend_setting`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer le changement suivant : modification du traitement des dividendes ou retenue pour une position d'investissement.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obligatoire | Une holding avec dividendes, à partir de get_dividend_settings. |
| `cash_account_id` | string | null Facultatif | En espèces : le compte dans la devise de la position d'investissement ; null enregistre les dividendes uniquement comme revenu. |
| `receipt_method` | string Facultatif |  cash · reinvested |
| `update_existing_records` | boolean Facultatif | Recalculez également les enregistrements existants au taux précédent. La valeur par défaut est false (dividendes futurs uniquement). |
| `withholding_rate` | number | null Facultatif | Taux de retenue à la source sous forme décimale. Utilisez null pour aucune retenue à la source. maximum = 1 / minimum = 0 |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Guides associés

- [Référence des outils MCP](https://worthtrail.app/fr/mcp/tools/)
- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Historique des versions du portefeuille et de MCP](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
