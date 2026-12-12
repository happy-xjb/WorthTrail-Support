[HTML](https://worthtrail.app/pt-pt/mcp/tools/portfolio/)

# Carteira, desempenho e instantâneos

Carteira, desempenho e instantâneos: permissões, parâmetros, resultados e exemplos de chamada. Verificado para v1.4.69. Consulte as [regras comuns de permissões, respostas, erros e novas tentativas](https://worthtrail.app/pt-pt/mcp/tools/#protocol).

## Ferramentas nesta página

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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a gravação de um instantâneo manual para hoje, substituindo qualquer instantâneo manual anterior do mesmo dia.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a eliminação de instantâneos por ID. Operação irreversível; o histórico automático pode voltar a ser preenchido.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve ativos, passivos, valor líquido e pesos de cada etiqueta num grupo, incluindo elementos sem etiqueta.

Campos devolvidos (quando aplicável) · `tag_group` · `total_assets` · `groups`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve quantidades, preços, custo, valor e dividendos pendentes por data de um ativo aberto, encerrado ou eliminado.

Campos devolvidos (quando aplicável) · `asset_id` · `days` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Lista posições com custo registado, respetivo custo, valor de mercado, resultados realizados e não realizados, além de ganhos de posições encerradas.

Campos devolvidos (quando aplicável) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |

### Exemplo de chamada · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve períodos de calendário com ganhos, rentabilidade e valor final, incluindo opcionalmente a contribuição de cada ativo e passivo.

Campos devolvidos (quando aplicável) · `period` · `scope` · `periods` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve o estado das cotações, fontes ativas, lacunas históricas e progresso de preenchimento.

Campos devolvidos (quando aplicável) · `quotes` · `incomplete_history_days` · `price_history_gaps`

Sem parâmetros de entrada.

### Exemplo de chamada · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve o drawdown atual e máximo e cada período de queda com datas de pico, mínimo e recuperação.

Campos devolvidos (quando aplicável) · `current_drawdown` · `maximum_drawdown` · `declines`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `range` | string Obrigatório | 1W, 1M, 3M, 6M e 1Y terminam agora; MTD e YTD iniciam-se no mês ou no ano; ALL cobre toda a história; CUSTOM necessita de start_date e end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Opcional | Utilizado quando scope = asset. |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |
| `end_date` | string Opcional | Último dia de um intervalo de CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean Opcional | Devolve também o drawdown de cada dia. Predefinido: false. |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve taxas de câmbio por USD e na moeda base com indicação da fonte. Indique uma data para consultar taxas arquivadas.

Campos devolvidos (quando aplicável) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `date` | string Opcional | Uma data passada; utiliza as taxas de câmbio do registo diário desse dia. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemplo de chamada · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve pressupostos FIRE, âmbito, objetivo, rendimento passivo e estimativas de progresso.

Campos devolvidos (quando aplicável) · `settings` · `counted_scope` · `counted` · `passive_income`

Sem parâmetros de entrada.

### Exemplo de chamada · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve património líquido, ativos, passivos, contagens e resultados das posições com preço de custo registado.

Campos devolvidos (quando aplicável) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve valores inicial e final, variação e rentabilidade do investimento. Com histórico insuficiente, alguns campos podem ser null. CUSTOM requer ambas as datas.

Campos devolvidos (quando aplicável) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `range` | string Obrigatório | 1W, 1M, 3M, 6M e 1Y terminam agora; MTD e YTD iniciam-se no mês ou no ano; ALL cobre toda a história; CUSTOM necessita de start_date e end_date. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string Opcional | Utilizado quando scope = asset. |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |
| `curve` | string Opcional | value (predefinido) apresenta o valor do âmbito; earnings apresenta ganhos e perdas acumulados desde o primeiro dia, como no gráfico de lucros e perdas. value · earnings |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve posições, dívidas, taxas de câmbio, origem das cotações e integridade de um instantâneo específico.

Campos devolvidos (quando aplicável) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |
| `date` | string Opcional | Uma data; é utilizado o registo diário desse dia. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve valores datados de património líquido, ativos e passivos e o número de dias de origem. max_points limita o número de pontos devolvidos.

Campos devolvidos (quando aplicável) · `currency` · `day_count` · `points`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |
| `end_date` | string Opcional | Último dia, inclusive. Por predefinição, é hoje. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer Opcional | O predefinido é 120. maximum = 20000 / minimum = 2 |
| `start_date` | string Opcional | Primeiro dia, inclusive. Por predefinição, é o registo mais antigo. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve o saldo total de passivos na moeda de relatório e cada registo individual de passivo.

Campos devolvidos (quando aplicável) · `currency` · `total` · `liabilities`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `currency` | string Opcional | Código de moeda ISO para reportar valores. O predefinido é a moeda base do utilizador. |

### Exemplo de chamada · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Lista posições abertas e contas de numerário com IDs, moeda original, unidades, valores, custos, pesos e etiquetas. O parâmetro currency define a moeda de relatório.

Campos devolvidos (quando aplicável) · `currency` · `as_of` · `positions`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Lista identificadores e fontes dos instantâneos datados para consulta detalhada ou eliminação.

Campos devolvidos (quando aplicável) · `currency` · `records`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a alteração da moeda de relatório da carteira.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza uma alteração aos pressupostos FIRE. Indique as despesas anuais na moeda base e as taxas como frações decimais.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

- [Referência de ferramentas MCP WorthTrail](https://worthtrail.app/pt-pt/mcp/tools/)
- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Histórico de versões](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
