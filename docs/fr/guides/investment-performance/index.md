[HTML](https://worthtrail.app/fr/guides/investment-performance/)

# Comprendre l’évolution des positions et du rendement

WorthTrail montre ce que vous possédez aujourd'hui et comment il s'est comporté au fil du temps. Le coût d’ouverture et les transactions tarifées prennent en charge les rapports sur la base des coûts. Les enregistrements quotidiens et les flux de trésorerie soutiennent le calendrier des bénéfices et la courbe de performance.

## Lire une vente contre la participation restante

Commencez avec 10 actions à un coût enregistré de 100 $ chacune. Vendez-en quatre pour 110 $ chacun avec des frais de vente de 2 $. Sans autres ajustements, le gain réalisé est de 38 $. Il reste six actions. À une cotation de 110$, leur gain non réalisé est de 60$. Les changements de cotation ultérieurs affectent les six actions ouvertes.

## Retrouvez les chiffres

- Entrez les unités d'ouverture et le coût, puis enregistrez les achats et les ventes avec les prix et frais réels. Une vente quantitative uniquement ne peut établir un gain réalisé.
- Ouvrez Performance pour consulter la répartition des coûts, la courbe du calendrier ou de la période. Vérifiez que la plage de dates et la portée correspondent à la question.
- Via MCP, demandez `get_cost_basis` pour les participations chiffrées et les résultats clôturés, ou `get_daily_earnings` pour le calendrier P&L. Utilisez `get_performance` avec `range: 1M` pour une vue mensuelle.

## Séparer le retour sur investissement de l’argent ajouté

Un dépôt augmente le solde du compte. Le calcul des bénéfices s'ajuste aux flux de capitaux. Une variation de la valeur nette peut également inclure des passifs et des mouvements de taux de change. Vérifiez la devise de base, l’historique des prix et la période de reporting lors du rapprochement des chiffres.

## Questions fréquemment posées

### Pourquoi manque-t-il un gain ?

Les avoirs sans coût enregistré peuvent toujours avoir une valeur marchande. Le rapport de coûts identifie les postes avec coût. Un changement de période peut être indisponible lorsque l’historique est insuffisant.

Vérifié avec WorthTrail 1.4.69 pour iOS/iPadOS 17+ et macOS 14+.

## Guides associés

- [Suivre ses positions, ses liquidités et ses dettes sur plusieurs comptes](https://worthtrail.app/fr/guides/multi-account-portfolio/)
- [Enregistrer des opérations sur actions et fonds avec un assistant IA](https://worthtrail.app/fr/guides/ai-investment-tracker/)
- [Portefeuille, performances et instantanés](https://worthtrail.app/fr/mcp/tools/portfolio/)
- [Historique des versions du portefeuille et de MCP](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
