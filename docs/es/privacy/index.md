[HTML](https://worthtrail.app/es/privacy/)

Arquitectura de privacidad

# Política de privacidad

WorthTrail está diseñado para que todo tu patrimonio neto permanezca en tus dispositivos y tu iCloud personal, nunca en un servidor del desarrollador.
Fecha de entrada en vigor: 27 de noviembre de 2026 Aplicable a WorthTrail para iPhone, iPad y Mac [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) Sin bancos Ni Plaid ni credenciales bancarias Local-first Solo SwiftData e iCloud privado Cero rastreo Sin anuncios ni SDK de analítica Tu control Copias cifradas y borrado total

## Flujo de datos de un vistazo

Dónde vive cada tipo de dato y si alguna vez sale de tu dispositivo.

| Categoría de datos | Dónde se guarda | ¿Al desarrollador? | ¿A terceros? |
| --- | --- | --- | --- |
| Cartera y registro Activos, cantidades, coste de adquisición, deudas, operaciones, etiquetas, notas, instantáneas | Tu dispositivo (SwiftData) e iCloud privado opcional (CloudKit) | Nunca | Solo Apple iCloud si activas la sincronización |
| Cotizaciones y divisas Términos de búsqueda, símbolos, ID de fuente, divisas | Solicitud de red puntual | Nunca | Solo a los proveedores de mercado que actives |
| Importación por captura (OCR) Capturas de bróker o fondo elegidas por ti | Procesado en el dispositivo con Apple Vision | Nunca | Nunca |
| Widgets y bloqueo Resumen visual, Face ID, contraseña | App Group privado y Llavero (solo hash con sal) | Nunca | Nunca |
| Servidor MCP local Consultas de clientes IA locales (desactivado por defecto) | Solo loopback de Mac `127.0.0.1` o sesión LAN privada en iOS/iPadOS | Nunca | Solo al cliente IA que conectes explícitamente |
| Diagnóstico cifrado Archivo `.wtdiag` (solo si eliges exportarlo) | Guardado localmente hasta que lo envíes tú | Solo si lo envías a soporte | Nunca |
01

## Datos guardados en tu dispositivo

WorthTrail guarda en tu dispositivo mediante Apple SwiftData tus activos, cantidades, coste de adquisición, deudas, ajustes de posición, dividendos, planes recurrentes, etiquetas, notas, ajustes e instantáneas históricas.

El desarrollador no opera ningún servidor que reciba, almacene o inspeccione tu cartera, y WorthTrail no exige crear una cuenta de usuario.
02

## Sincronización privada opcional en iCloud

Si activas la sincronización con iCloud, tus datos se sincronizan exclusivamente a través de tu base de datos privada de Apple CloudKit vinculada a tu cuenta de Apple.

El desarrollador no tiene acceso a tu base privada de CloudKit. Los datos sincronizados se rigen por la arquitectura de seguridad y privacidad de Apple iCloud.
03

## Proveedores de datos de mercado y divisas

Cuando buscas un activo o actualizas precios y tipos de cambio, WorthTrail envía solo el término de búsqueda, símbolo, identificador de proveedor y divisa solicitada a las fuentes activadas en Ajustes > Fuentes y estado.

Estos proveedores (como Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE y ExchangeRate-API) pueden recibir tu dirección IP y metadatos habituales de red según sus propias políticas. WorthTrail nunca envía tus cantidades, costes ni saldos.
04

## OCR local, widgets, copias de seguridad y diagnóstico

Importación por captura (OCR): las imágenes seleccionadas se reconocen localmente con Apple Vision en tu dispositivo y no se suben a servidores de WorthTrail.

Widgets: leen únicamente el resumen necesario desde el contenedor App Group privado. El widget de privacidad omite cualquier importe monetario.

Copias locales y diagnóstico: las copias con contraseña se cifran en tu dispositivo antes de exportarse. Los archivos `.wtdiag` opcionales se generan solo cuando tú los exportas y se cifran antes de salir de la app.
05

## Servidor MCP local (iPhone, iPad y Mac)

WorthTrail incluye un servidor MCP Streamable HTTP local opcional autenticado con un token Bearer almacenado en el Llavero de Apple. En Mac se enlaza estrictamente a `127.0.0.1` (localhost); en iPhone y iPad funciona solo como sesión de red local en primer plano sobre Wi-Fi privado o punto de acceso personal, rechaza orígenes externos y se desconecta al pasar a segundo plano o bloquear el dispositivo. Está desactivado por defecto, es de solo lectura salvo activación independiente y exige vista previa y código de confirmación en cada escritura.

Si conectas este servidor local a un cliente de IA (como Claude Code o Codex), los datos que le indiques consultar quedarán sujetos a la política de privacidad de dicho cliente y proveedor del modelo.
06

## Sin anuncios, sin rastreo, compras y bloqueo

WorthTrail no contiene publicidad, rastreo entre apps ni SDK de analítica de terceros.

Las compras y suscripciones se procesan exclusivamente mediante Apple StoreKit. Face ID y Touch ID son gestionados por iOS/macOS sin acceso a datos biométricos. El bloqueo por contraseña guarda solo un hash criptográfico con sal.
07

## Eliminación de datos, cambios y contacto

Puedes borrar todos los datos locales eliminando WorthTrail de tu dispositivo. Gestiona o borra los datos sincronizados en los ajustes de Apple iCloud, y elimina cualquier copia de seguridad, Excel, PDF o diagnóstico donde los hayas guardado.

Esta política puede actualizarse cuando cambie el funcionamiento de la app. Si tienes dudas, visita la página de [Soporte](https://worthtrail.app/es/support/) o escribe a [support@worthtrail.app](mailto:support@worthtrail.app).

Actualizado el 2026-12-12
