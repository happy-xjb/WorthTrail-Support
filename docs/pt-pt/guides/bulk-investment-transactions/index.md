[HTML](https://worthtrail.app/pt-pt/guides/bulk-investment-transactions/)

# Registar em lote as operações de um extrato da corretora

Um assistente pode ler uma instrução que partilha, preparar linhas e chamar a ferramenta de lote nativa do WorthTrail. Uma aprovação abrange 1–100 linhas. Utilize os importadores de captura de ecrã CSV e no dispositivo quando tiver uma lista dos acervos atuais.

## Escolha o ponto de partida certo

Um acervo CSV ou captura de ecrã fornece posições, quantidades e custos num determinado momento. Utilize Importação em lote para mapear colunas ou rever os acervos reconhecidos localmente. Uma confirmação de negociação ou extrato do corretor executou negociações com datas e movimentos de dinheiro. Forneça esse ficheiro a uma aplicação cliente que o possa ler e solicite uma tabela datada. WorthTrail MCP aceita objetos de transação. Não tem argumento de upload de ficheiro de instruções.

## Reconstrua o livro-caixa por ordem de data

- Comece com as participações iniciais e o dinheiro realmente mantido antes da primeira linha. Combine moedas e etiquetas de conta. Verifique o histórico existente para as linhas já inseridas. Um instantâneo das participações atuais mais as mesmas compras históricas duplicariam as unidades.
- Faça com que a aplicação do cliente classifique por horário de negociação e mostre as unidades, o preço de execução, as taxas, a moeda e a conta de liquidação. Mantenha as linhas não reconhecidas de lado. Omita uma linha de comissão separada se a mesma taxa já estiver numa negociação.
- Envie até 100 linhas para `record_batch_transactions`. Compreende `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` e `cash_transfer`. Os dividendos utilizam ferramentas separadas de dividendos ou de reconciliação.
- Compare a pré-visualização com o extrato, aprove todo o lote e verifique o acervo e o fecho da caixa. Mais de 100 linhas necessitam de múltiplas aprovações. Utilize lotes sucessivos mais pequenos se uma linha depender de uma alteração anterior que ainda não foi registada.

## Exemplo trabalhado

Um extrato lista a compra de cinco unidades ETF por 80 USD, uma taxa de custódia separada de 2 USD e 4 USD de juros em dinheiro. Numa conta existente e correspondente em dinheiro, esta torna-se uma compra liquidada por $400, uma taxa em dinheiro e juros em dinheiro. O troco de caixa esperado é de −$398. A aplicação cliente envia as linhas na ordem que verificou.

## Erros e tentativas seguras

Uma vista rejeitada identifica índices de linha e não devolve qualquer código. Corrija as linhas e volte a visualizar. Num erro de confirmação, o manipulador de lotes restaura o estado anterior do portefólio. Um lote aceite possui um ID de alteração para anular. Um tempo limite pode ocultar um commit bem-sucedido. Verifique as alterações do agente e o histórico de transações antes de enviar novamente. Esta ferramenta não possui uma chave duplicada geral nem uma garantia de durabilidade contra falhas em lotes separados.

## Perguntas frequentes

### Posso entrar em negociações de há vários anos?

Sim, dentro das regras de data do razão. Uma negociação não pode preceder a data de abertura da posição de investimento. Reconstrua a posição inicial, verifique as datas e reconcilie cada período de extrato antes de prosseguir.

### Uma confirmação cobre todo o ficheiro?

Abrange exatamente um lote enviado com os mesmos argumentos. Um ficheiro pode exigir vários lotes ou outras ferramentas, cada uma com a sua própria vista.

Os lotes de transações nativas chegaram ao Mac em 1.4.64. As sessões LAN iPhone e iPad chegaram às 1.4.65. Regras verificadas em 1.4.69.

## Guias relacionados

- [Registar operações sobre ações e fundos com um assistente de IA](https://worthtrail.app/pt-pt/guides/ai-investment-tracker/)
- [Operações de investimento e movimentos de numerário](https://worthtrail.app/pt-pt/mcp/tools/transactions/)
- [Dividendos e reconciliação de extratos](https://worthtrail.app/pt-pt/mcp/tools/income/)
- [Consultar a carteira e registar operações com o Claude Code](https://worthtrail.app/pt-pt/guides/claude-mcp-net-worth-tracker/)
- [Registar operações sobre ações e fundos com o Codex](https://worthtrail.app/pt-pt/guides/codex-investment-tracking/)
- [Histórico de versões da carteira e do MCP](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
