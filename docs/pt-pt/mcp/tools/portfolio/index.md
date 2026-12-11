[HTML](https://worthtrail.app/pt-pt/mcp/tools/portfolio/)

# Carteira, desempenho e instantâneos

Carteira, desempenho e instantâneos. Permissões, parâmetros, resultados e exemplos de chamadas. Verificado para v1.4.69. Consulte as [regras sobre permissões, respostas, erros e novas tentativas](https://worthtrail.app/pt-pt/mcp/tools/#protocol).

## Ferramentas desta página

- [`create_snapshot`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/pt-pt/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: guardar o instantâneo manual de hoje, substituindo um registo manual anterior de hoje.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: eliminação por IDs de instantâneo. Não pode ser anulado. O histórico automático pode ser recarregado.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- |
| `snapshot_ids` | array[string] Obrigatório | IDs de list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "delete_snapshots",
  "arguments": {
    "snapshot_ids": [
      "00000000-0000-4000-8000-000000000004"
    ]
  }
}
````

## `get_allocation`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém os ativos e passivos dos membros, o valor líquido e os pesos para cada etiqueta num grupo, incluindo os itens não marcados.

Campos de resultado (conforme aplicável) · `tag_group` · `total_assets` · `groups`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `tag_group_id` | string Obrigatório | De list_tags. |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |

### Exemplo de chamada · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém quantidades datadas, preços, custo, valor e dividendos pendentes para um ativo aberto, fechado ou excluído.

Campos de resultado (conforme aplicável) · `asset_id` · `days` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | De list_positions, list_closed_positions ou um instantâneo. |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |
| `end_date` | string Opcional | Último dia, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Opcional | O predefinido é 500. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Linhas a ignorar, para a página seguinte. O predefinido é 0. minimum = 0 |
| `start_date` | string Opcional | Primeiro dia, inclusive. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemplo de chamada · tools/call

````
{
  "name": "get_asset_history",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "limit": 30
  }
}
````

## `get_cost_basis`

Leitura · requer acesso de agentes e a aplicação desbloqueada

Lista o custo e o valor de mercado das posições com custo de compra registado, os seus ganhos ou perdas realizados e não realizados e os ganhos ou perdas de posições fechadas.

Campos de resultado (conforme aplicável) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |

### Exemplo de chamada · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém períodos de calendário com o rendimento, o retorno e o valor final, incluindo opcionalmente as contribuições.

Campos de resultado (conforme aplicável) · `period` · `scope` · `periods` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- |
| `asset_id` | string Opcional | Utilizado quando scope = asset. |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |
| `end_date` | string Opcional | Apenas períodos que se iniciem neste dia ou antes dele. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean Opcional | Enumere também com que cada ativo e passivo contribuiu. Até 400 períodos por chamada. |
| `limit` | integer Opcional | O predefinido é 400. maximum = 5000 / minimum = 1 |
| `offset` | integer Opcional | Linhas a ignorar, para a página seguinte. O predefinido é 0. minimum = 0 |
| `period` | string Opcional | Valor por defeito: day. day · week · month · year |
| `scope` | string Opcional | O predefinido é net_worth. Para asset, forneça asset_id para uma posição aberta ou fechada. Para tag, forneça tag_group_id. Para selecionar uma única etiqueta neste grupo, forneça também tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Opcional | Apenas períodos que se iniciem neste dia ou após este dia. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Opcional | Utilizado quando scope = tag. Recupere o ID com list_tags. |
| `tag_id` | string Opcional | Quando scope = tag, especifique o ID de uma etiqueta no grupo ou omita este campo para selecionar todo o grupo. |

### Exemplo de chamada · tools/call

````
{
  "name": "get_daily_earnings",
  "arguments": {
    "period": "month",
    "include_contributions": true,
    "limit": 12
  }
}
````

## `get_data_status`

Leitura · requer acesso de agentes e a aplicação desbloqueada

Mostra a situação dos preços de mercado, as fontes de dados de mercado ativadas, as lacunas nos dados históricos e o progresso no preenchimento dessas lacunas.

Campos de resultado (conforme aplicável) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Esta ferramenta não aceita parâmetros de entrada.

### Exemplo de chamada · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Leitura · requer acesso de agentes e a aplicação desbloqueada

Mostra o rebaixamento atual e máximo e as datas de pico, vale e recuperação para cada declínio.

Campos de resultado (conforme aplicável) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `range` | string Obrigatório | 1W, 1M, 3M, 6M e 1Y terminam agora; MTD e YTD iniciam-se no mês ou no ano; ALL cobre toda a história; CUSTOM necessita de start_date e end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Opcional | Utilizado quando scope = asset. |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |
| `end_date` | string Opcional | Último dia de um intervalo de CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Opcional | Devolver também o levantamento de cada dia. O predefinido é false. |
| `scope` | string Opcional | O predefinido é net_worth. Para asset, forneça asset_id para uma posição aberta ou fechada. Para tag, forneça tag_group_id. Para selecionar uma única etiqueta neste grupo, forneça também tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Opcional | Primeiro dia de um intervalo CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Opcional | Utilizado quando scope = tag. Recupere o ID com list_tags. |
| `tag_id` | string Opcional | Quando scope = tag, especifique o ID de uma etiqueta no grupo ou omita este campo para selecionar todo o grupo. |

### Exemplo de chamada · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

Leitura · requer acesso de agentes e a aplicação desbloqueada

Mostra as taxas de câmbio em relação ao dólar norte-americano e à moeda base e identifica a sua origem. Especifique uma data para recuperar as taxas de câmbio históricas armazenadas.

Campos de resultado (conforme aplicável) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `date` | string Opcional | Um dia passado; as suas taxas de registo diário. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemplo de chamada · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém FIRE pressupostos, âmbito, meta, rendimento passivo e estimativas de progresso.

Campos de resultado (conforme aplicável) · `settings` · `counted_scope` · `counted` · `passive_income`

Esta ferramenta não aceita parâmetros de entrada.

### Exemplo de chamada · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Leitura · requer acesso de agentes e a aplicação desbloqueada

Apresenta o património líquido, os ativos, as dívidas, o número de posições e o resultado das posições com custo de aquisição registado.

Campos de resultado (conforme aplicável) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |

### Exemplo de chamada · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

Leitura · requer acesso de agentes e a aplicação desbloqueada

Mostra as avaliações inicial e final, a variação do valor e o retorno do investimento. Se os dados históricos forem insuficientes, alguns campos poderão ser null. Para CUSTOM, especifique ambas as datas.

Campos de resultado (conforme aplicável) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- |
| `range` | string Obrigatório | 1W, 1M, 3M, 6M e 1Y terminam agora; MTD e YTD iniciam-se no mês ou no ano; ALL cobre toda a história; CUSTOM necessita de start_date e end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Opcional | Utilizado quando scope = asset. |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |
| `curve` | string Opcional | Utilize value (padrão) para traçar o valor total das posições selecionadas. Utilize earnings para traçar o lucro ou prejuízo acumulado desde o primeiro dia. value · earnings |
| `end_date` | string Opcional | Último dia de um intervalo de CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Opcional | Devolver também todos os pontos do gráfico. O predefinido é false. |
| `scope` | string Opcional | O predefinido é net_worth. Para asset, forneça asset_id para uma posição aberta ou fechada. Para tag, forneça tag_group_id. Para selecionar uma única etiqueta neste grupo, forneça também tag_id. net_worth · total_assets · asset · tag |
| `start_date` | string Opcional | Primeiro dia de um intervalo CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string Opcional | Utilizado quando scope = tag. Recupere o ID com list_tags. |
| `tag_id` | string Opcional | Quando scope = tag, especifique o ID de uma etiqueta no grupo ou omita este campo para selecionar todo o grupo. |

### Exemplo de chamada · tools/call

````
{
  "name": "get_performance",
  "arguments": {
    "range": "1M",
    "include_points": true
  }
}
````

## `get_snapshot_detail`

Leitura · requer acesso de agentes e a aplicação desbloqueada

Mostra as posições, dívidas pendentes e taxas de câmbio no instantâneo selecionado, as fontes dos seus preços e se os seus dados estão completos.

Campos de resultado (conforme aplicável) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |
| `date` | string Opcional | Um dia; o seu registo diário é usado. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string Opcional | Um registo de list_snapshot_records. |

### Exemplo de chamada · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém o capital próprio datado, os valores dos ativos e passivos e a contagem de dias de origem. max_points controla a amostragem.

Campos de resultado (conforme aplicável) · `currency` · `day_count` · `points`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |
| `end_date` | string Opcional | Último dia, inclusive. O padrão é hoje. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Opcional | O predefinido é 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Opcional | Primeiro dia, inclusive. O padrão é o registo mais antigo. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemplo de chamada · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém o saldo total do passivo na moeda de relato e registos de passivos individuais.

Campos de resultado (conforme aplicável) · `currency` · `total` · `liabilities`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |

### Exemplo de chamada · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Leitura · requer acesso de agentes e a aplicação desbloqueada

Lista as posições de investimento abertas e as contas à vista com os seus IDs, moedas originais, quantidades, avaliações, custos, pesos de carteira e etiquetas. Utilize currency para selecionar a moeda para reportar valores.

Campos de resultado (conforme aplicável) · `currency` · `as_of` · `positions`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- |
| `category` | string Opcional | Apenas cargos desta categoria. `custom` cobre o dinheiro, os depósitos e os ativos avaliados manualmente. stock · bond · option · future · fund · crypto · custom |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |

### Exemplo de chamada · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém identificadores de registos datados e fontes para detalhes ou eliminação de instantâneos.

Campos de resultado (conforme aplicável) · `currency` · `records`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `end_date` | string Opcional | Último dia, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Opcional | O predefinido é 100. maximum = 500 / minimum = 1 |
| `start_date` | string Opcional | Primeiro dia, YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemplo de chamada · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: troca da moeda de relatório da carteira.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- |
| `currency` | string Obrigatório | Código de moeda ISO 4217, como USD ou CNY. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: uma alteração nas premissas FIRE. Utilize os gastos anuais na moeda base e nas taxas como frações.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `annual_contribution` | number | null Opcional | Adicionado a cada ano, na moeda base; null é automático (o que veio de fora nos últimos doze meses). minimum = 0 |
| `annual_spending` | number Opcional | Gastos anuais na moeda base. exclusiveMinimum = 0 |
| `birth_year` | integer | null Opcional | Com plan_to_age, planeie para essa idade; ambos null planear apenas pela taxa de levantamento. |
| `expected_return` | number Opcional | Retorno anual em fração, apenas para projeção. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean Opcional | Conte os dividendos dos próximos doze meses como rendimentos passivos. |
| `include_interest` | boolean Opcional | Conte os juros dos depósitos a prazo dos próximos doze meses como rendimentos passivos. |
| `plan_to_age` | integer | null Opcional | Idade alvo para a projeção financeira. Deve exceder a idade atual. |
| `withdrawal_rate` | number Opcional | Taxa de levantamento em formato decimal. A regra dos 4% corresponde a 0.04. Pode escolher 0.03, 0.035, 0.04 ou outra taxa. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## Guias relacionados

- [Referência das ferramentas MCP](https://worthtrail.app/pt-pt/mcp/tools/)
- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Histórico de versões da carteira e do MCP](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
