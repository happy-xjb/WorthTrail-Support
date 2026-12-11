[HTML](https://worthtrail.app/pt-pt/mcp/tools/plans/)

# Dívidas, depósitos a prazo e planos periódicos

Dívidas, depósitos a prazo e planos periódicos. Permissões, parâmetros, resultados e exemplos de chamadas. Verificado para v1.4.69. Consulte as [regras sobre permissões, respostas, erros e novas tentativas](https://worthtrail.app/pt-pt/mcp/tools/#protocol).

## Ferramentas desta página

- [`add_liability`](https://worthtrail.app/pt-pt/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/pt-pt/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/pt-pt/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/pt-pt/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/pt-pt/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/pt-pt/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/pt-pt/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/pt-pt/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/pt-pt/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/pt-pt/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/pt-pt/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/pt-pt/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/pt-pt/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/pt-pt/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/pt-pt/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/pt-pt/mcp/tools/plans/#update_liability)

## `add_liability`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: criação de um passivo no seu saldo inicial e moeda.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- |
| `balance` | number Obrigatório | Montante devido (0 é permitido para cartão de crédito ou linha de crédito liquidado). minimum = 0 |
| `currency` | string Obrigatório | Código de moeda ISO. |
| `name` | string Obrigatório | Nome do passivo. maxLength = 100 / minLength = 1 |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `notes` | string Opcional | Notas opcionais apresentadas em WorthTrail. maxLength = 500 |
| `tags` | object Opcional | Tags opcionais como {"tag group": "tag"}, por nome ou id de list_tags; null limpa um grupo e os grupos deixados de fora mantêm a sua etiqueta. Um grupo ou tag que ainda não existe é criado primeiro com save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "add_liability",
  "arguments": {
    "name": "Loan",
    "currency": "USD",
    "balance": 10000
  }
}
````

## `delete_liability`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: eliminação definitiva de um passivo, o seu histórico de transações e plano de reembolso automático.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Obrigatório | De list_liabilities. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém o saldo do passivo e registos de reembolsos, aumentos e correções.

Campos de resultado (conforme aplicável) · `liability` · `balance` · `state` · `transactions`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `liability_id` | string Obrigatório | De list_liabilities. |
| `limit` | integer Opcional | O predefinido é 50. maximum = 500 / minimum = 1 |

### Exemplo de chamada · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém ocorrências paginadas de planos de investimento e de reembolso.

Campos de resultado (conforme aplicável) · `runs` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `end_date` | string Opcional | Vencimento em ou antes deste dia. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Opcional | O predefinido é 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Linhas a ignorar, para a página seguinte. O predefinido é 0. minimum = 0 |
| `plan_id` | string Opcional | Só este plano é executado, a partir de list_recurring_plans. |
| `plan_kind` | string Opcional |  investment · repayment |
| `start_date` | string Opcional | Vencimento em ou após este dia. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemplo de chamada · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém planos de investimento e de reembolso, incluindo opcionalmente planos encerrados.

Campos de resultado (conforme aplicável) · `plans`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `include_ended` | boolean Opcional | Liste também os planos encerrados. O predefinido é false. |

### Exemplo de chamada · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém eventos de ciclo de vida de depósito paginados, incluindo juros e liquidação.

Campos de resultado (conforme aplicável) · `events` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- |
| `asset_id` | string Opcional | Apenas os eventos deste depósito. |
| `limit` | integer Opcional | O predefinido é 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Linhas a ignorar, para a página seguinte. O predefinido é 0. minimum = 0 |

### Exemplo de chamada · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém detalhes sobre depósitos a prazo, capital, taxas, vencimento e liquidação.

Campos de resultado (conforme aplicável) · `term_deposits`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- |
| `include_closed` | boolean Opcional | Enumere também os depósitos vencidos, sacados e renovados. O predefinido é false. |

### Exemplo de chamada · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: abertura de depósito a prazo. Forneça um prazo ou data de vencimento e uma taxa anual fracionada.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- |
| `annual_rate` | number Obrigatório | Taxa anual nominal como fração: 0.0215 é 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string Obrigatório | Código de moeda ISO. |
| `name` | string Obrigatório | Nome do produto. maxLength = 100 / minLength = 1 |
| `principal` | number Obrigatório |  exclusiveMinimum = 0 |
| `at_maturity` | string Opcional | O predefinido é confirm_manually: WorthTrail pede ao utilizador para confirmar o valor. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string Opcional | Conta de dinheiro opcional de onde vem o capital. |
| `institution` | string Opcional | Banco ou fornecedor opcional. maxLength = 100 |
| `interest_destination` | string Opcional | Escolha onde o pagamento dos juros será creditado. Para cash_account, especifique payout_cash_account_id. O predefinido é add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string Opcional | O predefinido é at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string Opcional |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string Opcional | Notas opcionais apresentadas em WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string Opcional | Conta à ordem que recebe juros e pagamento no vencimento. |
| `start_date` | string Opcional | YYYY-MM-DD; o padrão é hoje. Não pode estar no futuro. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object Opcional | Tags opcionais como {"tag group": "tag"}, por nome ou id de list_tags; null limpa um grupo e os grupos deixados de fora mantêm a sua etiqueta. Um grupo ou tag que ainda não existe é criado primeiro com save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer Opcional |  maximum = 18250 / minimum = 1 |
| `term_months` | integer Opcional |  maximum = 600 / minimum = 1 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "open_term_deposit",
  "arguments": {
    "name": "Six-month deposit",
    "currency": "USD",
    "principal": 1000,
    "annual_rate": 0.02,
    "term_months": 6
  }
}
````

## `record_liability_increase`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: aumentar um passivo existente num valor positivo.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obrigatório | Valor acrescentado à dívida. exclusiveMinimum = 0 |
| `liability_id` | string Obrigatório | Um passivo ativo, de list_liabilities. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_liability_increase",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 250
  }
}
````

## `record_liability_repayment`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: um reembolso e financiamento opcional de uma conta em dinheiro.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Obrigatório | Valor reembolsado; não mais do que o devido. exclusiveMinimum = 0 |
| `liability_id` | string Obrigatório | Um passivo ativo, de list_liabilities. |
| `cash_account_id` | string Opcional | Conta de dinheiro opcional da qual sai o reembolso. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_liability_repayment",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200
  }
}
````

## `save_investment_plan`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: um plano de investimento novo ou atualizado. Os novos planos exigem a posição de investimento e um valor ou montante.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `amount` | number Opcional | Dinheiro por compra ou unidades com fixed_quantity. Necessário para um novo plano. exclusiveMinimum = 0 |
| `amount_mode` | string Opcional | Invista uma quantia fixa de dinheiro (padrão) ou compre um número fixo de unidades. fixed_amount · fixed_quantity |
| `asset_id` | string Opcional | A posição para comprar, de list_positions. Necessário para um novo plano. |
| `cash_account_id` | string Opcional | Conta à ordem opcional na mesma moeda que paga; null remove-o durante a edição. |
| `day_of_month` | integer Opcional | Mensalmente; um mês mais curto utiliza o seu último dia. O predefinido é o dia da data de início. maximum = 31 / minimum = 1 |
| `end_date` | string | null Opcional | Último dia opcional, YYYY-MM-DD; null remove-o durante a edição. |
| `fixed_price` | number Opcional | Compre sempre por esse preço, em vez do preço de mercado. Obrigatório para ativos avaliados manualmente. exclusiveMinimum = 0 |
| `frequency` | string Opcional | Necessário para um novo plano. daily · weekly · biweekly · monthly |
| `plan_id` | string Opcional | Plano opcional para edição, de list_recurring_plans. |
| `start_date` | string Opcional | Primeiro dia, YYYY-MM-DD; hoje ou mais tarde. O padrão é hoje para um novo plano. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Opcional | Hora local HH:mm. O predefinido é 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Opcional | 1 é domingo… 7 é sábado, semanal e quinzenalmente. O predefinido é o dia da semana da data de início. maximum = 7 / minimum = 1 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "save_investment_plan",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "amount": 100,
    "frequency": "monthly"
  }
}
````

## `save_repayment_plan`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: um plano de reembolso novo ou atualizado. Os novos planos exigem um passivo e um valor.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `allows_negative_cash` | boolean Opcional | Continue a pagar quando a conta em dinheiro estiver abaixo de zero. O predefinido é false. |
| `amount` | number Opcional | Valor reembolsado de cada vez. Necessário para um novo plano. exclusiveMinimum = 0 |
| `cash_account_id` | string Opcional | Conta à ordem opcional na mesma moeda que paga; null remove-o durante a edição. |
| `day_of_month` | integer Opcional | Mensalmente; um mês mais curto utiliza o seu último dia. O predefinido é o dia da data de início. maximum = 31 / minimum = 1 |
| `end_date` | string | null Opcional | Último dia opcional, YYYY-MM-DD; null remove-o durante a edição. |
| `frequency` | string Opcional | Necessário para um novo plano. daily · weekly · biweekly · monthly |
| `liability_id` | string Opcional | De list_liabilities. Necessário para um novo plano. |
| `plan_id` | string Opcional | Plano opcional para edição, de list_recurring_plans. |
| `start_date` | string Opcional | Primeiro dia, YYYY-MM-DD; hoje ou mais tarde. O padrão é hoje para um novo plano. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string Opcional | Hora local HH:mm. O predefinido é 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer Opcional | 1 é domingo… 7 é sábado, semanal e quinzenalmente. O predefinido é o dia da semana da data de início. maximum = 7 / minimum = 1 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "save_repayment_plan",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200,
    "frequency": "monthly"
  }
}
````

## `set_liability_balance`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: uma correção no saldo efetivamente devido.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `balance` | number Obrigatório | O valor devido nessa data. minimum = 0 |
| `liability_id` | string Obrigatório | De list_liabilities. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "set_liability_balance",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "balance": 8500
  }
}
````

## `set_plan_state`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: pausar, retomar ou terminar um plano recorrente.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `plan_id` | string Obrigatório | De list_recurring_plans. |
| `state` | string Obrigatório |  paused · active · ended |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "set_plan_state",
  "arguments": {
    "plan_id": "00000000-0000-4000-8000-000000000007",
    "state": "paused"
  }
}
````

## `settle_term_deposit`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: vencimento ou levantamento antecipado. Para uma retirada parcial, especifique quanto capital será retirado.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | O depósito é de asset_id, de list_term_deposits. |
| `kind` | string Obrigatório |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string Opcional | Conta opcional em dinheiro na mesma moeda que recebe o dinheiro. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `fee` | number Opcional |  minimum = 0 |
| `interest` | number Opcional | Montante dos juros pagos no momento da liquidação do depósito a prazo. minimum = 0 |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `penalty` | number Opcional | Penalização de levantamento antecipado, se houver. minimum = 0 |
| `principal` | number Opcional | Diretor afastado; o padrão é tudo isso. Obrigatório para partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "settle_term_deposit",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "kind": "partial_withdrawal",
    "principal": 100
  }
}
````

## `update_liability`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: edição do nome, data de início, notas ou tags de um passivo.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `liability_id` | string Obrigatório | De list_liabilities. |
| `name` | string Opcional | Novo nome. maxLength = 100 / minLength = 1 |
| `notes` | string Opcional | Notas opcionais apresentadas em WorthTrail. maxLength = 500 |
| `start_date` | string Opcional | Hora de início do saldo de abertura: ISO 8601 (hora local sem deslocação) ou YYYY-MM-DD para o meio-dia. Omitir para manter o início atual. Não pode ser posterior a agora, à primeira entrada subsequente ou ao início de qualquer plano de reembolso automático. |
| `tags` | object Opcional | Tags opcionais como {"tag group": "tag"}, por nome ou id de list_tags; null limpa um grupo e os grupos deixados de fora mantêm a sua etiqueta. Um grupo ou tag que ainda não existe é criado primeiro com save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## Guias relacionados

- [Referência das ferramentas MCP](https://worthtrail.app/pt-pt/mcp/tools/)
- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Histórico de versões da carteira e do MCP](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
