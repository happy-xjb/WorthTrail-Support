[HTML](https://worthtrail.app/pt-pt/guides/ai-investment-tracker/)

# Registar operações de ações e fundos com um assistente de IA

Indique a um assistente ligado o que comprou ou vendeu. O WorthTrail calcula o impacto no seu diário de investimento e devolve uma pré-visualização. Cabe-lhe decidir se pretende registar a operação. A posição atualizada surge junto das suas contas de numerário, depósitos a prazo e dívidas no património líquido.

## Começar pela nota de execução

Para uma compra de ações, precisa da posição, da data da operação e do número de títulos. Inclua o preço de execução e a comissão para acompanhar o preço de custo. Num fundo de investimento, utilize as unidades confirmadas e o valor patrimonial líquido (NAV) de execução constantes da confirmação. Um simples débito bancário pode incluir comissões ou corresponder a uma ordem ainda por liquidar.

## De uma frase a uma operação registada

- Ative o Acesso de agentes no WorthTrail e ligue o seu cliente. Peça-lhe para listar as posições e confirme o símbolo, a moeda e a etiqueta de conta. Se for uma posição nova, crie primeiro a posição inicial.
- Para uma posição existente em USD, experimente: «Registe a minha compra de 2 de junho de 10 ações a 125 $, com 1 $ de comissão. Mostre primeiro a pré-visualização.» O agente utiliza `record_buy` com o ID da posição, quantidade, preço, comissão e data. Uma conta de numerário associada tem de estar em USD.
- Verifique o acréscimo de 10 ações e a comissão. Em ações ordinárias com liquidação associada, a saída de numerário é de 1 251 $. Aprove na conversa e o cliente repete a chamada com o código de confirmação. Confira o registo com `list_transactions`.

## Subscrição e resgate de um fundo

Num fundo existente em CNY, «Subscreva 800 unidades confirmadas a um NAV de 1,25, com 2 ¥ de comissão» corresponde a `record_buy`. «Resgate 300 unidades a um NAV de 1,30, comissão de 1 ¥» corresponde a `record_sell`. Indique as datas reais de execução. Pode revê-las separadamente ou pedir uma única pré-visualização em lote. Para vender, é necessário dispor de unidades suficientes na data da operação.

## Perguntas frequentes

### O meu assistente consegue ler uma captura de ecrã?

Depende do cliente e do formato do ficheiro. Peça-lhe para extrair uma tabela de rascunho e assinalar os campos pouco legíveis. O WorthTrail MCP recebe parâmetros estruturados; para criar posições diretamente a partir de imagens, a aplicação dispõe de um importador local de capturas de ecrã no próprio dispositivo.

### Isto envia uma ordem real para o mercado?

Não. A alteração atualiza apenas o seu registo pessoal. As cotações atualizam-se de forma independente. Inícios de sessão em corretoras e envio de ordens não fazem parte deste fluxo.

Os lotes nativos de transações chegaram ao Mac na versão 1.4.64 e as sessões em rede local no iPhone e iPad na 1.4.65. Regras verificadas para 1.4.69.

## Guias relacionados

- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Introduzir um extrato de operações históricas num único lote revisto](https://worthtrail.app/pt-pt/guides/bulk-investment-transactions/)
- [Compreender o que alterou as suas posições e a sua rentabilidade](https://worthtrail.app/pt-pt/guides/investment-performance/)
- [Transações de investimento e contas de numerário](https://worthtrail.app/pt-pt/mcp/tools/transactions/)
- [Histórico de versões](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
