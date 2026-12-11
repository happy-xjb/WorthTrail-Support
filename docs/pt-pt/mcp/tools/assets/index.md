[HTML](https://worthtrail.app/pt-pt/mcp/tools/assets/)

# Posições, contas e etiquetas

Posições, contas e etiquetas. Permissões, parâmetros, resultados e exemplos de chamadas. Verificado para v1.4.69. Consulte as [regras sobre permissões, respostas, erros e novas tentativas](https://worthtrail.app/pt-pt/mcp/tools/#protocol).

## Ferramentas desta página

- [`add_cash_account`](https://worthtrail.app/pt-pt/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/pt-pt/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/pt-pt/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/pt-pt/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/pt-pt/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/pt-pt/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/pt-pt/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/pt-pt/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/pt-pt/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/pt-pt/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/pt-pt/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/pt-pt/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/pt-pt/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/pt-pt/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/pt-pt/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/pt-pt/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/pt-pt/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: uma conta à ordem com saldo inicial e moeda. Um commit retorna asset_id.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- |
| `balance` | number Obrigatório | Saldo nessa moeda. |
| `currency` | string Obrigatório | Código de moeda ISO, como CNY ou USD. |
| `name` | string Obrigatório | Nome da conta. maxLength = 100 / minLength = 1 |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `notes` | string Opcional | Notas opcionais apresentadas em WorthTrail. maxLength = 500 |
| `tags` | object Opcional | Tags opcionais como {"tag group": "tag"}, por nome ou id de list_tags; null limpa um grupo e os grupos deixados de fora mantêm a sua etiqueta. Um grupo ou tag que ainda não existe é criado primeiro com save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "add_cash_account",
  "arguments": {
    "name": "Broker A cash",
    "currency": "USD",
    "balance": 2500
  }
}
````

## `add_manual_asset`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: criação de um ativo avaliado manualmente. A resposta contém asset_id no commit.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `currency` | string Obrigatório | Código de moeda ISO. |
| `name` | string Obrigatório | Nome do ativo. maxLength = 100 / minLength = 1 |
| `price` | number Obrigatório | Valor atual por unidade. exclusiveMinimum = 0 |
| `quantity` | number Obrigatório | Unidades mantidas; 1 para um único item. exclusiveMinimum = 0 |
| `average_cost` | number Opcional | Custo opcional por unidade. minimum = 0 |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `notes` | string Opcional | Notas opcionais apresentadas em WorthTrail. maxLength = 500 |
| `symbol` | string Opcional | Código curto opcional; o padrão é o nome. maxLength = 20 |
| `tags` | object Opcional | Tags opcionais como {"tag group": "tag"}, por nome ou id de list_tags; null limpa um grupo e os grupos deixados de fora mantêm a sua etiqueta. Um grupo ou tag que ainda não existe é criado primeiro com save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "add_manual_asset",
  "arguments": {
    "name": "Property",
    "currency": "USD",
    "quantity": 1,
    "price": 200000
  }
}
````

## `add_market_asset`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: abrir uma posição entre aspas de um resultado de pesquisa, incluindo correspondências de símbolos existentes. A resposta contém asset_id no commit.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `quantity` | number Obrigatório | Unidades mantidas. exclusiveMinimum = 0 |
| `result_id` | string Obrigatório | De search_assets, como yahooFinance-ETN. |
| `allow_duplicate` | boolean Opcional | O predefinido é false, que recusa uma listagem já mantida. true acrescenta uma posição separada da mesma listagem, como noutra conta. |
| `average_cost` | number Opcional | Custo médio opcional por unidade na moeda do ativo. Sem ele, nenhum custo ou ganho é rastreado. Obrigatório com cash_account_id, onde é o preço de compra. minimum = 0 |
| `cash_account_id` | string Opcional | Conta em dinheiro opcional na mesma moeda que pagou. |
| `date` | string Opcional | Quando começou a manter o ativo: ISO 8601 ou YYYY-MM-DD ao meio-dia, hora local. O padrão é agora. |
| `fee` | number Opcional | Taxa opcional de transação de abertura na moeda do ativo. Adiciona à base de custo inicial e de saída de caixa. Requer average_cost. minimum = 0 |
| `name` | string Opcional | Nome opcional para mostrar em vez do nome do mercado. maxLength = 100 |
| `notes` | string Opcional | Notas opcionais apresentadas em WorthTrail. maxLength = 500 |
| `tags` | object Opcional | Tags opcionais como {"tag group": "tag"}, por nome ou id de list_tags; null limpa um grupo e os grupos deixados de fora mantêm a sua etiqueta. Um grupo ou tag que ainda não existe é criado primeiro com save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "add_market_asset",
  "arguments": {
    "result_id": "yahooFinance-ETN",
    "quantity": 5,
    "average_cost": 80
  }
}
````

## `add_market_assets`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Verifica antes de registar até 50 as posições de abertura cotadas. Um commit bem-sucedido retorna asset_ids. Uma vista rejeitada devolve o estado rejeitado com detalhes do item e sem código.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `items` | array[object] Obrigatório |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Obrigatório | Unidades mantidas. exclusiveMinimum = 0 |
| `items[].result_id` | string Obrigatório | De search_assets, como yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Opcional | O predefinido é false, que recusa uma listagem já mantida. true acrescenta uma posição separada da mesma listagem, como noutra conta. |
| `items[].average_cost` | number Opcional | Custo médio opcional por unidade na moeda do ativo. Sem ele, nenhum custo ou ganho é rastreado. Obrigatório com cash_account_id, onde é o preço de compra. minimum = 0 |
| `items[].cash_account_id` | string Opcional | Conta em dinheiro opcional na mesma moeda que pagou. |
| `items[].date` | string Opcional | Quando começou a manter o ativo: ISO 8601 ou YYYY-MM-DD ao meio-dia, hora local. O padrão é agora. |
| `items[].fee` | number Opcional | Taxa opcional de transação de abertura na moeda do ativo. Adiciona à base de custo inicial e de saída de caixa. Requer average_cost. minimum = 0 |
| `items[].name` | string Opcional | Nome opcional para mostrar em vez do nome do mercado. maxLength = 100 |
| `items[].notes` | string Opcional | Notas opcionais apresentadas em WorthTrail. maxLength = 500 |
| `items[].tags` | object Opcional | Tags opcionais como {"tag group": "tag"}, por nome ou id de list_tags; null limpa um grupo e os grupos deixados de fora mantêm a sua etiqueta. Um grupo ou tag que ainda não existe é criado primeiro com save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "add_market_assets",
  "arguments": {
    "items": [
      {
        "result_id": "yahooFinance-ETN",
        "quantity": 5,
        "average_cost": 80
      }
    ]
  }
}
````

## `close_position`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: fecho de toda a posição, opcionalmente liquidação em dinheiro. A sua data de fecho deve acomodar negociações anteriores.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | Uma posição aberta (não em dinheiro ou depósito a prazo), de list_positions. |
| `cash_account_id` | string Opcional | Conta opcional em dinheiro na mesma moeda que recebe os rendimentos. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `fee` | number Opcional | Taxa de transação opcional para fecho da posição, na moeda dessa posição. minimum = 0 |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `price` | number Opcional | Preço por unidade; o padrão é o preço atual. minimum = 0 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "close_position",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 130
  }
}
````

## `delete_asset`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: exclusão permanente de uma posição de investimento, conta à ordem ou depósito e o seu histórico.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | De list_positions. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: eliminação de um preço manual identificado pelo seu ID de ativo e de registo.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | O ativo avaliado manualmente. |
| `record_id` | string Obrigatório | De list_asset_prices. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "delete_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "record_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `delete_tag_group`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: eliminação de um grupo e remoção das suas etiquetas de coleções e passivos. Isto não pode ser desfeito.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- |
| `group_id` | string Obrigatório | De list_tags. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém o histórico de preços e os IDs de registo para um ativo avaliado manualmente.

Campos de resultado (conforme aplicável) · `asset` · `currency` · `current_price` · `prices`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | Um ativo avaliado manualmente, de list_positions. |

### Exemplo de chamada · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém posições fechadas e depósitos liquidados com datas de fecho e resultados realizados disponíveis.

Campos de resultado (conforme aplicável) · `positions` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- |
| `end_date` | string Opcional | Encerra até este dia. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Opcional | O predefinido é 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Opcional | Linhas a ignorar, para a página seguinte. O predefinido é 0. minimum = 0 |
| `start_date` | string Opcional | Encerra a partir deste dia. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### Exemplo de chamada · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém um histórico paginado dos ativos e passivos eliminados e registos associados.

Campos de resultado (conforme aplicável) · `records` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- |
| `limit` | integer Opcional | O predefinido é 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Opcional | Linhas a ignorar, para a página seguinte. O predefinido é 0. minimum = 0 |

### Exemplo de chamada · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém grupos de etiquetas, nomes de etiquetas e IDs de conta ou outro agrupamento.

Campos de resultado (conforme aplicável) · `groups`

Esta ferramenta não aceita parâmetros de entrada.

### Exemplo de chamada · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: um preço unitário manual numa data. A avaliação mais recente pode definir o preço atual.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | Um ativo avaliado manualmente, de list_positions. |
| `price` | number Obrigatório | Valor por unidade na moeda do ativo. exclusiveMinimum = 0 |
| `date` | string Opcional | O dia, YYYY-MM-DD. O padrão é hoje; não pode ser no futuro ou antes da adição do ativo. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_asset_price",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "price": 205000
  }
}
````

## `save_tag_group`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: criação ou alteração de um grupo de etiquetas e das suas etiquetas ordenadas.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- |
| `name` | string Obrigatório | Nome do grupo, como por exemplo Conta ou Risco. maxLength = 50 / minLength = 1 |
| `tags` | array[string] Obrigatório | As etiquetas do grupo, por ordem. maxItems = 50 / minItems = 1 |
| `group_id` | string Opcional | Grupo opcional para editar, de list_tags. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "save_tag_group",
  "arguments": {
    "name": "Broker",
    "tags": [
      "Broker A",
      "Broker B"
    ]
  }
}
````

## `search_assets`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém instrumentos de mercado correspondentes e IDs de resultados. A origem e a moeda restringem a pesquisa.

Campos de resultado (conforme aplicável) · `results`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- |
| `query` | string Obrigatório | Um símbolo ou nome, como AAPL, D ou 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Opcional | Filtro de moeda opcional nos resultados da pesquisa. |
| `source` | string Opcional | Filtro de fonte de dados opcional para pesquisar apenas essa fonte. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### Exemplo de chamada · tools/call

````
{
  "name": "search_assets",
  "arguments": {
    "query": "AAPL",
    "currency": "USD"
  }
}
````

## `update_asset`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: alteração do nome, tags, nota ou data de adição de uma posição de investimento.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | De list_positions. |
| `added_date` | string Opcional | Quando começou a manter o ativo (início do saldo de uma conta em dinheiro), ISO 8601 ou YYYY-MM-DD (meio-dia, hora local). Pode mover-se mais cedo ou mais tarde apenas até à sua primeira negociação ou entrada em dinheiro. Movê-lo não move a negociação que abriu a posição; altere isso com update_transaction. |
| `name` | string Opcional | Novo nome. Para um ativo de mercado, uma string vazia remete para o nome do mercado. maxLength = 100 |
| `notes` | string Opcional | Notas opcionais apresentadas em WorthTrail. maxLength = 500 |
| `tags` | object Opcional | Tags opcionais como {"tag group": "tag"}, por nome ou id de list_tags; null limpa um grupo e os grupos deixados de fora mantêm a sua etiqueta. Um grupo ou tag que ainda não existe é criado primeiro com save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "update_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "name": "Broker A holding"
  }
}
````

## `update_closing_record`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: editar uma posição fechada e recalcular o ganho realizado e o caixa ligado.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | Uma posição fechada, de list_closed_positions. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `fee` | number | null Opcional | Taxa de transação de fecho atualizada na moeda da posição; passe null para limpar. Aplica-se apenas quando existe uma negociação de fecho. minimum = 0 |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `price` | number Opcional | Preço de fecho unitário atualizado na moeda da posição. minimum = 0 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## Guias relacionados

- [Referência das ferramentas MCP](https://worthtrail.app/pt-pt/mcp/tools/)
- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Histórico de versões da carteira e do MCP](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
