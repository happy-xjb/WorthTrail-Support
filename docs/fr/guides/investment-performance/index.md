[HTML](https://worthtrail.app/fr/guides/investment-performance/)

# Comprendre ce qui a fait évoluer vos positions et vos rendements

WorthTrail vous indique ce que vous détenez aujourd’hui et comment votre portefeuille s’est comporté dans le temps. Le prix de revient initial et les opérations valorisées alimentent le suivi des coûts ; les relevés quotidiens et les flux de capitaux alimentent le calendrier des gains et la courbe de performance.

## Analyser une vente par rapport au solde conservé

Partez de 10 actions enregistrées à un prix de revient de 100 $ l’unité. Vendez-en quatre à 110 $ pièce avec 2 $ de frais de cession. Sans autre ajustement, la plus-value réalisée s’élève à 38 $. Il reste six actions : à un cours de 110 $, leur plus-value latente atteint 60 $. Les variations de cours ultérieures ne portent plus que sur les six titres encore ouverts.

## Retrouver les indicateurs clés

- Saisissez les quantités et le prix de revient d’ouverture, puis enregistrez achats et ventes avec les cours et frais réels. Une vente saisie uniquement en quantité ne permet pas de calculer une plus-value réalisée.
- Ouvrez l’onglet Performances pour consulter la répartition des coûts, le calendrier ou la courbe sur la période. Vérifiez que la plage de dates et le périmètre correspondent bien à votre analyse.
- Via MCP, appelez `get_cost_basis` pour les positions avec prix de revient et les résultats clôturés, ou `get_daily_earnings` pour les gains et pertes calendaires. Utilisez `get_performance` avec `range: 1M` pour une vue mensuelle.

## Distinguer rendement d’investissement et apports

Un versement augmente le solde du compte, mais le calcul des gains neutralise les flux de capitaux. Une variation du patrimoine net peut aussi refléter des dettes et des effets de change. Vérifiez toujours la devise de référence, l’historique des cours et la période lors d’un rapprochement.

## Questions fréquentes

### Pourquoi un gain n’apparaît-il pas ?

Les positions sans prix de revient enregistré conservent une valeur de marché, mais le rapport de coûts n’inclut que les lignes dotées d’un coût. Une variation sur période peut également être indisponible lorsque l’historique est insuffisant.

Vérifié avec WorthTrail 1.4.69 pour iOS/iPadOS 17+ et macOS 14+.

## Guides associés

- [Regrouper vos positions chez plusieurs courtiers avec vos liquidités et dettes](https://worthtrail.app/fr/guides/multi-account-portfolio/)
- [Enregistrer vos achats et ventes d’actions et de fonds avec un assistant IA](https://worthtrail.app/fr/guides/ai-investment-tracker/)
- [Portefeuille, performances et instantanés](https://worthtrail.app/fr/mcp/tools/portfolio/)
- [Historique des versions](https://worthtrail.app/fr/changelog/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-11
