[HTML](https://worthtrail.app/fr/guides/multi-account-portfolio/)

# Suivre ses positions, ses liquidités et ses dettes sur plusieurs comptes

Vous pouvez suivre plusieurs courtiers, une plateforme de fonds, des dépôts et une hypothèque ensemble sans connecter aucun de ces comptes. Les balises de compte préservent l’endroit où chaque position appartient. Les cotations du marché et les taux FX valorisent les positions d'investissement que vous enregistrez.

## Configurer une vue de compte

- Créez un groupe de balises pour les comptes et une balise pour chaque plateforme de courtage, banque ou fonds. Enregistrez chaque solde de détention et de règlement une fois. Ajoutez les passifs séparément.
- Marquez les positions et les espèces avec le compte correspondant. Si le même ETF est détenu chez deux courtiers avec des coûts différents, conservez deux positions étiquetées. Dans MCP, vérifiez les correspondances existantes avant de choisir d'autoriser un symbole en double.
- Choisissez votre devise de reporting. Examinez les actifs et les passifs dans l’aperçu, puis comparez les groupes de comptes. Les transferts entre vos comptes de trésorerie suivis peuvent être enregistrés comme un seul transfert lié.

## Exemple avec deux courtiers

Placez un USD ETF et son solde USD sous le courtier A. Marquez un fonds CNY et ses liquidités sous le courtier B. Le portefeuille valorise les deux dans votre devise de base. Ajoutez votre dépôt et votre prêt impayé pour voir la valeur nette du ménage. Utilisez `list_tags` et `get_allocation` avec le groupe de balises de compte pour lire les actifs, les passifs et la valeur nette de chaque groupe.

## Questions fréquemment posées

### Les nouvelles transactions de mon courtier apparaîtront-elles automatiquement ?

Vous enregistrez ou importez les transactions. Les mises à jour automatiques des prix modifient les évaluations. La synchronisation privée iCloud facultative transporte vos données WorthTrail sur vos appareils.

### Existe-t-il un outil distinct de connexion au compte de courtage ?

Utilisez les balises de compte et les identifiants des avoirs et des comptes de trésorerie. MCP peut les lister et leur attribution. Il ne se connecte pas aux courtiers.

Vérifié avec WorthTrail 1.4.69 pour iOS/iPadOS 17+ et macOS 14+.

## Guides associés

- [Comprendre l’évolution des positions et du rendement](https://worthtrail.app/fr/guides/investment-performance/)
- [Tenir un registre de placements sans connecter sa banque](https://worthtrail.app/fr/guides/no-bank-login-net-worth-tracker/)
- [Enregistrer des opérations sur actions et fonds avec un assistant IA](https://worthtrail.app/fr/guides/ai-investment-tracker/)
- [Portefeuille, performances et instantanés](https://worthtrail.app/fr/mcp/tools/portfolio/)

[Télécharger sur l’App Store](https://apps.apple.com/app/id6777620163)

Mis à jour le 2026-12-12
