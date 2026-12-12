[HTML](https://worthtrail.app/fr/mcp/tools/access/)

# Journal des modifications et sauvegardes

Journal des modifications et sauvegardes : autorisations, paramètres, résultats et exemples d’appels. Vérifié pour v1.4.69. Consultez les [règles communes d’autorisation, de réponse, d’erreur et de réessai](https://worthtrail.app/fr/mcp/tools/#protocol).

## Outils sur cette page

- [`get_backup_status`](https://worthtrail.app/fr/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/fr/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/fr/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/fr/mcp/tools/access/#upload_backup)

## `get_backup_status`

Lecture · activer Accès des agents et déverrouiller l’app

Renvoie la disponibilité d’iCloud, les horodatages de sauvegarde et l’état des modifications locales pour la sauvegarde manuelle.

Champs renvoyés (le cas échéant) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Aucun paramètre d’entrée.

### Exemple d’appel · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Lecture · activer Accès des agents et déverrouiller l’app

Liste les modifications locales récentes des agents et leur possibilité d’annulation.

Champs renvoyés (le cas échéant) · `changes`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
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

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise l’annulation d’une modification éligible. L’annulation ne crée pas de nouvelle entrée dans le journal.

Champs renvoyés (le cas échéant) · `status` · `preview`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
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

Écriture · autoriser l’enregistrement et confirmer l’aperçu

Prévisualise l’envoi d’une sauvegarde vers votre base iCloud privée. Une sauvegarde cloud plus récente peut bloquer l’envoi.

Champs renvoyés (le cas échéant) · `status` · `preview` · `change_id` · `can_undo`

| Paramètre | Type et caractère obligatoire | Signification, valeurs par défaut et contraintes |
| --- | --- | --- |
| `confirmation` | string Facultatif | Le code de l'aperçu de cet outil. Omettez-le pour obtenir l’aperçu. |

### Exemple d’appel · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Guides associés

- [Référence des outils MCP WorthTrail](https://worthtrail.app/fr/mcp/tools/)
- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Historique des versions](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
