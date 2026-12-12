[HTML](https://worthtrail.app/it/privacy/)

Architettura privacy

# Informativa sulla privacy

WorthTrail è progettato affinché l’intero patrimonio netto rimanga sui tuoi dispositivi e sul tuo iCloud personale, mai su un server dello sviluppatore.
Data di efficacia: 27 novembre 2026 Valida per WorthTrail su iPhone, iPad e Mac [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) Zero banche Niente Plaid né credenziali bancarie Local-first Solo SwiftData e iCloud privato Zero tracking Nessuna pubblicità né SDK analitici Tuo controllo Backup crittografati ed eliminazione

## Flusso dei dati in sintesi

Dove risiede ciascuna categoria di dati e se lascia mai il tuo dispositivo.

| Categoria di dati | Dove risiede | Inviato allo sviluppatore? | Inviato a terzi? |
| --- | --- | --- | --- |
| Portafoglio e registro Asset, quantità, costo di carico, passività, operazioni, etichette, note, snapshot | Il tuo dispositivo (SwiftData) e iCloud privato opzionale (CloudKit) | Mai | Solo Apple iCloud se attivi la sincronizzazione |
| Quotazioni e cambi Termini di ricerca, simboli, ID fonte, valute | Richiesta di rete temporanea | Mai | Solo ai provider di mercato che abiliti |
| Importazione screenshot (OCR) Screenshot broker/fondi scelti da te | Elaborati localmente tramite Apple Vision | Mai | Mai |
| Widget e blocco app Riepilogo visivo, Face ID, password | App Group privato e Portachiavi (solo hash con salt) | Mai | Mai |
| Server MCP locale Query da client IA locali (disattivato per default) | Solo loopback Mac `127.0.0.1` o sessione LAN privata iOS/iPadOS | Mai | Solo al client IA che colleghi esplicitamente |
| Diagnostica crittografata File `.wtdiag` (solo se scegli di esportarlo) | Salvato localmente finché non lo invii tu | Solo se lo invii al supporto | Mai |
01

## Dati salvati sul dispositivo

WorthTrail memorizza localmente sul tuo dispositivo tramite Apple SwiftData asset, quantità, costo di carico, passività, rettifiche di posizione, dividendi, piani ricorrenti, etichette, note, impostazioni e snapshot storici.

Lo sviluppatore non gestisce alcun server backend che riceva, archivi o consulti il tuo portafoglio, e WorthTrail non richiede la creazione di un account.
02

## Sincronizzazione iCloud privata opzionale

Se attivi la sincronizzazione iCloud, i dati vengono sincronizzati esclusivamente tramite il tuo database privato Apple CloudKit associato al tuo Apple Account.

Lo sviluppatore non ha accesso al tuo database CloudKit privato. I dati sincronizzati sono regolati dall’architettura di sicurezza e privacy di Apple iCloud.
03

## Fornitori di dati di mercato e cambi

Quando cerchi un titolo o aggiorni prezzi e cambi, WorthTrail invia solo il termine di ricerca, il simbolo, l’identificativo del provider e la valuta richiesta alle fonti abilitate in Impostazioni > Fonti e Stato dei Dati.

Questi fornitori (come Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE ed ExchangeRate-API) possono ricevere il tuo indirizzo IP e i metadati di rete standard secondo le rispettive informative. WorthTrail non invia mai quantità, costi di carico o saldi.
04

## OCR locale, widget, backup e diagnostica

Importazione da screenshot (OCR): le immagini selezionate sono riconosciute localmente sul dispositivo con Apple Vision e non vengono caricate su server WorthTrail.

Widget: leggono solo il riepilogo necessario tramite il contenitore privato App Group. Il widget privacy non include importi monetari.

Backup locali e diagnostica: i backup protetti da password vengono crittografati sul dispositivo prima dell’esportazione. I file `.wtdiag` opzionali vengono generati solo su tua richiesta e crittografati prima di uscire dall’app.
05

## Server MCP locale (iPhone, iPad e Mac)

WorthTrail include un server MCP Streamable HTTP locale opzionale autenticato con un token Bearer salvato nel Portachiavi Apple. Su Mac si vincola rigorosamente a `127.0.0.1` (localhost); su iPhone e iPad gira solo come sessione di rete locale in primo piano su Wi-Fi privato o hotspot personale, rifiuta origini esterne e si disconnette in background o al blocco del dispositivo. È disattivato per default, in sola lettura salvo consenso separato e richiede anteprima e codice di conferma per ogni scrittura.

Se colleghi il server MCP locale a un client IA (come Claude Code o Codex), i dati che chiedi a tale client di consultare saranno trattati secondo l’informativa sulla privacy di quel client e del fornitore del modello.
06

## Nessuna pubblicità, nessun tracciamento, acquisti e blocco app

WorthTrail non contiene pubblicità, tracciamento tra app né SDK analitici di terze parti.

Acquisti in-app e abbonamenti sono gestiti esclusivamente da Apple StoreKit. Face ID e Touch ID sono gestiti da iOS/macOS e i dati biometrici non sono mai accessibili a WorthTrail. Il blocco con password salva solo un hash crittografico con salt.
07

## Eliminazione dei dati, aggiornamenti e contatti

Puoi rimuovere tutti i dati locali eliminando WorthTrail dal dispositivo. Puoi gestire o eliminare i dati sincronizzati dalle impostazioni di Apple iCloud ed eliminare eventuali backup, file Excel, PDF o diagnostiche ovunque li abbia salvati.

Questa informativa può essere aggiornata al variare delle funzioni dell’app. Per domande sulla privacy visita la pagina [Supporto](https://worthtrail.app/it/support/) o scrivi a [support@worthtrail.app](mailto:support@worthtrail.app).

Aggiornato il 2026-12-12
