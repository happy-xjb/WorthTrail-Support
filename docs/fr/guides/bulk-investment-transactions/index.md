[HTML](https://worthtrail.app/fr/guides/bulk-investment-transactions/)

# Saisir en lot les opérations d’un relevé de courtier

Un assistant peut lire une déclaration que vous partagez, préparer des lignes et appeler l'outil de traitement par lots natif de WorthTrail. Une approbation couvre 1–100 lignes. Utilisez les importateurs de captures d'écran CSV et sur l'appareil lorsque vous disposez d'une liste des fonds actuels.

## Choisissez le bon point de départ

Un avoir CSV ou une capture d'écran vous donne les positions, les quantités et les coûts à un moment donné. Utilisez Importation groupée pour mapper les colonnes ou examiner les fonds reconnus localement. Une confirmation de transaction ou un relevé de courtier indique que des transactions ont été exécutées avec des dates et des mouvements de trésorerie. Donnez ce fichier à une application client qui peut le lire et demandez un tableau daté. WorthTrail MCP accepte les objets de transaction. Il n'a pas d'argument de téléchargement de fichier de déclaration.

## Reconstruire le grand livre par ordre de date

- Commencez par les avoirs d’ouverture et les liquidités réellement détenues avant la première rangée. Faites correspondre les devises et les balises de compte. Vérifiez l'historique existant pour les lignes déjà saisies. Un aperçu des avoirs actuels et les mêmes achats historiques comptabiliseraient deux fois les unités.
- Demandez à l'application client de trier par heure de négociation et d'afficher les unités, le prix d'exécution, les frais, la devise et le compte de règlement. Gardez les lignes non reconnues de côté. Omettez une ligne de commission distincte si les mêmes frais sont déjà appliqués à une transaction.
- Envoyez jusqu'à 100 lignes à `record_batch_transactions`. Il comprend `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` et `cash_transfer`. Les dividendes utilisent des outils de dividendes ou de rapprochement distincts.
- Comparez l'aperçu au relevé, approuvez l'ensemble du lot et vérifiez les avoirs et la trésorerie de clôture. Plus de 100 lignes nécessitent plusieurs approbations. Utilisez des lots successifs plus petits si une ligne dépend d'une modification antérieure qui n'a pas encore été enregistrée.

## Exemple travaillé

Un relevé répertorie un achat de cinq unités ETF à 80 $, des frais de garde distincts de 2 $ et 4 $ d'intérêts en espèces. Sur un compte de dépôt et de trésorerie existant, ceux-ci deviennent un achat réglé pour 400 $, des frais en espèces et des intérêts en espèces. La variation de trésorerie attendue est de −$398. L'application client soumet les lignes dans l'ordre que vous avez coché.

## Erreurs et tentatives sécurisées

Un aperçu rejeté identifie les index de lignes et ne renvoie aucun code. Corrigez les lignes et prévisualisez à nouveau. En cas d'erreur de validation, le gestionnaire de lots restaure l'état précédent du portefeuille. Un lot accepté possède un ID de modification à annuler. Un délai d'attente peut masquer une validation réussie. Vérifiez les modifications apportées aux agents et l'historique des transactions avant de soumettre à nouveau. Cet outil n'a pas de clé générale en double ni de garantie de durabilité en cas de crash sur des lots distincts.

## Questions fréquemment posées

### Puis-je accéder à des transactions datant de plusieurs années ?

Oui, dans le respect des règles de date du grand livre. Une transaction ne peut pas précéder la date d’ouverture de la position d’investissement. Reconstituez la position d'ouverture, vérifiez les dates et rapprochez chaque période de relevé avant de continuer.

### Une confirmation couvre-t-elle l’intégralité du dossier ?

Il couvre exactement un lot soumis avec les mêmes arguments. Un fichier peut nécessiter plusieurs lots ou autres outils, chacun avec son propre aperçu.

Les lots de transactions natifs sont arrivés sur Mac en 1.4.64. Les sessions LAN iPhone et iPad sont arrivées en 1.4.65. Règles vérifiées par rapport à 1.4.69.

## Guides associés

- [Enregistrer des opérations sur actions et fonds avec un assistant IA](https://worthtrail.app/fr/guides/ai-investment-tracker/)
- [Opérations sur titres et mouvements d’espèces](https://worthtrail.app/fr/mcp/tools/transactions/)
- [Dividendes et rapprochement des relevés](https://worthtrail.app/fr/mcp/tools/income/)
- [Consulter son portefeuille et saisir une opération avec Claude Code](https://worthtrail.app/fr/guides/claude-mcp-net-worth-tracker/)
- [Enregistrer des opérations sur actions et fonds avec Codex](https://worthtrail.app/fr/guides/codex-investment-tracking/)
- [Historique des versions du portefeuille et de MCP](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
