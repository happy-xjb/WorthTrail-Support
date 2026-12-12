[HTML](https://worthtrail.app/fr/mcp/)

Model Context Protocol · iPhone, iPad & Mac · Réseau local uniquement

# Consulter son patrimoine et enregistrer ses opérations

Avec votre autorisation, l’assistant peut inscrire des achats et ventes d’actions ou de parts de fonds. Vérifiez le détail de 1 à 100 opérations avant de valider le lot. Votre client IA se charge de lire les relevés. WorthTrail sur iPhone, iPad et Mac intègre un serveur local MCP (Model Context Protocol) en Streamable HTTP. Connectez Claude Code Codex ou tout client MCP compatible — en local sur Mac, ou depuis un PC Windows ou un Mac vers WorthTrail sur iPhone/iPad via votre Wi-Fi privé ou partage de connexion.
[Télécharger WorthTrail](https://apps.apple.com/app/id6777620163) [Lire la FAQ](https://worthtrail.app/fr/faq/)

## Qu'est-ce qui va où ?

L'application client interprète vos mots et, si elle prend en charge le format, extrait les lignes des captures d'écran ou des fichiers. MCP reçoit des numéros structurés, des dates et des identifiants de détention. Mac accepte les connexions en boucle. Un ordinateur à proximité peut atteindre iPhone ou iPad (1.4.65+) sur un réseau Wi-Fi de confiance ou un point d'accès personnel lorsque l'écran Accès des agents est ouvert. Claude Code et local Codex prennent en charge HTTP avec un jeton Bearer. Les connecteurs distants Claude hébergés dans le cloud ne peuvent pas atteindre directement ce point de terminaison privé.

Le grand livre est stocké sur votre appareil avec une synchronisation privée iCloud en option. Votre client peut transmettre les résultats à son fournisseur de modèles. Le plan gratuit comprend MCP pour un maximum de dix actifs, comptes espèces et passifs combinés. Nécessite iOS/iPadOS 17+ ou macOS 14+. [Parcourir la référence de l'outil](https://worthtrail.app/fr/mcp/tools/).

## De la confirmation de transaction à l'enregistrement de la transaction

- Achat d'actions : "Le 2 juin, j'ai acheté 10 actions supplémentaires à 125 $ avec une commission de 1 $." Utilisez `list_positions` pour faire correspondre la position d'investissement et tout compte de règlement dans la même devise, puis `record_buy`.
- Négociation de fonds : « Souscrivez pour 800 parts à NAV 1.25 » et « Rachetez 300 parts à NAV 1.30 ». Fournissez les unités, les dates, les frais et la devise confirmés. Pour un existant détenant ces cartes à `record_buy` et `record_sell`.
- Plusieurs transactions ou un ancien relevé : demandez à un client compétent d'extraire un tableau daté des exécutions et des mouvements de trésorerie. Comparez avec les entrées existantes, triez par heure d'échange et envoyez les lignes prises en charge à `record_batch_transactions`.
- Lisez l'aperçu. Après votre approbation, l'application client renouvelle le même appel avec le code à usage unique. Vérifiez le grand livre avec `list_history`, le coût et les gains avec `get_cost_basis`, et le total de l'actif et la valeur nette avec `get_net_worth`.

## Spécifications de connexion

| Propriété | Valeur |
| --- | --- |
| Transport | Streamable HTTP — Mac : boucle locale `127.0.0.1` ; iPhone / iPad : session réseau local (Wi-Fi privé ou partage de connexion uniquement) |
| Point de terminaison | Mac : `http://127.0.0.1:47821/mcp` · iPhone / iPad : `http://<ip-locale>:47821/mcp` (port configurable, 1024–65535) |
| Authentification | `Authorization: Bearer <token>` (stocké dans le trousseau Apple ; réinitialisable à tout moment) |
| Disponibilité | Mac : actif tant que WorthTrail est ouvert et « Accès des agents » activé · iPhone / iPad : session active au premier plan (arrêt automatique en arrière-plan ou au verrouillage) |
| Tarif | Inclus dans la version gratuite (aucun paywall sur MCP ; la limite de 10 éléments s’applique aux nouveaux actifs) |

## Comment se connecter

Ouvrez WorthTrail → Réglages → Accès des agents sur Mac, iPhone ou iPad, activez l’accès et copiez le prompt de configuration (ou partagez-le vers votre ordinateur). Sur Mac, utilisez `http://127.0.0.1:47821/mcp` ; pour iPhone/iPad, remplacez `127.0.0.1` par l’IP locale affichée dans Réglages (sous Windows : `%USERPROFILE%\.claude.json` ou `%USERPROFILE%\.codex\config.toml`). Pour Codex, placez le jeton dans la variable d’environnement `WORTHTRAIL_MCP_TOKEN`.

### Claude Desktop

Installez Node.js afin que Claude Desktop puisse exécuter `npx`. Ajoutez l'entrée `worthtrail` dans `mcpServers` du fichier `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) ou `%APPDATA%\Claude\claude_desktop_config.json` (Windows), puis redémarrez Claude Desktop. Cet exemple utilise le pont local tiers `mcp-remote`. Le connecteur cloud personnalisé ne peut pas joindre cette adresse locale.

````
{
  "mcpServers": {
    "worthtrail": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote@0.18.1",
        "http://127.0.0.1:47821/mcp",
        "--transport",
        "http-only",
        "--allow-http",
        "--header",
        "Authorization:Bearer YOUR_KEYCHAIN_TOKEN"
      ]
    }
  }
}
````

### Claude Code

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp \
  --header "Authorization: Bearer YOUR_KEYCHAIN_TOKEN"
````

### Codex

`~/.codex/config.toml` · `%USERPROFILE%\.codex\config.toml`

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
http_headers = { Authorization = "Bearer YOUR_KEYCHAIN_TOKEN" }
````

## Ce que les agents IA peuvent consulter et faire

### Outils de lecture (actifs dès l’activation)

- Patrimoine net actuel, total des actifs, dettes, prix de revient et variation du jour (`get_net_worth`)
- Positions ouvertes par catégorie ou devise : actions, ETF, crypto, options, dépôts et actifs personnalisés (`list_positions`, `list_liabilities`)
- Instantanés historiques et détail quotidien des positions (`get_snapshots`, `get_snapshot_detail`)
- Performances sur période, courbes de rendement pondéré par les capitaux et gains quotidiens par actif (`get_performance`, `get_daily_earnings`)
- Dividendes, plans programmés, historique des transactions et projections FIRE

### Outils d’écriture (interrupteur séparé)

- Désactivés par défaut — activer la lecture n’active jamais l’écriture automatiquement.
- Confirmation en deux étapes : le premier appel renvoie un aperçu lisible et un code temporaire. La modification n’est appliquée qu’après votre validation via un second appel portant ce code.
- Permet d’enregistrer opérations, ajustements de position, actifs, dettes, plans et annulations — avec journal intégré dans Réglages.
- `record_batch_transactions` · 1–100. [Référence des outils MCP](https://worthtrail.app/fr/mcp/tools/transactions/#record_batch_transactions).

## Exemples de questions à poser

- « Quel est mon patrimoine net actuel en EUR et quelle a été son évolution ce mois-ci ? »
- « Quelles positions ont le plus contribué à mes gains ou pertes sur les 90 derniers jours ? »
- « Quel montant annuel de dividendes et d’intérêts de dépôts à terme vais-je percevoir, et quelle part de mes dépenses FIRE couvre-t-il ? »
- « Prépare un aperçu pour l’ajout de 10 actions AAPL à 225 $ aujourd’hui et attends ma confirmation avant d’enregistrer. »

## Modèle de sécurité

Quatre garde-fous
| Désactivé par défaut | Activez l'accès Agent dans WorthTrail avant qu'un client puisse se connecter. |
| Jeton Bearer dans le Trousseau | Le client doit envoyer le jeton affiché dans WorthTrail. Vous pouvez le réinitialiser dans les réglages. |
| Lecture seule par défaut | Autorisez l'enregistrement séparément avant que le client puisse proposer des modifications. |
| Aperçu et code de confirmation | Vérifiez la modification proposée. Après votre validation, le client renvoie la même requête avec le code à usage unique. |

- Frontière réseau locale : sur Mac, écoute strictement sur `127.0.0.1`. Sur iPhone et iPad, n’accepte que les adresses privées du réseau local avec filtrage strict `Host`/`Origin` et s’arrête automatiquement en arrière-plan ou au verrouillage (à utiliser uniquement sur un Wi-Fi privé ou partage de connexion de confiance).
- Respect du verrouillage : toute requête est bloquée lorsque WorthTrail est verrouillé.
- Protection contre l’injection de prompt : les outils indiquent explicitement aux agents de traiter noms, symboles, étiquettes et notes comme des données pures, jamais comme des instructions.
- Révocation instantanée : coupez l’interrupteur, changez le port ou réinitialisez le jeton du Trousseau pour déconnecter immédiatement tous les clients.

## Guides associés

- [Référence des outils MCP WorthTrail](https://worthtrail.app/fr/mcp/tools/)
- [Enregistrer vos achats et ventes d’actions et de fonds avec un assistant IA](https://worthtrail.app/fr/guides/ai-investment-tracker/)
- [Enregistrer un relevé d’opérations historiques en un seul lot vérifié](https://worthtrail.app/fr/guides/bulk-investment-transactions/)
- [Utiliser Claude Code pour consulter votre portefeuille et enregistrer une opération](https://worthtrail.app/fr/guides/claude-mcp-net-worth-tracker/)
- [Enregistrer des opérations sur actions et fonds avec Codex](https://worthtrail.app/fr/guides/codex-investment-tracking/)
- [Politique de confidentialité](https://worthtrail.app/fr/privacy/)
- [Historique des versions](https://worthtrail.app/fr/changelog/)
- [Modèle de sécurité](https://worthtrail.app/fr/mcp/#security)

Mis à jour le 2026-12-12
