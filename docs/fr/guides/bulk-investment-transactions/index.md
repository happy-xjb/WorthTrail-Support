[HTML](https://worthtrail.app/fr/guides/bulk-investment-transactions/)

# Enregistrer un relevé d’opérations historiques en un seul lot vérifié

Un assistant peut lire un relevé que vous lui partagez, préparer les lignes et appeler l’outil natif d’enregistrement par lots de WorthTrail. Une seule validation couvre de 1 à 100 lignes. Utilisez l’import CSV ou l’import par capture d’écran sur l’appareil lorsque vous partez simplement d’une liste de positions actuelles.

## Choisir le bon point de départ

Un fichier CSV ou une capture d’écran de portefeuille reflète vos positions, quantités et prix de revient à une date donnée. Utilisez l’Importation par lots pour associer les colonnes ou vérifier les positions reconnues localement. À l’inverse, un avis d’opéré ou un relevé de courtier contient des exécutions datées et des mouvements de trésorerie. Confiez ce fichier à un client capable de le lire et demandez-lui un tableau chronologique. WorthTrail MCP accepte des objets de transaction structurés et ne propose pas d’envoi direct de fichier de relevé.

## Reconstruire le journal dans l’ordre chronologique

- Partez des positions d’ouverture et des soldes espèces réellement détenus avant la première ligne. Vérifiez la concordance des devises et des étiquettes de compte, puis contrôlez l’historique existant pour éviter les doublons. Combiner un instantané actuel avec les mêmes achats historiques compterait les titres deux fois.
- Demandez au client de trier par date et heure d’exécution et d’afficher quantités, cours d’exécution, frais, devise et compte espèces de règlement. Mettez de côté les lignes non reconnues et n’ajoutez pas de ligne de commission séparée si les frais figurent déjà sur l’opération.
- Transmettez jusqu’à 100 lignes à `record_batch_transactions`, qui prend en charge `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` et `cash_transfer`. Les dividendes passent par les outils dédiés aux dividendes ou au rapprochement.
- Comparez l’aperçu au relevé, approuvez l’ensemble du lot puis vérifiez les positions et le solde espèces final. Au-delà de 100 lignes, plusieurs validations sont nécessaires. Découpez en lots successifs plus petits si une ligne dépend d’une modification antérieure non encore enregistrée.

## Exemple concret

Un relevé mentionne l’achat de cinq parts d’ETF à 80 $, des droits de garde distincts de 2 $ et 4 $ d’intérêts créditeurs. Sur une position existante et son compte espèces associé, cela devient un achat réglé pour 400 $, des frais de compte espèces et des intérêts perçus. La variation attendue du compte espèces est de −398 $. Le client soumet les lignes dans l’ordre que vous avez vérifié.

## Erreurs et nouvelles tentatives en toute sécurité

Un aperçu rejeté indique les indices des lignes en erreur et ne renvoie aucun code de confirmation. Corrigez les lignes puis demandez un nouvel aperçu. En cas d’erreur lors de la validation, le gestionnaire de lot restaure l’état antérieur du portefeuille. Un lot accepté reçoit un identifiant de modification unique permettant de tout annuler d’un bloc. Comme un délai d’attente dépassé peut masquer un enregistrement réussi, vérifiez toujours le journal des modifications de l’agent et l’historique des opérations avant de renvoyer la requête. Cet outil n’offre ni clé d’idempotence générale ni garantie de reprise après incident entre plusieurs lots distincts.

## Questions fréquentes

### Puis-je saisir des opérations remontant à plusieurs années ?

Oui, dans le respect des règles de dates du journal. Une opération ne peut pas être antérieure à la date d’ouverture de la position. Reconstituez la position d’ouverture, vérifiez les dates et rapprochez chaque période de relevé avant de poursuivre.

### Une seule confirmation couvre-t-elle tout le fichier ?

Elle couvre exactement un lot soumis avec des paramètres identiques. Un fichier complet peut nécessiter plusieurs lots ou d’autres outils, chacun avec son propre aperçu.

Les lots d’opérations natifs sont arrivés sur Mac en 1.4.64, et les sessions réseau local sur iPhone et iPad en 1.4.65. Règles vérifiées pour 1.4.69.

## Guides associés

- [Enregistrer vos achats et ventes d’actions et de fonds avec un assistant IA](https://worthtrail.app/fr/guides/ai-investment-tracker/)
- [Opérations d’investissement et comptes espèces](https://worthtrail.app/fr/mcp/tools/transactions/)
- [Dividendes et rapprochement de relevés](https://worthtrail.app/fr/mcp/tools/income/)
- [Utiliser Claude Code pour consulter votre portefeuille et enregistrer une opération](https://worthtrail.app/fr/guides/claude-mcp-net-worth-tracker/)
- [Enregistrer des opérations sur actions et fonds avec Codex](https://worthtrail.app/fr/guides/codex-investment-tracking/)
- [Historique des versions](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
