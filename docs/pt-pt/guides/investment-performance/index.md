[HTML](https://worthtrail.app/pt-pt/guides/investment-performance/)

# Compreender a evolução das posições e da rendibilidade

WorthTrail mostra o que possui hoje e como foi o desempenho ao longo do tempo. O custo de abertura e as negociações com preços suportam os relatórios baseados nos custos. Os registos diários e os fluxos de caixa suportam o calendário de lucros e a curva de desempenho.

## Leia uma venda contra a participação restante

Comece com 10 ações a um custo registado de $100 cada. Venda quatro por $110 cada um com uma taxa de venda de $2. Sem outros ajustes, o ganho realizado é de $38. Restam seis ações. A uma cotação de $110, o seu ganho não realizado é de $60. Alterações posteriores nas cotações afetam as seis ações abertas.

## Encontre os números

- Introduza as unidades iniciais e o custo e, em seguida, registe as compras e vendas com os preços e taxas reais. Uma venda apenas em quantidade não pode estabelecer um ganho realizado.
- Abra o Desempenho para rever o detalhe de custos, o calendário ou a curva de período. Verifique se o período e o âmbito correspondem à questão.
- Através de MCP solicite `get_cost_basis` para participações custeadas e resultados fechados, ou `get_daily_earnings` para calendário P&L. Utilize `get_performance` com `range: 1M` para uma visualização mensal.

## Separe o retorno do investimento do dinheiro adicionado

Um depósito aumenta o saldo da conta. O cálculo dos lucros ajusta-se aos fluxos de capitais. Uma alteração no património líquido pode também incluir passivos e movimentos cambiais. Verifique a moeda base, o histórico de preços e o período do relatório ao reconciliar os valores.

## Perguntas frequentes

### Porque falta um ganho?

As participações sem custo registado podem ainda ter valor de mercado. O relatório de custos identifica as posições com custo. Uma alteração de período pode ficar indisponível quando não existe histórico suficiente.

Verificado com WorthTrail 1.4.69 para iOS/iPadOS 17+ e macOS 14+.

## Guias relacionados

- [Consultar posições, saldos e dívidas em várias contas](https://worthtrail.app/pt-pt/guides/multi-account-portfolio/)
- [Registar operações sobre ações e fundos com um assistente de IA](https://worthtrail.app/pt-pt/guides/ai-investment-tracker/)
- [Carteira, desempenho e instantâneos](https://worthtrail.app/pt-pt/mcp/tools/portfolio/)
- [Histórico de versões da carteira e do MCP](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
