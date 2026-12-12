[HTML](https://worthtrail.app/fr/privacy/)

Architecture de confidentialité

# Politique de confidentialité

WorthTrail est conçu pour que l’intégralité de votre patrimoine reste sur vos appareils et votre iCloud privé — jamais sur un serveur éditeur.
Date d’effet : 27 novembre 2026 S’applique à WorthTrail sur iPhone, iPad et Mac [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) Zéro banque Ni Plaid ni identifiants bancaires Local-first SwiftData et iCloud privé uniquement Zéro suivi Aucune pub ni SDK d’analyse tiers Votre contrôle Sauvegardes chiffrées et suppression

## Flux de données en un coup d’œil

Où réside chaque catégorie de données et si elle quitte votre appareil.

| Catégorie de données | Emplacement | Envoyé à l’éditeur ? | Envoyé à des tiers ? |
| --- | --- | --- | --- |
| Portefeuille et registre Actifs, quantités, prix de revient, dettes, opérations, étiquettes, notes, instantanés | Votre appareil (SwiftData) et iCloud privé optionnel (CloudKit) | Jamais | Uniquement Apple iCloud si la synchro est activée |
| Cours et taux de change Mots-clés, symboles, identifiants de source, devises | Requête réseau temporaire | Jamais | Uniquement aux fournisseurs que vous activez |
| Import par capture (OCR) Captures d’écran sélectionnées | Traité localement sur l’appareil via Apple Vision | Jamais | Jamais |
| Widgets et verrouillage Résumé d’affichage, Face ID, mot de passe | App Group privé et Trousseau (hachage salé uniquement) | Jamais | Jamais |
| Serveur MCP local Requêtes de clients IA locaux (désactivé par défaut) | Boucle locale Mac `127.0.0.1` ou session LAN privée iOS/iPadOS uniquement | Jamais | Uniquement au client IA que vous connectez |
| Diagnostic chiffré Fichier `.wtdiag` (uniquement sur export volontaire) | Enregistré localement jusqu’à votre envoi par e-mail | Uniquement si vous l’envoyez au support | Jamais |
01

## Données stockées sur votre appareil

WorthTrail stocke localement sur votre appareil via Apple SwiftData vos actifs, quantités, prix de revient, dettes, ajustements de position, dividendes, plans programmés, étiquettes, notes, réglages et instantanés historiques.

L’éditeur n’exploite aucun serveur recevant, stockant ou consultant votre portefeuille, et WorthTrail ne demande aucune création de compte.
02

## Synchronisation iCloud privée optionnelle

Si vous activez la synchronisation iCloud, vos données transitent exclusivement par votre base de données privée Apple CloudKit associée à votre compte Apple.

L’éditeur n’a aucun accès à votre base CloudKit privée. Les données synchronisées relèvent de l’architecture de sécurité et de confidentialité d’Apple iCloud.
03

## Fournisseurs de données de marché et de change

Lors d’une recherche d’actif ou d’une actualisation des cours et taux de change, WorthTrail envoie uniquement le terme de recherche, le symbole, l’identifiant de source et la devise demandée aux fournisseurs activés dans Réglages > Sources et état.

Ces fournisseurs (tels que Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE et ExchangeRate-API) peuvent recevoir votre adresse IP et des métadonnées réseau standards selon leurs propres politiques. WorthTrail ne transmet jamais vos quantités, prix de revient ou soldes.
04

## OCR local, widgets, sauvegardes et diagnostic

Import groupé par capture (OCR) : les images choisies sont reconnues localement sur votre appareil via Apple Vision et ne sont envoyées à aucun serveur WorthTrail.

Widgets : les widgets lisent uniquement le résumé nécessaire via le conteneur App Group privé. Le widget confidentialité n’inclut aucun montant.

Sauvegardes locales et diagnostic : les sauvegardes protégées par mot de passe sont chiffrées sur l’appareil avant export. Les fichiers `.wtdiag` optionnels ne sont générés qu’à votre demande et sont chiffrés avant de quitter l’app.
05

## Serveur MCP local (iPhone, iPad et Mac)

WorthTrail intègre un serveur MCP Streamable HTTP local optionnel authentifié par un jeton Bearer stocké dans votre trousseau Apple. Sur Mac, il se lie strictement à `127.0.0.1` (localhost) ; sur iPhone et iPad, il fonctionne uniquement en session réseau local au premier plan sur Wi-Fi privé ou partage de connexion, rejette les adresses externes et se déconnecte automatiquement en arrière-plan ou au verrouillage. Désactivé par défaut, lecture seule sauf autorisation explicite, et confirmation en deux étapes avec aperçu pour chaque écriture.

Si vous connectez ce serveur local à un client IA (tel que Claude Code ou Codex), les données que vous demandez à ce client de consulter sont régies par la politique de confidentialité de ce client et de son fournisseur de modèle.
06

## Aucune publicité, aucun suivi, achats et verrouillage

WorthTrail ne contient ni publicité, ni suivi inter-applications, ni SDK d’analyse tiers.

Les achats intégrés et abonnements sont traités exclusivement par Apple StoreKit. Face ID et Touch ID sont gérés par iOS/macOS ; aucune donnée biométrique n’est accessible à WorthTrail. Le verrouillage par mot de passe ne stocke qu’un hachage cryptographique salé.
07

## Suppression des données, mises à jour et contact

Supprimez l’app pour effacer toutes les données locales. Gérez ou supprimez les données synchronisées depuis les réglages iCloud de votre appareil, et supprimez vos fichiers exportés (sauvegardes, Excel, PDF ou diagnostics) là où vous les avez enregistrés.

Cette politique peut être mise à jour lors d’évolutions de l’app. Pour toute question, consultez la page [Assistance](https://worthtrail.app/fr/support/) ou écrivez à [support@worthtrail.app](mailto:support@worthtrail.app).

Mis à jour le 2026-12-12
