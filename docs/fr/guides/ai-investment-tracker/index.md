[HTML](https://worthtrail.app/fr/guides/ai-investment-tracker/)

# Enregistrer des opérations sur actions et fonds avec un assistant IA

Dites à un assistant connecté ce que vous avez acheté ou vendu. WorthTrail trouve l'effet sur votre journal d'investissement et renvoie un aperçu. Vous décidez si vous souhaitez l'enregistrer. La détention qui en résulte se situe aux côtés de votre trésorerie, de vos dépôts et de vos dettes en valeur nette.

## Commencez par la confirmation de transaction

Pour acheter des actions, vous avez besoin de la position d’investissement, de la date de transaction et du nombre d’actions. Incluez le prix d’exécution et la commission pour suivre le coût. Pour un fonds commun de placement, utilisez les unités confirmées et négociez NAV sur la confirmation. Un montant débité uniquement auprès de votre banque peut comporter des frais ou couvrir une commande encore en attente d'attribution.

## D'une phrase à un échange enregistré

- Activez Accès des agents dans WorthTrail et connectez votre client. Demandez-lui de lister les postes. Faites correspondre le symbole, la devise et l'étiquette de compte. S'il s'agit d'une nouvelle position, établissez d'abord sa position d'ouverture.
- Pour une position USD existante, essayez "Enregistrez mon achat du 2 juin de 10 actions à 125 $, avec une commission de 1 $. Montrez-moi d'abord l'aperçu." L'agent utilise `record_buy` avec votre identifiant de détention, la quantité, le prix, les frais et la date. Un compte espèces lié doit être en USD.
- Vérifiez l'augmentation de 10 part et les frais. Avec les actions ordinaires et le règlement lié, les sorties de fonds sont de 1,251 $. Approuvez dans la conversation. L'application client répète l'appel avec le code de confirmation. Vérifiez l'entrée avec `list_transactions`.

## Un achat de parts de fonds et un rachat

Pour un fonds CNY existant, « Souscrire pour 800 unités confirmées à NAV 1.25, avec des frais de 2 ¥ » correspond à `record_buy`. «Échangez 300 unités à NAV 1.30, frais ¥1» correspond à `record_sell`. Fournissez les dates d’exécution réelles. Examinez-les séparément ou demandez un aperçu par lot. La vente nécessite suffisamment d’unités à la date de transaction.

## Questions fréquemment posées

### Mon assistant peut-il lire une capture d'écran ?

Cela dépend de l'application client et du format de fichier. Demandez-lui d'extraire un brouillon de tableau et de signaler les champs illisibles. WorthTrail MCP reçoit des arguments structurés. L'importateur de captures d'écran distinct sur l'appareil de l'application crée des fonds.

### Est-ce qu'il passe une commande en direct ?

Non. Le changement met à jour votre grand livre personnel. Les devis peuvent s’actualiser indépendamment. La connexion du courtier et la connexion au routage des ordres sont en dehors de ce flux de travail.

Les lots de transactions natifs sont arrivés sur Mac en 1.4.64. Les sessions LAN iPhone et iPad sont arrivées en 1.4.65. Règles vérifiées par rapport à 1.4.69.

## Guides associés

- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Saisir en lot les opérations d’un relevé de courtier](https://worthtrail.app/fr/guides/bulk-investment-transactions/)
- [Comprendre l’évolution des positions et du rendement](https://worthtrail.app/fr/guides/investment-performance/)
- [Opérations sur titres et mouvements d’espèces](https://worthtrail.app/fr/mcp/tools/transactions/)
- [Historique des versions du portefeuille et de MCP](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
