[HTML](https://worthtrail.app/pt-pt/guides/ai-investment-tracker/)

# Registar operações sobre ações e fundos com um assistente de IA

Diga a um assistente ligado o que comprou ou vendeu. WorthTrail encontra o efeito no seu diário de investimento e devolve uma visualização. Você decide se quer gravá-lo. A participação resultante fica ao lado do seu dinheiro, depósitos e dívidas no capital próprio.

## Comece pela confirmação da negociação

Para uma compra de ações necessita da posição de investimento, data da negociação e quantidade de ações. Inclua o preço de enchimento e a comissão para acompanhar o custo. Para um fundo de investimento, utilize as unidades confirmadas e NAV na confirmação. Um valor debitado apenas ao seu banco pode incluir uma taxa ou cobrir uma encomenda ainda a aguardar alocação.

## De uma sentença a uma negociação registada

- Active Acesso de agentes em WorthTrail e ligue o seu cliente. Peça para listar as posições. Combine o símbolo, a moeda e a etiqueta da conta. Se se tratar de uma nova participação, estabeleça primeiro a sua posição de abertura.
- Para uma posição USD existente, tente "Registar a minha compra de 2 de junho de 10 ações a $125, com uma comissão de $1. Mostre-me primeiro a antevisão." O agente utiliza o `record_buy` com o seu ID de participação, quantidade, preço, taxa e data. Uma conta em dinheiro vinculada deve estar em USD.
- Verifique o aumento de 10 ações e a taxa. Com ações ordinárias e liquidação vinculada, a saída de caixa é de $1,251. Aprove na conversa. A aplicação cliente repete a chamada com o código de confirmação. Verifique a entrada com `list_transactions`.

## Uma compra de unidades de participação de fundo e resgate

Para um fundo CNY existente, “Subscrever 800 unidades confirmadas em NAV 1.25, com uma taxa de ¥2” mapeia para `record_buy`. “Resgatar 300 unidades em NAV 1.30, taxa ¥1” mapeia para `record_sell`. Forneça as datas reais de execução. Reveja-os separadamente ou solicite uma visualização em lote. A venda requer unidades suficientes à data da negociação.

## Perguntas frequentes

### O meu assistente pode ler uma captura de ecrã?

Isto depende da aplicação cliente e do formato do ficheiro. Peça para extrair uma tabela de rascunho e sinalizar campos ilegíveis. WorthTrail MCP recebe argumentos estruturados. O importador separado de capturas de ecrã no dispositivo da aplicação cria acervos.

### Ele faz um pedido ao vivo?

Não. A alteração atualiza o seu livro de registo pessoal. As cotações podem ser atualizadas de forma independente. O login do corretor e a ligação de encaminhamento de encomendas estão fora deste fluxo de trabalho.

Os lotes de transações nativas chegaram ao Mac em 1.4.64. As sessões LAN iPhone e iPad chegaram às 1.4.65. Regras verificadas em 1.4.69.

## Guias relacionados

- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Registar em lote as operações de um extrato da corretora](https://worthtrail.app/pt-pt/guides/bulk-investment-transactions/)
- [Compreender a evolução das posições e da rendibilidade](https://worthtrail.app/pt-pt/guides/investment-performance/)
- [Operações de investimento e movimentos de numerário](https://worthtrail.app/pt-pt/mcp/tools/transactions/)
- [Histórico de versões da carteira e do MCP](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
