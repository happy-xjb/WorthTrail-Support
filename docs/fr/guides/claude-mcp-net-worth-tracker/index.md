[HTML](https://worthtrail.app/fr/guides/claude-mcp-net-worth-tracker/)

# Consulter son portefeuille et saisir une opération avec Claude Code

Utilisez Claude Code sur l'ordinateur pouvant atteindre WorthTrail. Commencez par une lecture telle que « Quel est le total de mon actif et de mon passif ? » Activez l'enregistrement lorsque vous souhaitez que Claude rédige et applique les écritures du grand livre.

## Se connecter depuis le terminal

- Sur Mac, ouvrez Accès des agents. Le iPhone ou le iPad, démarrez la session, autorisez l'accès au réseau local et restez sur l'écran Accès des agents sur un réseau Wi-Fi de confiance ou un point d'accès personnel.
- Sur l'ordinateur, utilisez l'URL et le jeton affichés par WorthTrail. Pour le port Mac par défaut, la commande ci-dessous enregistre un serveur limité à l'utilisateur. Remplacez l'URL affichée du téléphone par une session LAN.
- Dans Claude Code ouvrez `/mcp` pour inspecter la connexion. Demandez `get_net_worth` et `list_positions` avant d'activer les écritures.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## De la première lecture à une entrée confirmée

Essayez « Lequel de mes fonds a un coût enregistré ? » Activez ensuite Autoriser les agents à enregistrer des modifications et demandez « Prévisualisez un achat de 12 unités supplémentaires dans cette participation à 8.50 dans sa propre devise. » Vérifiez la position d'investissement, la date d'exécution, le prix et le compte de trésorerie. Après approbation, Claude envoie les mêmes arguments avec le code. Demandez la liste des transactions de la position d’investissement pour vérifier le résultat.

## Claude Connecteurs bureau et distant

La commande du terminal configure Claude Code. Les connecteurs personnalisés à distance d'Anthropic se connectent depuis son cloud, y compris lorsqu'ils sont ajoutés dans le chat de bureau. Un point de terminaison HTTP local sur un appareil nécessite un environnement d'exécution client avec une route locale. Vérifiez quelle surface Claude exécute la connexion au serveur avant d'utiliser une recette de configuration. [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp) · [Exigences du connecteur anthropique](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Questions fréquemment posées

### Mon téléphone affiche une adresse mais Claude ne parvient pas à se connecter. Que dois-je vérifier ?

Utilisez l'adresse LAN et le port affichés, gardez l'écran ouvert et utilisez le jeton actuel. Sur un ordinateur, 127.0.0.1 pointe vers l'ordinateur lui-même.

Les lots de transactions natifs sont arrivés sur Mac en 1.4.64. Les sessions LAN iPhone et iPad sont arrivées en 1.4.65. Règles vérifiées par rapport à 1.4.69.

## Guides associés

- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Saisir en lot les opérations d’un relevé de courtier](https://worthtrail.app/fr/guides/bulk-investment-transactions/)
- [Enregistrer des opérations sur actions et fonds avec Codex](https://worthtrail.app/fr/guides/codex-investment-tracking/)
- [Opérations sur titres et mouvements d’espèces](https://worthtrail.app/fr/mcp/tools/transactions/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
