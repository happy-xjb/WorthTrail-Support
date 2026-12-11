[HTML](https://worthtrail.app/pt-pt/mcp/tools/income/)

# Dividendos e reconciliação de extratos

Dividendos e reconciliação de extratos. Permissões, parâmetros, resultados e exemplos de chamadas. Verificado para v1.4.69. Consulte as [regras sobre permissões, respostas, erros e novas tentativas](https://worthtrail.app/pt-pt/mcp/tools/#protocol).

## Ferramentas desta página

- [`get_dividend_forecast`](https://worthtrail.app/pt-pt/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/pt-pt/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/pt-pt/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/pt-pt/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/pt-pt/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/pt-pt/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/pt-pt/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/pt-pt/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/pt-pt/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/pt-pt/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/pt-pt/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/pt-pt/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém dividendos anunciados e estimados para os próximos doze meses, por mês, pagamento e participação.

Campos de resultado (conforme aplicável) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Esta ferramenta não aceita parâmetros de entrada.

### Exemplo de chamada · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém as definições de reserva de dividendos ao nível da participação e padrão de tag.

Campos de resultado (conforme aplicável) · `basis_tag_group` · `defaults` · `holdings`

Esta ferramenta não aceita parâmetros de entrada.

### Exemplo de chamada · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém quantidades e dinheiro no limite do extrato e diferenças em relação às expectativas fornecidas.

Campos de resultado (conforme aplicável) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- |
| `date` | string Obrigatório | Dia de fecho do extrato, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Opcional | Limite o dinheiro nesta conta; sem etiqueta, incluem os títulos liquidados através da mesma. |
| `expected_cash` | object Opcional | ID da conta para o saldo final esperado. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Opcional | ID do recurso para as unidades finais esperadas. As posições omitidas não são comparadas. additionalProperties = {"type": "number"} |
| `limit` | integer Opcional | O predefinido é 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Opcional | Linhas a ignorar, para a página seguinte. O predefinido é 0. minimum = 0 |
| `start_date` | string Opcional | Primeiro dia de suporte aos lançamentos contabilísticos, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Opcional | Etiqueta de list_tags. |
| `time_zone` | string Opcional | IANA fuso horário, como por exemplo America/New_York. O predefinido é o fuso horário do relatório de portfólio. |

### Exemplo de chamada · tools/call

````
{
  "name": "get_reconciliation",
  "arguments": {
    "date": "2026-06-30",
    "time_zone": "America/New_York",
    "expected_cash": {
      "00000000-0000-4000-8000-000000000002": 500
    }
  }
}
````

## `list_dividend_events`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém eventos de dividendos do fornecedor e valores por unidade de participações.

Campos de resultado (conforme aplicável) · `holdings`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Opcional | Apenas os eventos deste ativo. |

### Exemplo de chamada · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém registos de dividendos paginados por data ex-data, incluindo valores e estado de reserva.

Campos de resultado (conforme aplicável) · `records` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- |
| `asset_id` | string Opcional | Apenas os dividendos deste ativo. |
| `end_date` | string Opcional | Ex-dividendo em ou antes deste dia. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Opcional | O predefinido é 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Linhas a ignorar, para a página seguinte. O predefinido é 0. minimum = 0 |
| `start_date` | string Opcional | Ex-dividendos em ou após este dia. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Opcional |  pending · paid · ignored |

### Exemplo de chamada · tools/call

````
{
  "name": "list_dividends",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 20
  }
}
````

## `record_reconciliation`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: correções de demonstrativos em conjunto. Um batch_id estável permite uma nova tentativa de correspondência. Reutilizá-lo com argumentos diferentes falha.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `batch_id` | string Obrigatório | Extrato único e estável ou ID de correção. |
| `cash_entries` | array[object] Opcional | — |
| `cash_entries[].amount` | number Obrigatório | — |
| `cash_entries[].date` | string Obrigatório | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `cash_entries[].cash_account_id` | string Opcional | Conta à vista para um novo ajuste. |
| `cash_entries[].cash_entry_id` | string Opcional | Ajuste de caixa manual existente para editar. |
| `cash_entries[].note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Opcional | ID único e estável para um novo ajuste. |
| `date` | string Opcional | Dia limite do extrato para pré-visualização do caixa. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Opcional |  Argumentos de dividendos em dinheiro de update_dividend_record, sem confirmação ou accept_provider_revision. |
| `dividends` | array[object] Opcional | — |
| `dividends[].asset_id` | string Obrigatório | Exploração aberta ou fechada. |
| `dividends[].ex_dividend_date` | string Obrigatório | Data ex-dividendo conforme consta do extrato. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Obrigatório |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Obrigatório | Data de pagamento conforme consta no extrato. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Obrigatório | ID de dividendo único e estável. |
| `dividends[].withholding_amount` | number Obrigatório |  minimum = 0 |
| `dividends[].cash_account_id` | string Opcional | Conta de recebimento de dinheiro. Omitir apenas para rendimento. |
| `dividends[].currency` | string Opcional | Moeda do dividendo. Por predefinição, é utilizada a moeda da posição. |
| `dividends[].eligible_quantity` | number Opcional |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Opcional | Ajustes manuais existentes para valores brutos, retenções e taxas, por esta ordem. Omita zero pernas. |
| `dividends[].fees` | number Opcional |  minimum = 0 |
| `dividends[].kind` | string Opcional |  regular · special |
| `dividends[].record_id` | string Opcional | Registo de fornecedor existente para substituir, se necessário. |
| `expected_cash` | object Opcional | ID da conta em dinheiro até ao saldo final esperado. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Opcional | Ignore registos de fornecedores não editados cujo ex-dia seja posterior ao encerramento. Aplica-se a todas as participações, a menos que seja fornecido tag_id. |
| `tag_id` | string Opcional | Restrinja os ativos e contas afetados a esta etiqueta de list_tags. |
| `time_zone` | string Opcional | Instrução IANA fuso horário, como por exemplo America/New_York. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_reconciliation",
  "arguments": {
    "batch_id": "example-june-cash",
    "cash_entries": [
      {
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 5,
        "date": "2026-06-02",
        "reference": "example-cash-01"
      }
    ]
  }
}
````

## `record_statement_dividend`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: um dividendo exato com o valor bruto, retenção na fonte e taxas, substituindo opcionalmente um registo de fornecedor correspondente.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | Exploração aberta ou fechada. |
| `ex_dividend_date` | string Obrigatório | Data ex-dividendo conforme consta do extrato. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Obrigatório |  exclusiveMinimum = 0 |
| `payment_date` | string Obrigatório | Data de pagamento conforme consta no extrato. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Obrigatório | ID de dividendo único e estável. |
| `withholding_amount` | number Obrigatório |  minimum = 0 |
| `cash_account_id` | string Opcional | Conta de recebimento de dinheiro. Omitir apenas para rendimento. |
| `currency` | string Opcional | Moeda do dividendo. Por predefinição, é utilizada a moeda da posição. |
| `eligible_quantity` | number Opcional |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Opcional | Ajustes manuais existentes para valores brutos, retenções e taxas, por esta ordem. Omita zero pernas. |
| `fees` | number Opcional |  minimum = 0 |
| `kind` | string Opcional |  regular · special |
| `record_id` | string Opcional | Registo de fornecedor existente para substituir, se necessário. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_statement_dividend",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "reference": "example-dividend-01",
    "ex_dividend_date": "2026-05-15",
    "payment_date": "2026-06-02",
    "gross_amount": 20,
    "withholding_amount": 3,
    "cash_account_id": "00000000-0000-4000-8000-000000000002"
  }
}
````

## `set_dividend_basis_tag_group`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: selecionar o grupo de etiquetas que determina os padrões de dividendos.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tag_group_id` | string | null Obrigatório | De list_tags; null para nenhum. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: ignorar ou restaurar um registo de dividendos.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `ignored` | boolean Obrigatório | — |
| `record_id` | string Obrigatório | De list_dividends. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "set_dividend_ignored",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "ignored": true
  }
}
````

## `update_dividend_default`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma vista antes de registar a seguinte alteração: alteração das definições de dividendos padrão para uma etiqueta ou participações não marcadas.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- |
| `default_id` | string Obrigatório | Utilize um ID de etiqueta do grupo que determina as definições de dividendos ou o literal untagged. Consulte get_dividend_settings. |
| `cash_accounts` | object Opcional | Código da moeda → ID da conta em dinheiro nessa moeda ou null para a libertar. As moedas deixadas de fora ficam com as deles. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Opcional |  cash · reinvested |
| `update_existing_records` | boolean Opcional | Recalcule também os registos existentes na taxa anterior. O predefinido é false. |
| `withholding_rate` | number | null Opcional | Taxa de imposto retido na fonte como decimal. Utilize null para nenhum imposto retido na fonte. maximum = 1 / minimum = 0 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "update_dividend_default",
  "arguments": {
    "default_id": "untagged",
    "withholding_rate": 0.15
  }
}
````

## `update_dividend_record`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: edição das datas, contabilização ou valores de um dividendo. Os registos de extrato também aceitam valores brutos, retenções e taxas exatas.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `record_id` | string Obrigatório | De list_dividends. |
| `accept_provider_revision` | boolean Opcional | Em vez disso, obtenha os valores mais recentes da fonte de dados; não passe mais nada. |
| `amount_per_unit` | number Opcional | Dividendo por unidade antes de impostos, na moeda do registo. minimum = 0 |
| `cash_account_id` | string | null Opcional | Com dinheiro: conta em dinheiro em que é depositado, na moeda do registo; null regista apenas como receita. Um recibo diferente da definição da posição de investimento aplica-se apenas a este registo. |
| `eligible_quantity` | number Opcional | Unidades qualificadas no dia ex-dividendo. minimum = 0 |
| `fees` | number Opcional | Taxas exatas sobre um dividendo demonstrativo. minimum = 0 |
| `gross_amount` | number Opcional | Dividendo bruto total antes das deduções, exatamente como consta no extrato da corretora. exclusiveMinimum = 0 |
| `payment_date` | string Opcional | O dia do pagamento. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Opcional |  cash · reinvested |
| `reinvested_quantity` | number | null Opcional | Para reinvested, especifique quantas unidades foram compradas com o dividendo. Utilize null para calcular a quantidade a partir do preço de fecho na data de pagamento. exclusiveMinimum = 0 |
| `withholding_amount` | number Opcional | Valor exato do imposto retido sobre o dividendo, tal como consta no extrato da corretora. minimum = 0 |
| `withholding_rate` | number Opcional | Taxa de imposto retido na fonte como decimal, p. 0.1 para 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "update_dividend_record",
  "arguments": {
    "record_id": "00000000-0000-4000-8000-000000000004",
    "payment_date": "2026-06-03"
  }
}
````

## `update_dividend_setting`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: alteração do tratamento dos dividendos ou retenção na fonte para uma posição de investimento.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | Participação com dividendos, a partir de get_dividend_settings. |
| `cash_account_id` | string | null Opcional | À vista: a conta na moeda da posição de investimento; null regista dividendos apenas como rendimento. |
| `receipt_method` | string Opcional |  cash · reinvested |
| `update_existing_records` | boolean Opcional | Recalcule também os registos existentes na taxa anterior. O padrão é false (apenas dividendos futuros). |
| `withholding_rate` | number | null Opcional | Taxa de imposto retido na fonte como decimal. Utilize null para nenhum imposto retido na fonte. maximum = 1 / minimum = 0 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Guias relacionados

- [Referência das ferramentas MCP](https://worthtrail.app/pt-pt/mcp/tools/)
- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Histórico de versões da carteira e do MCP](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
