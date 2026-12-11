[HTML](https://worthtrail.app/fr/guides/codex-investment-tracking/)

# Enregistrer des opérations sur actions et fonds avec Codex

Un client local Codex peut lire WorthTrail sur Streamable HTTP et préparer les entrées de transaction. Utilisez un ordinateur ayant accès au point de terminaison de bouclage Mac ou à la session de réseau privé active du iPhone ou du iPad.

## Configurez Codex sur votre ordinateur

- Ouvrez Accès des agents dans WorthTrail. Copiez le point de terminaison et placez son jeton dans la variable d'environnement `WORTHTRAIL_MCP_TOKEN` disponible pour votre processus Codex.
- Ajoutez ce qui suit à votre configuration utilisateur Codex (`~/.codex/config.toml`). Pour un iPhone ou iPad, utilisez son adresse affichée au lieu de localhost. Conservez les informations d'identification sur votre ordinateur.
- Ouvrez une session Codex locale et cochez `codex mcp list`. Demandez-lui de lister les positions et leurs devises avant d'enregistrer quoi que ce soit.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## Prévisualiser un rachat de fonds

Demandez « Faites correspondre ce relevé à mon fonds sous le courtier B. Prévisualisez le rachat de 50 parts à 1.20, frais 0.50, dans la devise du fonds. Codex fournit l'ID correspondant à `record_sell`. Vérifiez la date d'exécution et les unités restantes. Avec l'enregistrement activé, approuvez l'aperçu et demandez à Codex de vérifier la ligne stockée.

Pour un fichier de relevé local, accordez à l’application client l’accès uniquement au fichier concerné. Demandez un brouillon de lignes ambiguës avant d'envoyer des appels d'écriture. [Codex MCP configuration](https://developers.openai.com/codex/mcp/).

## Questions fréquemment posées

### La connexion Codex lui donne-t-elle une autorité commerciale ?

Il peut interroger et, avec l'enregistrement activé, mettre à jour votre grand livre WorthTrail. Le service ne détient aucune information d'identification en matière de courtage.

### Pourquoi un appel confirmé a-t-il expiré ?

Vérifiez la session et le jeton en cours. Demandez un nouvel aperçu, examinez à nouveau les lignes et envoyez le nouveau code avec des arguments inchangés.

Les lots de transactions natifs sont arrivés sur Mac en 1.4.64. Les sessions LAN iPhone et iPad sont arrivées en 1.4.65. Règles vérifiées par rapport à 1.4.69.

## Guides associés

- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Enregistrer des opérations sur actions et fonds avec un assistant IA](https://worthtrail.app/fr/guides/ai-investment-tracker/)
- [Saisir en lot les opérations d’un relevé de courtier](https://worthtrail.app/fr/guides/bulk-investment-transactions/)
- [Opérations sur titres et mouvements d’espèces](https://worthtrail.app/fr/mcp/tools/transactions/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-12
