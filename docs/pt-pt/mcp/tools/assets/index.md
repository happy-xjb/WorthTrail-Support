[HTML](https://worthtrail.app/pt-pt/mcp/tools/assets/)

# Posições, contas e etiquetas

Posições, contas e etiquetas: permissões, parâmetros, resultados e exemplos de chamada. Verificado para v1.4.69. Consulte as [regras comuns de permissões, respostas, erros e novas tentativas](https://worthtrail.app/pt-pt/mcp/tools/#protocol).

## Ferramentas nesta página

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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a criação de uma conta de numerário com saldo inicial e moeda. Devolve asset_id ao confirmar.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `balance` | number Obrigatório | Saldo nessa moeda. |
| `currency` | string Obrigatório | Código de moeda ISO, como CNY ou USD. |
| `name` | string Obrigatório | Nome da conta. maxLength = 100 / minLength = 1 |
| `date` | string Opcional | Data e hora: ISO 8601 (hora local sem desvio horário) ou YYYY-MM-DD para o meio-dia desse dia. Predefinido: agora. Não pode estar no futuro. |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a criação de um ativo avaliado manualmente. Devolve asset_id ao confirmar.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `currency` | string Obrigatório | Código de moeda ISO. |
| `name` | string Obrigatório | Nome do ativo. maxLength = 100 / minLength = 1 |
| `price` | number Obrigatório | Valor atual por unidade. exclusiveMinimum = 0 |
| `quantity` | number Obrigatório | Unidades mantidas; 1 para um único item. exclusiveMinimum = 0 |
| `average_cost` | number Opcional | Custo opcional por unidade. minimum = 0 |
| `date` | string Opcional | Data e hora: ISO 8601 (hora local sem desvio horário) ou YYYY-MM-DD para o meio-dia desse dia. Predefinido: agora. Não pode estar no futuro. |
| `notes` | string Opcional | Notas opcionais apresentadas em WorthTrail. maxLength = 500 |
| `symbol` | string Opcional | Código curto opcional; por predefinição utiliza o nome. maxLength = 20 |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a abertura de uma posição cotada a partir de um resultado de pesquisa, assinalando símbolos já existentes. Devolve asset_id ao confirmar.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `quantity` | number Obrigatório | Unidades mantidas. exclusiveMinimum = 0 |
| `result_id` | string Obrigatório | De search_assets, como yahooFinance-ETN. |
| `allow_duplicate` | boolean Opcional | O predefinido é false, que recusa uma listagem já mantida. true acrescenta uma posição separada da mesma listagem, como noutra conta. |
| `average_cost` | number Opcional | Custo médio opcional por unidade na moeda do ativo. Sem ele, nenhum custo ou ganho é rastreado. Obrigatório com cash_account_id, onde é o preço de compra. minimum = 0 |
| `cash_account_id` | string Opcional | Conta de numerário opcional na mesma moeda que pagou. |
| `date` | string Opcional | Quando começou a manter o ativo: ISO 8601 ou YYYY-MM-DD ao meio-dia, hora local. Por predefinição, é agora. |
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

Escrita · permissão de registo e pré-visualização confirmada

Valida até 50 posições cotadas de abertura. Ao confirmar devolve asset_ids; uma pré-visualização rejeitada devolve status rejected com detalhes e sem código.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `items` | array[object] Obrigatório |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number Obrigatório | Unidades mantidas. exclusiveMinimum = 0 |
| `items[].result_id` | string Obrigatório | De search_assets, como yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean Opcional | O predefinido é false, que recusa uma listagem já mantida. true acrescenta uma posição separada da mesma listagem, como noutra conta. |
| `items[].average_cost` | number Opcional | Custo médio opcional por unidade na moeda do ativo. Sem ele, nenhum custo ou ganho é rastreado. Obrigatório com cash_account_id, onde é o preço de compra. minimum = 0 |
| `items[].cash_account_id` | string Opcional | Conta de numerário opcional na mesma moeda que pagou. |
| `items[].date` | string Opcional | Quando começou a manter o ativo: ISO 8601 ou YYYY-MM-DD ao meio-dia, hora local. Por predefinição, é agora. |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza o encerramento total de uma posição, com liquidação opcional em numerário. A data de encerramento tem de ser compatível com operações anteriores.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `asset_id` | string Obrigatório | Uma posição aberta (não em dinheiro ou depósito a prazo), de list_positions. |
| `cash_account_id` | string Opcional | Conta de numerário opcional na mesma moeda que recebe os rendimentos. |
| `date` | string Opcional | Data e hora: ISO 8601 (hora local sem desvio horário) ou YYYY-MM-DD para o meio-dia desse dia. Predefinido: agora. Não pode estar no futuro. |
| `fee` | number Opcional | Taxa de transação opcional para fecho da posição, na moeda dessa posição. minimum = 0 |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `price` | number Opcional | Preço por unidade; por predefinição é o preço atual. minimum = 0 |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a eliminação permanente de uma posição, conta de numerário ou depósito a prazo e de todo o seu histórico.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a eliminação de um preço manual identificado pelo ativo e ID de registo.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a eliminação de um grupo e a remoção das suas etiquetas em posições e passivos. Operação irreversível.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve o histórico de preços e os IDs de registo de um ativo avaliado manualmente.

Campos devolvidos (quando aplicável) · `asset` · `currency` · `current_price` · `prices`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Lista posições encerradas e depósitos a prazo liquidados com data de encerramento e resultado realizado disponível.

Campos devolvidos (quando aplicável) · `positions` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve o histórico paginado de ativos e passivos eliminados e registos associados.

Campos devolvidos (quando aplicável) · `records` · `next_offset`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve grupos de etiquetas, nomes e IDs para agrupamento por conta ou outro critério.

Campos devolvidos (quando aplicável) · `groups`

Sem parâmetros de entrada.

### Exemplo de chamada · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza o registo de um preço unitário manual numa data. A avaliação mais recente pode definir o preço atual.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `asset_id` | string Obrigatório | Um ativo avaliado manualmente, de list_positions. |
| `price` | number Obrigatório | Valor por unidade na moeda do ativo. exclusiveMinimum = 0 |
| `date` | string Opcional | O dia, YYYY-MM-DD. Por predefinição, é hoje; não pode ser no futuro ou antes da adição do ativo. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a criação ou edição de um grupo de etiquetas e a ordem das respetivas etiquetas.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve instrumentos de mercado correspondentes e IDs de resultado. Fonte e moeda refinam a pesquisa.

Campos devolvidos (quando aplicável) · `results`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `query` | string Obrigatório | Um símbolo ou nome, como AAPL, D ou 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string Opcional | Filtro de moeda opcional para os resultados da pesquisa. |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a alteração do nome, etiquetas, nota ou data de adição de uma posição.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `asset_id` | string Obrigatório | De list_positions. |
| `added_date` | string Opcional | Quando começou a manter o ativo (início do saldo de uma conta de numerário), ISO 8601 ou YYYY-MM-DD (meio-dia, hora local). Pode mover-se mais cedo ou mais tarde apenas até à sua primeira negociação ou entrada em dinheiro. Movê-lo não move a negociação que abriu a posição; altere isso com update_transaction. |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a edição de uma posição encerrada com recálculo da mais-valia realizada e do movimento de numerário associado.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `asset_id` | string Obrigatório | Uma posição fechada, de list_closed_positions. |
| `date` | string Opcional | Data e hora: ISO 8601 (hora local sem desvio horário) ou YYYY-MM-DD para o meio-dia desse dia. Predefinido: agora. Não pode estar no futuro. |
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

- [Referência de ferramentas MCP WorthTrail](https://worthtrail.app/pt-pt/mcp/tools/)
- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Histórico de versões](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
