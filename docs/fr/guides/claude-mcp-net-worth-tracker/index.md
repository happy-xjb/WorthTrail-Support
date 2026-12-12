[HTML](https://worthtrail.app/fr/guides/claude-mcp-net-worth-tracker/)

# Utiliser Claude Code pour consulter votre portefeuille et enregistrer une opération

Exécutez Claude Code sur le Mac qui héberge WorthTrail, ou sur un PC Windows ou Mac connecté au même Wi-Fi de confiance ou Partage de connexion que votre iPhone ou iPad. Gardez WorthTrail au premier plan pendant la session mobile. Commencez par une requête en lecture telle que « Quel est le total de mes actifs et de mes dettes ? », puis activez l’enregistrement lorsque vous souhaitez que Claude Code prépare et applique des écritures.

## Se connecter depuis le terminal

- Sur Mac, ouvrez Accès des agents. Sur iPhone ou iPad, démarrez la session, autorisez l’accès au réseau local et restez sur l’écran Accès des agents sur un Wi-Fi de confiance ou un Partage de connexion.
- Sur l’ordinateur, utilisez l’URL et le jeton affichés par WorthTrail. Pour le port par défaut du Mac, la commande ci-dessous enregistre un serveur au niveau utilisateur. Remplacez l’URL par celle affichée sur l’iPhone ou l’iPad pour une session sur le réseau local.
- Dans Claude Code, ouvrez `/mcp` pour vérifier la connexion. Appelez d’abord `get_net_worth` et `list_positions` avant d’activer l’écriture.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## De la première lecture à une écriture confirmée

Essayez d’abord : « Lesquels de mes fonds ont un prix de revient enregistré ? » Activez ensuite « Autoriser les agents à enregistrer des modifications » et demandez : « Affiche l’aperçu d’un achat de 12 parts supplémentaires sur cette position à 8,50 dans sa devise. » Vérifiez la position, la date d’exécution, le cours et le compte espèces. Après votre accord, Claude renvoie les mêmes paramètres accompagnés du code. Demandez enfin la liste des transactions de la position pour contrôler le résultat.

## Claude Desktop et connecteurs distants

La commande de terminal configure Claude Code. Les connecteurs personnalisés distants d’Anthropic se connectent depuis son cloud, y compris lorsqu’ils sont ajoutés dans le chat Desktop. Un point de terminaison HTTP local sur votre appareil nécessite un environnement client disposant d’une route locale. Vérifiez donc quelle interface Claude établit la connexion serveur avant d’appliquer une procédure de configuration. [Documentation MCP de Claude Code](https://code.claude.com/docs/en/mcp) · [Prérequis des connecteurs Anthropic](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Questions fréquentes

### Mon téléphone affiche une adresse, mais Claude ne parvient pas à se connecter. Que vérifier ?

Utilisez exactement l’adresse réseau local et le port affichés, gardez l’écran ouvert et vérifiez que le jeton est bien celui de la session en cours. Sur un ordinateur, 127.0.0.1 désigne toujours l’ordinateur lui-même.

Les lots d’opérations natifs sont arrivés sur Mac en 1.4.64, et les sessions réseau local sur iPhone et iPad en 1.4.65. Règles vérifiées pour 1.4.69.

## Guides associés

- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Enregistrer un relevé d’opérations historiques en un seul lot vérifié](https://worthtrail.app/fr/guides/bulk-investment-transactions/)
- [Enregistrer des opérations sur actions et fonds avec Codex](https://worthtrail.app/fr/guides/codex-investment-tracking/)
- [Opérations d’investissement et comptes espèces](https://worthtrail.app/fr/mcp/tools/transactions/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
