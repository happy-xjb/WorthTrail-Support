[HTML](https://worthtrail.app/pt-pt/guides/investment-performance/)

# Compreender o que alterou as suas posições e a sua rentabilidade

O WorthTrail mostra o que detém hoje e como a sua carteira evoluiu ao longo do tempo. O custo inicial e as operações com preço suportam o relatório de custo base; registos diários e fluxos de capital alimentam o calendário de ganhos e a curva de rentabilidade.

## Interpretar uma venda face à posição restante

Considere 10 ações com um custo registado de 100 $ cada. Vende quatro a 110 $ cada, com 2 $ de comissão de venda. Sem outros ajustes, a mais-valia realizada é de 38 $. Restam seis ações: a uma cotação de 110 $, o seu ganho não realizado é de 60 $. As variações posteriores da cotação afetam apenas as seis ações ainda em aberto.

## Onde encontrar os números

- Introduza as unidades e o custo iniciais e registe compras e vendas com os preços e comissões reais. Uma venda apenas em quantidade não permite apurar mais-valias realizadas.
- Abra Desempenho para consultar a repartição de custos, o calendário ou a curva do período. Confirme que o intervalo de datas e o âmbito correspondem à sua análise.
- Através do MCP, consulte `get_cost_basis` para posições com custo e resultados encerrados, ou `get_daily_earnings` para ganhos e perdas diários. Utilize `get_performance` com `range: 1M` para a vista mensal.

## Separar a rentabilidade dos reforços de capital

Um depósito aumenta o saldo da conta, mas o cálculo de rentabilidade ajusta os fluxos de capital. Uma variação do património líquido pode também refletir passivos e oscilações cambiais. Confirme sempre a moeda base, o histórico de preços e o período de análise ao reconciliar valores.

## Perguntas frequentes

### Porque falta um valor de ganho?

Posições sem custo registado continuam a ter valor de mercado, mas o relatório de custos abrange apenas posições com custo. Uma variação de período também pode não aparecer quando ainda não há histórico suficiente.

Verificado com o WorthTrail 1.4.69 para iOS/iPadOS 17+ e macOS 14+.

## Guias relacionados

- [Ver posições em várias corretoras junto do numerário e das dívidas](https://worthtrail.app/pt-pt/guides/multi-account-portfolio/)
- [Registar operações de ações e fundos com um assistente de IA](https://worthtrail.app/pt-pt/guides/ai-investment-tracker/)
- [Carteira, desempenho e instantâneos](https://worthtrail.app/pt-pt/mcp/tools/portfolio/)
- [Histórico de versões](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
