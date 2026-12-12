[HTML](https://worthtrail.app/fr/guides/codex-investment-tracking/)

# Enregistrer des opérations sur actions et fonds avec Codex

Un client Codex local peut lire WorthTrail via Streamable HTTP et préparer vos écritures de transactions. Utilisez un ordinateur ayant accès au point de terminaison loopback du Mac ou à la session réseau local active de votre iPhone ou iPad.

## Configurer Codex sur votre ordinateur

- Ouvrez Accès des agents dans WorthTrail. Copiez le point de terminaison et placez le jeton dans la variable d’environnement `WORTHTRAIL_MCP_TOKEN` accessible à votre processus Codex.
- Ajoutez le bloc suivant à votre configuration utilisateur Codex (`~/.codex/config.toml`). Pour un iPhone ou un iPad, remplacez localhost par l’adresse affichée sur l’appareil. Conservez vos identifiants uniquement sur votre ordinateur.
- Ouvrez une session Codex locale et vérifiez `codex mcp list`. Demandez-lui de lister vos positions et leurs devises avant d’enregistrer quoi que ce soit.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Prévisualiser un rachat de fonds

Demandez : « Associe ce relevé à mon fonds chez Courtier B. Prévisualise le rachat de 50 parts à 1,20, frais de 0,50, dans la devise du fonds. » Codex transmet l’identifiant correspondant à `record_sell`. Vérifiez la date d’exécution et les parts restantes. Si l’enregistrement est activé, approuvez l’aperçu puis demandez à Codex de vérifier la ligne enregistrée.

Pour un fichier de relevé local, n’accordez au client l’accès qu’au fichier concerné et demandez d’abord un brouillon des lignes ambiguës avant tout appel en écriture. [Configuration MCP de Codex](https://developers.openai.com/codex/mcp/).

## Questions fréquentes

### Connecter Codex lui donne-t-il le droit de passer des ordres ?

Il peut consulter votre journal WorthTrail et, si l’enregistrement est activé, le mettre à jour. Le service ne détient aucun identifiant de courtage.

### Pourquoi un appel de confirmation a-t-il expiré ?

Vérifiez la session active et le jeton en cours. Demandez un nouvel aperçu, contrôlez de nouveau les lignes puis renvoyez le nouveau code avec des paramètres identiques.

Les lots d’opérations natifs sont arrivés sur Mac en 1.4.64, et les sessions réseau local sur iPhone et iPad en 1.4.65. Règles vérifiées pour 1.4.69.

## Guides associés

- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Enregistrer vos achats et ventes d’actions et de fonds avec un assistant IA](https://worthtrail.app/fr/guides/ai-investment-tracker/)
- [Enregistrer un relevé d’opérations historiques en un seul lot vérifié](https://worthtrail.app/fr/guides/bulk-investment-transactions/)
- [Opérations d’investissement et comptes espèces](https://worthtrail.app/fr/mcp/tools/transactions/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
