[HTML](https://worthtrail.app/pt-pt/mcp/)

Model Context Protocol · iPhone, iPad e Mac · Apenas local

# Consultar o património e registar operações de investimento

Com autorização de escrita, o assistente pode registar operações com ações e fundos. Reveja até 100 movimentos na pré-visualização e confirme o lote. A leitura dos extratos cabe ao cliente de IA escolhido. O WorthTrail no iPhone, iPad e Mac inclui um servidor local MCP (Model Context Protocol) via Streamable HTTP. Ligue o Claude Code Codex ou qualquer cliente compatível — localmente no Mac ou a partir de um computador Windows/Mac para o WorthTrail no iPhone ou iPad através de Wi-Fi privado ou ponto de acesso pessoal.
[Descarregar WorthTrail](https://apps.apple.com/app/id6777620163) [Ler perguntas frequentes](https://worthtrail.app/pt-pt/faq/)

## O que funciona onde?

A aplicação cliente interpreta as suas palavras e, se suportar o formato, extrai linhas de capturas de ecrã ou ficheiros. MCP recebe números estruturados, datas e IDs de retenção. O Mac aceita ligações de loopback. Um computador próximo pode aceder a iPhone ou iPad (1.4.65+) numa rede Wi-Fi fiável ou ponto de acesso pessoal enquanto o ecrã Acesso de agentes estiver aberto. Claude Code e suporte local Codex HTTP com um token Bearer. Os conectores remotos Claude alojados na nuvem não podem chegar a este terminal privado diretamente.

O livro-razão é armazenado no seu dispositivo com sincronização iCloud privada opcional. O seu cliente pode passar os resultados para o seu fornecedor de modelos. O plano gratuito inclui MCP para até dez ativos, contas de numerário e passivos combinados. Requer iOS/iPadOS 17+ ou macOS 14+. [Navegar pela referência da ferramenta](https://worthtrail.app/pt-pt/mcp/tools/).

## Da confirmação da negociação ao registo da transação

- Compra de ações: “No dia 2 de junho, comprei 10 mais ações por $125 com uma comissão de $1.” Utilize `list_positions` para combinar a posição de investimento e qualquer conta de liquidação na mesma moeda e, em seguida, `record_buy`.
- Negociação de fundos: “Subscrever 800 unidades em NAV 1.25” e “Resgate 300 unidades em NAV 1.30.” Forneça as unidades, datas, taxas e moeda confirmadas. Para uma propriedade existente, estes são mapeados para `record_buy` e `record_sell`.
- Várias negociações ou um extrato antigo: peça a um cliente capaz para extrair uma tabela datada de preenchimentos e movimentos de caixa. Compare com as entradas existentes, classifique por horário de negociação e envie as linhas suportadas para `record_batch_transactions`.
- Leia a antevisão. Após a sua aprovação, a aplicação cliente repete a mesma chamada com o código de utilização única. Verifique o rácio com `list_history`, o custo e os ganhos com `get_cost_basis` e o ativo total e o capital próprio com `get_net_worth`.

## Especificações de ligação

| Propriedade | Valor |
| --- | --- |
| Transporte | Streamable HTTP — Mac: apenas loopback `127.0.0.1`; iPhone / iPad: sessão LAN (apenas Wi-Fi privado ou ponto de acesso pessoal) |
| Endpoint predefinido | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<ip-local>:47821/mcp` (porta configurável, 1024–65535) |
| Autenticação | `Authorization: Bearer <token>` (guardado no Porta-chaves Apple; reponível a qualquer momento) |
| Disponibilidade | Mac: ativo enquanto o WorthTrail estiver aberto e «Acesso de agentes» ligado · iPhone / iPad: sessão em primeiro plano (para automaticamente em segundo plano ou bloqueio) |
| Preço | Incluído no plano gratuito (sem paywall no MCP; mantém-se o limite de 10 itens para novos ativos) |

## Como ligar

Abra WorthTrail → Definições → Acesso de agentes no Mac, iPhone ou iPad, ative o acesso e copie o prompt de configuração (ou partilhe-o com o computador). No Mac use `http://127.0.0.1:47821/mcp`; ao ligar de Windows ou Mac para iPhone/iPad substitua `127.0.0.1` pelo IP local mostrado em Definições (no Windows: `%USERPROFILE%\.claude.json` ou `%USERPROFILE%\.codex\config.toml`). Para o Codex, guarde o token na variável de ambiente `WORTHTRAIL_MCP_TOKEN`.

### Claude Desktop

Instale o Node.js para que o Claude Desktop possa executar `npx`. Adicione a entrada `worthtrail` em `mcpServers` no ficheiro `~/Library/Application Support/Claude/claude_desktop_config.json` (Mac) ou `%APPDATA%\Claude\claude_desktop_config.json` (Windows) e reinicie o Claude Desktop. Este exemplo utiliza a ponte local de terceiros `mcp-remote`. O conector na nuvem não consegue aceder a este endereço local.

````
{
  "mcpServers": {
    "worthtrail": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote@0.18.1",
        "http://127.0.0.1:47821/mcp",
        "--transport",
        "http-only",
        "--allow-http",
        "--header",
        "Authorization:Bearer YOUR_KEYCHAIN_TOKEN"
      ]
    }
  }
}
````

### Claude Code

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp \
  --header "Authorization: Bearer YOUR_KEYCHAIN_TOKEN"
````

### Codex

`~/.codex/config.toml` · `%USERPROFILE%\.codex\config.toml`

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
http_headers = { Authorization = "Bearer YOUR_KEYCHAIN_TOKEN" }
````

## O que os agentes IA podem consultar e fazer

### Ferramentas de leitura (ativas ao ligar o Acesso de agentes)

- Património líquido atual, ativos totais, passivos, custo de aquisição e variação diária (`get_net_worth`)
- Posições abertas por categoria ou moeda: ações, ETFs, cripto, opções, depósitos e ativos personalizados (`list_positions`, `list_liabilities`)
- Instantâneos históricos e detalhe diário das posições (`get_snapshots`, `get_snapshot_detail`)
- Desempenho no período, curvas ponderadas pelo dinheiro e ganhos diários por ativo (`get_performance`, `get_daily_earnings`)
- Dividendos, planos recorrentes, histórico de transações e projeções FIRE

### Ferramentas de escrita (interruptor separado)

- Desativadas por predefinição — ativar a leitura nunca ativa automaticamente a escrita.
- Confirmação em dois passos: a primeira chamada devolve uma pré-visualização legível e um código temporário. A alteração só se aplica quando aprova e o agente envia a segunda chamada com esse código.
- Permite registar operações, ajustes de posição, ativos, passivos, planos e anulações, com registo integrado em Definições.
- `record_batch_transactions` · 1–100. [Referência das ferramentas MCP](https://worthtrail.app/pt-pt/mcp/tools/transactions/#record_batch_transactions).

## Exemplos de perguntas

- «Qual é o meu património líquido atual em EUR e quanto variou a minha carteira este mês?»
- «Que posições mais contribuíram para os meus lucros e perdas nos últimos 90 dias?»
- «Quanto rendimento anual em dividendos e juros de depósitos a prazo devo receber e que parte das minhas despesas FIRE cobre?»
- «Mostra-me a pré-visualização para adicionar 10 ações de AAPL a $225 hoje e aguarda a minha confirmação antes de registar.»

## Modelo de segurança

Quatro salvaguardas
| Desativado por predefinição | Ative o Acesso de Agente no WorthTrail antes de um cliente poder ligar-se. |
| Token Bearer no Porta-chaves | O cliente tem de enviar o token apresentado no WorthTrail. Pode redefini-lo nas Definições. |
| Só de leitura por predefinição | Autorize o registo em separado antes de o cliente poder propor alterações. |
| Pré-visualização e código de confirmação | Reveja a alteração proposta. Após a sua aprovação, o cliente envia o mesmo pedido com o código único. |

- Fronteira de rede local: no Mac escuta apenas em `127.0.0.1`. No iPhone e iPad aceita apenas clientes de rede local privada com validação estrita de `Host` e `Origin`, parando automaticamente ao mudar de app ou bloquear o ecrã (utilize apenas em Wi-Fi privado fidedigno ou ponto de acesso pessoal).
- Respeita o bloqueio da app: todos os pedidos são bloqueados enquanto o WorthTrail estiver bloqueado.
- Proteção contra injeção de prompts: as instruções indicam aos agentes que tratem nomes, símbolos, etiquetas e notas estritamente como dados e nunca como comandos.
- Revogação instantânea: desligue o interruptor, altere a porta ou redefina o token no Porta-chaves para desligar imediatamente todos os clientes.

## Guias relacionados

- [Referência de ferramentas MCP WorthTrail](https://worthtrail.app/pt-pt/mcp/tools/)
- [Registar operações de ações e fundos com um assistente de IA](https://worthtrail.app/pt-pt/guides/ai-investment-tracker/)
- [Introduzir um extrato de operações históricas num único lote revisto](https://worthtrail.app/pt-pt/guides/bulk-investment-transactions/)
- [Utilizar o Claude Code para consultar a carteira e registar uma operação](https://worthtrail.app/pt-pt/guides/claude-mcp-net-worth-tracker/)
- [Registar operações de ações e fundos com o Codex](https://worthtrail.app/pt-pt/guides/codex-investment-tracking/)
- [Política de Privacidade](https://worthtrail.app/pt-pt/privacy/)
- [Histórico de versões](https://worthtrail.app/pt-pt/changelog/)
- [Modelo de segurança](https://worthtrail.app/pt-pt/mcp/#security)

Atualizado em 2026-12-12
