[HTML](https://worthtrail.app/pt-pt/privacy/)

Arquitetura de privacidade

# Política de Privacidade

O WorthTrail foi concebido para que todo o seu património líquido permaneça nos seus dispositivos e no seu iCloud pessoal — nunca num servidor do programador.
Data de entrada em vigor: 27 de novembro de 2026 Aplicável ao WorthTrail para iPhone, iPad e Mac [English](https://worthtrail.app/privacy/) [简体中文](https://worthtrail.app/zh/privacy/) [繁體中文](https://worthtrail.app/zh-hant/privacy/) [Deutsch](https://worthtrail.app/de/privacy/) [Français](https://worthtrail.app/fr/privacy/) [Español](https://worthtrail.app/es/privacy/) [Italiano](https://worthtrail.app/it/privacy/) [Português](https://worthtrail.app/pt-pt/privacy/) [Nederlands](https://worthtrail.app/nl/privacy/) [Svenska](https://worthtrail.app/sv/privacy/) [Dansk](https://worthtrail.app/da/privacy/) [Norsk](https://worthtrail.app/no/privacy/) [Suomi](https://worthtrail.app/fi/privacy/) [Русский](https://worthtrail.app/ru/privacy/) [日本語](https://worthtrail.app/ja/privacy/) [한국어](https://worthtrail.app/ko/privacy/) [العربية](https://worthtrail.app/ar/privacy/) Zero bancos Sem Plaid nem credenciais bancárias Local-first Apenas SwiftData e iCloud privado Zero rastreio Sem anúncios nem SDKs analíticos Seu controlo Cópias encriptadas e remoção total

## Fluxo de dados num relance

Onde reside cada categoria de informação e se alguma vez sai do seu dispositivo.

| Categoria de dados | Onde reside | Enviado ao programador? | Enviado a terceiros? |
| --- | --- | --- | --- |
| Carteira e registo Ativos, quantidades, custo de aquisição, passivos, transações, etiquetas, notas, instantâneos | O seu dispositivo (SwiftData) e iCloud privado opcional (CloudKit) | Nunca | Apenas Apple iCloud se ativar a sincronização |
| Cotações e câmbios Termos de pesquisa, símbolos, IDs de fonte, moedas | Pedido de rede temporário | Nunca | Apenas aos fornecedores de mercado que ativar |
| Importação por captura (OCR) Capturas de corretora/fundo escolhidas por si | Processado localmente no dispositivo via Apple Vision | Nunca | Nunca |
| Widgets e bloqueio Resumo visual, Face ID, palavra-passe | App Group privado e Porta-chaves (apenas hash com sal) | Nunca | Nunca |
| Servidor MCP local Consultas de clientes IA locais (desativado por predefinição) | Apenas loopback Mac `127.0.0.1` ou sessão LAN privada iOS/iPadOS | Nunca | Apenas ao cliente IA que ligar explicitamente |
| Diagnóstico encriptado Ficheiro `.wtdiag` (apenas se optar por exportar) | Guardado localmente até o enviar por e-mail | Apenas se o enviar ao suporte | Nunca |
01

## Dados guardados no seu dispositivo

O WorthTrail guarda localmente no seu dispositivo através do Apple SwiftData os seus ativos, quantidades, custo de aquisição, passivos, ajustes de posição, dividendos, planos recorrentes, etiquetas, notas, definições e instantâneos históricos.

O programador não opera qualquer servidor backend que receba, armazene ou consulte a sua carteira, e o WorthTrail não exige a criação de conta.
02

## Sincronização privada opcional no iCloud

Se ativar a sincronização iCloud, os dados sincronizam-se exclusivamente através da sua base de dados privada Apple CloudKit associada à sua Conta Apple.

O programador não tem acesso à sua base privada CloudKit. Os dados sincronizados regem-se pela arquitetura de segurança e privacidade do Apple iCloud.
03

## Fornecedores de dados de mercado e taxas de câmbio

Quando pesquisa um ativo ou atualiza cotações e câmbios, o WorthTrail envia apenas o termo de pesquisa, símbolo, identificador da fonte e moeda pedida aos fornecedores ativados em Definições > Fontes de dados e estado.

Estes fornecedores (como Yahoo Finance, Webull, Sina Finance, Binance, OKX, CoinGecko, CoinMarketCap, TWSE e ExchangeRate-API) podem receber o seu endereço IP e metadados de rede habituais segundo as respetivas políticas. O WorthTrail nunca envia quantidades, custos ou saldos.
04

## OCR local, widgets, cópias de segurança e diagnóstico

Importação por captura (OCR): as imagens selecionadas são reconhecidas localmente no dispositivo através do Apple Vision e não são enviadas para servidores do WorthTrail.

Widgets: leem apenas o resumo necessário através do contentor privado App Group. O widget de privacidade omite quaisquer montantes monetários.

Cópias locais e diagnóstico: as cópias protegidas por palavra-passe são encriptadas no dispositivo antes da exportação. Os ficheiros `.wtdiag` opcionais só são gerados quando inicia uma exportação e são encriptados antes de sair da app.
05

## Servidor MCP local (iPhone, iPad e Mac)

O WorthTrail inclui um servidor MCP Streamable HTTP local opcional autenticado com um token Bearer guardado no Porta-chaves Apple. No Mac liga-se estritamente a `127.0.0.1` (localhost); no iPhone e iPad funciona apenas como sessão de rede local em primeiro plano em Wi-Fi privado ou ponto de acesso pessoal, rejeita origens externas e desliga-se automaticamente em segundo plano ou ao bloquear o dispositivo. Está desativado por predefinição, é só de leitura salvo ativação separada e requer pré-visualização e código de confirmação para cada escrita.

Se ligar o servidor MCP local a um cliente de IA (como Claude Code ou Codex), os dados que instruir esse cliente a consultar ficam sujeitos à política de privacidade desse cliente e do respetivo fornecedor do modelo.
06

## Sem anúncios, sem rastreio, compras e bloqueio

O WorthTrail não contém publicidade, rastreio entre apps nem SDKs de analítica de terceiros.

As compras na app e subscrições são processadas exclusivamente pela Apple StoreKit. O Face ID e Touch ID são geridos pelo iOS/macOS sem acesso a dados biométricos. O bloqueio por palavra-passe guarda apenas um hash criptográfico com sal.
07

## Eliminação de dados, atualizações e contacto

Pode remover todos os dados locais apagando o WorthTrail do dispositivo. Pode gerir ou apagar os dados sincronizados nas definições do Apple iCloud e apagar quaisquer cópias de segurança, Excel, PDF ou diagnósticos onde os guardou.

Esta política pode ser atualizada quando o comportamento da app mudar. Para questões de privacidade, visite a página de [Suporte](https://worthtrail.app/pt-pt/support/) ou escreva para [support@worthtrail.app](mailto:support@worthtrail.app).

Atualizado em 2026-12-12
