[HTML](https://worthtrail.app/fr/guides/ai-investment-tracker/)

# Enregistrer vos achats et ventes d’actions et de fonds avec un assistant IA

Indiquez simplement à un assistant connecté ce que vous avez acheté ou vendu. WorthTrail calcule l’impact sur votre journal d’investissement et renvoie un aperçu. Vous décidez ensuite de l’enregistrer ou non. La position mise à jour s’affiche aux côtés de vos comptes espèces, dépôts à terme et dettes dans votre patrimoine net.

## Partir de l’avis d’opéré

Pour un achat d’actions, il vous faut la position, la date d’exécution et le nombre de titres. Ajoutez le cours d’exécution et les frais de courtage afin de suivre le prix de revient. Pour un fonds d’investissement, utilisez les parts confirmées et la valeur liquidative (VL) figurant sur l’avis d’exécution. Un simple débit bancaire peut déjà inclure des frais ou correspondre à un ordre encore en attente d’affectation.

## D’une simple phrase à une opération enregistrée

- Activez Accès des agents dans WorthTrail et connectez votre client. Demandez-lui de lister vos positions, puis vérifiez le symbole, la devise et l’étiquette de compte. S’il s’agit d’une nouvelle ligne, créez d’abord sa position d’ouverture.
- Pour une position existante en USD, essayez : « Enregistre mon achat du 2 juin de 10 actions à 125 $, avec 1 $ de commission. Montre-moi d’abord l’aperçu. » L’agent appelle `record_buy` avec l’identifiant de la position, la quantité, le cours, les frais et la date. Un compte espèces lié doit être libellé en USD.
- Vérifiez l’ajout des 10 titres et le montant des frais. Pour des actions ordinaires avec règlement lié, la sortie de trésorerie s’élève à 1 251 $. Confirmez dans la conversation : le client renvoie alors l’appel avec le code de confirmation. Vérifiez l’écriture à l’aide de `list_transactions`.

## Souscription et rachat d’un fonds

Pour un fonds existant en CNY, « Souscris 800 parts confirmées à une VL de 1,25 avec 2 ¥ de frais » correspond à `record_buy`. « Rachète 300 parts à une VL de 1,30, frais de 1 ¥ » correspond à `record_sell`. Indiquez les dates d’exécution réelles. Vous pouvez vérifier ces opérations séparément ou demander un seul aperçu groupé. Toute vente exige de disposer d’assez de parts à la date de l’opération.

## Questions fréquentes

### Mon assistant peut-il lire une capture d’écran ?

Cela dépend du client utilisé et du format du fichier. Demandez-lui d’extraire un tableau brouillon et de signaler les champs illisibles. WorthTrail MCP reçoit des paramètres structurés ; pour créer directement des positions à partir d’une image, l’app intègre son propre importateur local par capture d’écran.

### Est-ce que cela passe un vrai ordre en bourse ?

Non. La modification met uniquement à jour votre journal personnel. Les cours de marché se rafraîchissent indépendamment. Aucune connexion à un courtier ni aucun routage d’ordres n’intervient dans ce processus.

Les lots d’opérations natifs sont arrivés sur Mac en 1.4.64, et les sessions réseau local sur iPhone et iPad en 1.4.65. Règles vérifiées pour 1.4.69.

## Guides associés

- [Consulter son patrimoine et enregistrer ses opérations](https://worthtrail.app/fr/mcp/)
- [Enregistrer un relevé d’opérations historiques en un seul lot vérifié](https://worthtrail.app/fr/guides/bulk-investment-transactions/)
- [Comprendre ce qui a fait évoluer vos positions et vos rendements](https://worthtrail.app/fr/guides/investment-performance/)
- [Opérations d’investissement et comptes espèces](https://worthtrail.app/fr/mcp/tools/transactions/)
- [Historique des versions](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
