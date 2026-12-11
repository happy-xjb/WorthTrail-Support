[HTML](https://worthtrail.app/pt-pt/mcp/tools/transactions/)

# Operações de investimento e movimentos de numerário

Operações de investimento e movimentos de numerário. Permissões, parâmetros, resultados e exemplos de chamadas. Verificado para v1.4.69. Consulte as [regras sobre permissões, respostas, erros e novas tentativas](https://worthtrail.app/pt-pt/mcp/tools/#protocol).

## Ferramentas desta página

- [`correct_holding`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/pt-pt/mcp/tools/transactions/#update_transaction)

## `correct_holding`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: uma correção datada para a quantidade real mantida ou o seu custo informado pelo corretor.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- |
| `asset_id` | string Obrigatório | Uma participação, de list_positions. |
| `average_cost` | number Opcional | Custo médio por unidade na moeda do ativo. minimum = 0 |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `diluted_cost` | number Opcional | Custo diluído por unidade na moeda do ativo, em vez de average_cost. minimum = 0 |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `quantity` | number Opcional | Número total de unidades efetivamente detidas na data especificada. Se for omitido, a quantidade permanece inalterada e apenas o custo é corrigido. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "correct_holding",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 20,
    "average_cost": 125
  }
}
````

## `delete_transaction`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta apresenta uma pré-visualização antes de registar a seguinte alteração: remoção de um registo de participação, caixa ou passivo elegível e recálculo do seu saldo. Esta exclusão não pode ser anulada.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obrigatório | De list_transactions ou list_liability_transactions. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém um cronograma paginado de todo o portefólio, filtrado por data, participação, passivo, categoria ou tipo.

Campos de resultado (conforme aplicável) · `records` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `asset_id` | string Opcional | Apenas os registos que envolvam este ativo, abertos ou fechados. |
| `category` | string Opcional |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string Opcional | Neste dia ou antes. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string Opcional |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string Opcional | Apenas registos envolvendo esta responsabilidade. |
| `limit` | integer Opcional | O predefinido é 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Linhas a ignorar, para a página seguinte. O predefinido é 0. minimum = 0 |
| `start_date` | string Opcional | Neste dia ou depois. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemplo de chamada · tools/call

````
{
  "name": "list_history",
  "arguments": {
    "start_date": "2026-06-01",
    "end_date": "2026-06-30"
  }
}
````

## `list_transactions`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém negociações e correções para uma participação ou entradas para uma conta em dinheiro, incluindo IDs de registo.

Campos de resultado (conforme aplicável) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | Uma conta à ordem ou em dinheiro aberta ou fechada, de list_positions ou list_closed_positions. |
| `limit` | integer Opcional | O predefinido é 50. maximum = 500 / minimum = 1 |

### Exemplo de chamada · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Verifica as transações 1–100 pela ordem fornecida. O resultado contém uma visualização para cada linha, ou validation_failed. O lote inteiro utiliza uma confirmação e produz uma entrada no registo de alterações do agente.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `items` | array[object] Obrigatório | Lista de transações por ordem de execução. Cada linha requer type (cash_change, cash_interest, cash_fee, cash_transfer, buy ou sell) e os parâmetros da ferramenta individual correspondente. Omita confirmation dentro de cada linha. maxItems = 100 / minItems = 1 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_batch_transactions",
  "arguments": {
    "items": [
      {
        "type": "buy",
        "asset_id": "00000000-0000-4000-8000-000000000001",
        "quantity": 5,
        "price": 80,
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "date": "2026-06-02"
      },
      {
        "type": "cash_fee",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 2,
        "date": "2026-06-03"
      },
      {
        "type": "cash_interest",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 4,
        "date": "2026-06-04"
      }
    ]
  }
}
````

## `record_buy`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Mostra uma pré-visualização de uma compra de ações ou de uma subscrição confirmada de unidades de fundos numa posição existente. Especifique o preço de execução ao registar taxas ou ao liquidar através de uma conta à ordem na mesma moeda.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | A holding, de list_positions. |
| `quantity` | number Obrigatório | Unidades negociadas. exclusiveMinimum = 0 |
| `cash_account_id` | string Opcional | Conta opcional em dinheiro na mesma moeda que paga uma compra ou recebe uma venda. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `fee` | number Opcional | Taxa de transação opcional (comissão/imposto) na moeda da posição de investimento. Adiciona base de custo de compra e saída de caixa; subtrai ao ganho realizado de venda e aos rendimentos em dinheiro. Requer preço. minimum = 0 |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `price` | number Opcional | Preço facultativo por unidade na moeda da posição de investimento. Sem ele, a posição de investimento altera-se, mas o seu custo médio não, e uma venda não regista qualquer ganho realizado. Obrigatório com cash_account_id. minimum = 0 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_buy",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 10,
    "price": 125,
    "fee": 1,
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "date": "2026-06-02T10:30:00-04:00"
  }
}
````

## `record_cash_change`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: um depósito ou levantamento em dinheiro na moeda da conta. Utilize um valor assinado.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obrigatório | Valor assinado na moeda da conta. |
| `cash_account_id` | string Obrigatório | ID da conta em dinheiro. Utilize list_positions e selecione um registo com kind = cash. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_cash_change",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 500
  }
}
````

## `record_cash_fee`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: uma despesa de investimento independente deduzida do caixa. Forneça um valor de taxa positivo.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obrigatório | Valor positivo da taxa na moeda da conta. exclusiveMinimum = 0 |
| `cash_account_id` | string Obrigatório | ID da conta à qual a taxa é deduzida. Utilize list_positions e selecione um registo com kind = cash. |
| `asset_id` | string Opcional | A retenção opcional desta taxa está relacionada (por exemplo, com uma taxa de custódia de ADR). |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_cash_fee",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 2
  }
}
````

## `record_cash_interest`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta apresenta uma pré-visualização antes de registar a seguinte variação: juros positivos creditados em dinheiro e incluídos nos rendimentos de investimento.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obrigatório | Valor de juro positivo na moeda da conta. exclusiveMinimum = 0 |
| `cash_account_id` | string Obrigatório | ID da conta creditada com juros. Utilize list_positions e selecione um registo com kind = cash. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_cash_interest",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 4
  }
}
````

## `record_cash_transfer`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: transferência de dinheiro vinculada ou FX pernas e comissão. O destino do fornecimento prossegue para FX.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obrigatório | Valor que sai da conta de origem na moeda de origem. exclusiveMinimum = 0 |
| `from_cash_account_id` | string Obrigatório | A conta que o dinheiro sai. |
| `to_cash_account_id` | string Obrigatório | A conta em que o dinheiro chega. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `fee` | number Opcional | Transferência opcional ou comissão FX paga na moeda da conta de taxas. Conta como despesa de investimento e desfaz-se atomicamente com a transferência. minimum = 0 |
| `fee_account` | string Opcional | A conta cobrou a taxa. Para a conversão de moeda, o predefinido é destination. Para transferências na mesma moeda o padrão é source. source · destination |
| `fee_cash_account_id` | string Opcional | Conta opcional em dinheiro de terceiros para pagar a taxa (por exemplo, USD comissão numa exchange de HKD→CNY). Substitui o fee_account. |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `received_amount` | number Opcional | Valor que chega à conta de destino na sua moeda. Obrigatório para trocas de moedas cruzadas; omitir (ou igualar o valor) para transferências na mesma moeda. exclusiveMinimum = 0 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_cash_transfer",
  "arguments": {
    "from_cash_account_id": "00000000-0000-4000-8000-000000000002",
    "to_cash_account_id": "00000000-0000-4000-8000-000000000003",
    "amount": 100,
    "received_amount": 720
  }
}
````

## `record_corporate_action`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: um desdobramento, um agrupamento ou uma emissão de bónus numa participação elegível utilizando a data ex e o índice.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | Uma participação listada, de list_positions. |
| `denominator` | integer Obrigatório | Número de ações antes da ação corporativa: 1 para um desdobramento de 3 para 1, 5 para um grupamento inverso de 1 para 5 ou 10 para 2 ações bónus por 10 detidas. Deve ser diferente de numerator. minimum = 1 |
| `ex_date` | string Obrigatório | A data ex (YYYY-MM-DD) em que a divisão ou emissão de bónus entra em vigor. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer Obrigatório | Ações pós-ação (por exemplo, 3 para uma divisão inversa de 3 para 1, 1 para uma divisão inversa de 1 para 5, 12 para bónus de 10 para 2). minimum = 1 |
| `kind` | string Opcional | Tipo de ação corporativa opcional. O predefinido é split se numerator > denominator, caso contrário, reverse_split. split · reverse_split · bonus_issue |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_corporate_action",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "ex_date": "2026-06-02",
    "numerator": 3,
    "denominator": 1
  }
}
````

## `record_sell`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Mostra uma pré-visualização de venda de unidades de participação ou resgate de unidades de participação do fundo. A quantidade não pode exceder as unidades mantidas. Se especificar o preço de execução e o custo for conhecido, a ferramenta calculará o ganho ou a perda realizada.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | A holding, de list_positions. |
| `quantity` | number Obrigatório | Unidades negociadas. exclusiveMinimum = 0 |
| `cash_account_id` | string Opcional | Conta opcional em dinheiro na mesma moeda que paga uma compra ou recebe uma venda. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `fee` | number Opcional | Taxa de transação opcional (comissão/imposto) na moeda da posição de investimento. Adiciona base de custo de compra e saída de caixa; subtrai ao ganho realizado de venda e aos rendimentos em dinheiro. Requer preço. minimum = 0 |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `price` | number Opcional | Preço facultativo por unidade na moeda da posição de investimento. Sem ele, a posição de investimento altera-se, mas o seu custo médio não, e uma venda não regista qualquer ganho realizado. Obrigatório com cash_account_id. minimum = 0 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_sell",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 3,
    "price": 130,
    "fee": 1
  }
}
````

## `record_unit_yield`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: rendimentos recebidos como unidades de participação adicionais.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | Uma participação, de list_positions. |
| `quantity` | number Obrigatório | Unidades recebidas. exclusiveMinimum = 0 |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_unit_yield",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 0.5
  }
}
````

## `update_cash_transaction`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: edição de uma entrada de dinheiro suportada ou transferência FX ligada. Os campos válidos dependem do seu tipo.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obrigatório | Um ID de entrada de dinheiro de list_transactions. |
| `amount` | number Opcional | Novo valor na moeda da entrada. Para manualAdjustment, utilize um valor com sinal. Para openingBalance, utilize zero ou um valor positivo. As transferências e câmbios exigem um valor positivo. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `fee` | number | null Opcional | Apenas para transferências ou FX trocas: novo valor da taxa na moeda da conta de taxas; null ou 0 remove a taxa anexa. minimum = 0 |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `received_amount` | number Opcional | Apenas para trocas entre moedas FX: novo valor recebido na moeda de destino. exclusiveMinimum = 0 |
| `sent_amount` | number Opcional | Apenas para trocas entre moedas FX: novo valor enviado na moeda de origem. exclusiveMinimum = 0 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "update_cash_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "amount": 480
  }
}
````

## `update_transaction`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: edição de uma operação, retenção de correção ou rendimento unitário. Os campos editáveis dependem do tipo de registo.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `transaction_id` | string Obrigatório | Uma correção de compra, venda ou manutenção, de list_transactions. |
| `action` | string Opcional | Se for omitido, será mantida a direção comercial existente. Omita este campo para uma correção de posição. buy · sell |
| `average_cost` | number | null Opcional | O custo médio por unidade de uma correção de holding; null deixa para ser acertado pelo preço de mercado. Apenas para uma correção da posição de investimento. minimum = 0 |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `fee` | number | null Opcional | Taxa de transação na moeda do ativo; null ou 0 limpa. O predefinido é a taxa atual. Não para uma correção da posição de investimento. minimum = 0 |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `price` | number | null Opcional | Preço por unidade na moeda do ativo; null limpa. O predefinido é o preço atual. Não para uma correção da posição de investimento. minimum = 0 |
| `quantity` | number Opcional | As unidades de uma operação (acima de zero) ou a posição de investimento que uma correção define. O padrão é o atual. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "update_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "quantity": 4,
    "price": 120
  }
}
````

## Guias relacionados

- [Referência das ferramentas MCP](https://worthtrail.app/pt-pt/mcp/tools/)
- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Histórico de versões da carteira e do MCP](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
