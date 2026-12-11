[HTML](https://worthtrail.app/fr/mcp/tools/access/)

# Modifications de l’agent et sauvegardes

Modifications de l’agent et sauvegardes – autorisations, paramètres, résultats et exemples d’appel. Vérifié pour la version v1.4.69. Consultez les [règles relatives aux autorisations, aux réponses, aux erreurs et aux nouvelles tentatives](https://worthtrail.app/fr/mcp/tools/#protocol).

## Outils de cette page

- [`get_backup_status`](https://worthtrail.app/fr/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/fr/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/fr/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/fr/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient iCloud la disponibilité, les horodatages de sauvegarde et l'état des modifications locales pour l'action de sauvegarde explicite.

Champs de résultat (le cas échéant) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Cet outil ne prend aucun paramètre d'entrée.

### Exemple d’appel · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lecture · activer l’accès des agents et déverrouiller l’app

La réponse contient les modifications récentes des agents locaux et leur éligibilité à annuler.

Champs de résultat (le cas échéant) · `changes`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- |
| `limit` | integer Facultatif | La valeur par défaut est 20. maximum = 200 / minimum = 1 |

### Exemple d’appel · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : annuler une modification éligible. L'annulation elle-même ne crée pas de nouvelle entrée de journal réversible.

Champs de résultat (le cas échéant) · `status` · `preview`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- |
| `change_id` | string Obligatoire | À partir du list_agent_changes. |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Écriture · autoriser la saisie et confirmer l’aperçu

Cet outil affiche un aperçu avant d'enregistrer la modification suivante : soumettre une sauvegarde à la base de données privée iCloud. Une sauvegarde cloud plus récente peut empêcher le téléchargement.

Champs de résultat (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, défauts et contraintes |
| --- | --- | --- | --- | --- |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Guides associés

- [Référence des outils MCP](https://worthtrail.app/fr/mcp/tools/)
- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Historique des versions du portefeuille et de MCP](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
