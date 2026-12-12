[HTML](https://worthtrail.app/pt-pt/guides/bulk-investment-transactions/)

# Introduzir um extrato de operações históricas num único lote revisto

Um assistente pode ler um extrato que partilhe, preparar as linhas e chamar a ferramenta nativa de lote do WorthTrail. Uma única aprovação abrange de 1 a 100 linhas. Utilize a importação CSV ou de capturas de ecrã no dispositivo quando tiver apenas uma lista das posições atuais.

## Escolher o ponto de partida certo

Um ficheiro CSV ou uma captura de ecrã da carteira mostra posições, quantidades e custos numa data específica. Utilize a Importação em lote para mapear colunas ou rever as posições reconhecidas localmente. Já uma nota de execução ou extrato da corretora contém execuções datadas e movimentos de numerário. Entregue esse ficheiro a um cliente capaz de o ler e peça uma tabela ordenada por data. O WorthTrail MCP aceita objetos de transação e não dispõe de envio direto de ficheiros de extrato.

## Reconstruir o registo por ordem cronológica

- Comece pelas posições iniciais e pelo numerário efetivamente detido antes da primeira linha. Confirme moedas e etiquetas de conta e verifique no histórico existente se alguma linha já foi registada. Combinar um retrato atual das posições com as mesmas compras históricas duplicaria as unidades.
- Peça ao cliente para ordenar por data e hora da operação e mostrar unidades, preço de execução, comissões, moeda e conta de numerário de liquidação. Separe as linhas não reconhecidas e omita uma linha de comissão independente se esse custo já estiver incluído na operação.
- Envie até 100 linhas para `record_batch_transactions`, que suporta `buy`, `sell`, `cash_change`, `cash_fee`, `cash_interest` e `cash_transfer`. Os dividendos utilizam as ferramentas próprias de dividendos ou reconciliação.
- Compare a pré-visualização com o extrato, aprove todo o lote e confirme as posições e o saldo final de numerário. Mais de 100 linhas requerem várias aprovações. Divida em lotes sucessivos mais pequenos se uma linha depender de uma alteração anterior ainda por gravar.

## Exemplo prático

Um extrato apresenta a compra de cinco unidades de um ETF a 80 $, uma comissão de custódia separada de 2 $ e 4 $ de juros em conta de numerário. Numa posição existente e respetiva conta de numerário, estas linhas tornam-se uma compra liquidada por 400 $, uma comissão em numerário e juros recebidos. A variação esperada do numerário é de −398 $. O cliente submete as linhas pela ordem que confirmou.

## Erros e novas tentativas em segurança

Uma pré-visualização rejeitada indica os índices das linhas com erro e não devolve código de confirmação. Corrija as linhas e peça nova pré-visualização. Em caso de erro ao gravar, o gestor de lote repõe o estado anterior da carteira. Um lote aceite recebe um único ID de alteração para ser anulado em conjunto. Como um tempo limite excedido pode ocultar uma gravação bem-sucedida, verifique sempre as alterações do agente e o histórico de transações antes de voltar a submeter. Esta ferramenta não oferece chave geral anti-duplicado nem garantia de durabilidade em caso de falha entre lotes distintos.

## Perguntas frequentes

### Posso registar operações de há vários anos?

Sim, dentro das regras de datas do registo. Uma operação não pode ser anterior à data de abertura da posição. Reconstrua a posição inicial, confirme as datas e reconcilie cada período do extrato antes de prosseguir.

### Uma única confirmação abrange todo o ficheiro?

Abrange exatamente um lote submetido com parâmetros idênticos. Um ficheiro extenso pode exigir vários lotes ou outras ferramentas, cada um com a sua própria pré-visualização.

Os lotes nativos de transações chegaram ao Mac na versão 1.4.64 e as sessões em rede local no iPhone e iPad na 1.4.65. Regras verificadas para 1.4.69.

## Guias relacionados

- [Registar operações de ações e fundos com um assistente de IA](https://worthtrail.app/pt-pt/guides/ai-investment-tracker/)
- [Transações de investimento e contas de numerário](https://worthtrail.app/pt-pt/mcp/tools/transactions/)
- [Dividendos e reconciliação de extratos](https://worthtrail.app/pt-pt/mcp/tools/income/)
- [Utilizar o Claude Code para consultar a carteira e registar uma operação](https://worthtrail.app/pt-pt/guides/claude-mcp-net-worth-tracker/)
- [Registar operações de ações e fundos com o Codex](https://worthtrail.app/pt-pt/guides/codex-investment-tracking/)
- [Histórico de versões](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
