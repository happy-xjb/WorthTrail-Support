[HTML](https://worthtrail.app/pt-pt/mcp/tools/options/)

# Contratos de opções e liquidação

Contratos de opções e liquidação. Permissões, parâmetros, resultados e exemplos de chamadas. Verificado para v1.4.69. Consulte as [regras sobre permissões, respostas, erros e novas tentativas](https://worthtrail.app/pt-pt/mcp/tools/#protocol).

## Ferramentas desta página

- [`add_option_position`](https://worthtrail.app/pt-pt/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/pt-pt/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/pt-pt/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/pt-pt/mcp/tools/options/#search_option_chain)

## `add_option_position`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: uma posição longa ou curta de um resultado de pesquisa ou termos de contrato fornecidos. A resposta contém asset_id.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- |
| `premium` | number Obrigatório | Prémio de execução por ação na moeda do contrato. minimum = 0 |
| `quantity` | integer Obrigatório | Número inteiro diferente de zero de contratos. Positivo = comprado (comprar para abrir), negativo = vendido (vender para abrir). |
| `cash_account_id` | string Opcional | Conta opcional em dinheiro na mesma moeda. Pagamentos longos (quantidade × prémio × multiplicador + taxa); short recebe (|qty| × premium × multiplicador − taxa). |
| `currency` | string Opcional | Código ISO da moeda do contrato ao introduzir manualmente. O predefinido é USD. |
| `current_price` | number Opcional | Prémio de opção atual opcional por ação para contratos celebrados manualmente ou retrospetivamente. Por defeito, a ferramenta utiliza o valor premium. minimum = 0 |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `expiration` | string Opcional | Data de validade YYYY-MM-DD (obrigatória quando result_id é omitido). Datas anteriores são permitidas para preenchimento histórico. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number Opcional | Comissão/taxa de abertura opcional na moeda do contrato. minimum = 0 |
| `multiplier` | number Opcional | Multiplicador de contrato (ações por contrato) ao introduzir manualmente. O predefinido é 100. exclusiveMinimum = 0 |
| `name` | string Opcional | Substituição opcional do nome de visualização. maxLength = 100 |
| `notes` | string Opcional | Notas opcionais apresentadas em WorthTrail. maxLength = 500 |
| `result_id` | string Opcional | De search_option_chain para contratos monitorizados pelo mercado ao vivo. Omitir ao introduzir campos de contrato manualmente. |
| `side` | string Opcional | Utilize call para uma opção de compra ou put para uma opção de venda. Obrigatório se omitir result_id. call · put |
| `strike` | number Opcional | Preço de exercício por ação (obrigatório quando result_id é omitido). exclusiveMinimum = 0 |
| `tags` | object Opcional | Tags opcionais como {"tag group": "tag"}, por nome ou id de list_tags; null limpa um grupo e os grupos deixados de fora mantêm a sua etiqueta. Um grupo ou tag que ainda não existe é criado primeiro com save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string Opcional | Símbolo subjacente (obrigatório quando result_id é omitido), p. AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "add_option_position",
  "arguments": {
    "underlying": "AAPL",
    "expiration": "2027-01-15",
    "side": "put",
    "strike": 100,
    "currency": "USD",
    "quantity": -1,
    "premium": 2
  }
}
````

## `record_option_assignment`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta apresenta uma pré-visualização antes de registar a seguinte alteração: cessão ou exercício, entrega subjacente e liquidação financeira opcional. Combine a direção subjacente e do contrato.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | A posição da opção aberta, de list_positions. |
| `adjust_stock_cost_by_premium` | boolean Opcional | Ao comprar ações, inclua o prémio líquido da opção na base de custo das ações (convenção IBKR) e defina o P&L realizado da opção como 0. O predefinido é true. |
| `cash_account_id` | string Opcional | Conta opcional em dinheiro na mesma moeda que paga as ações adquiridas ou recebe o produto da venda. |
| `create_manual_underlying` | boolean Opcional | Defina como true para criar uma participação acionista avaliada manualmente (sem fonte de dados de mercado) ao comprar ações sem underlying_asset_id ou underlying_result_id. O predefinido é false. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `kind` | string Opcional | O predefinido é assignment para posições curtas de opções e exercise para posições longas de opções. assignment · exercise |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `stock_fee` | number Opcional | Comissão opcional no troço de entrega de stock. minimum = 0 |
| `underlying_asset_id` | string Opcional | Participação aberta existente das ações subjacentes para adicionar ou vender ações. Obrigatório na venda de ações; ao comprar ações, passe um de underlying_asset_id, underlying_result_id ou create_manual_underlying: true. |
| `underlying_result_id` | string Opcional | De search_assets, utilizado na compra de ações, cria uma nova posição de ações rastreada pelo mercado (troca exata e fonte de dados). |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_option_assignment",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "kind": "assignment",
    "underlying_asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_option_expiration`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: fechar uma opção expirada sem valor, opcionalmente com cobrança de taxa.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `asset_id` | string Obrigatório | A posição da opção aberta, de list_positions. |
| `date` | string Opcional | Quando aconteceu: ISO 8601 (hora local se não houver deslocação) ou YYYY-MM-DD para o meio-dia desse dia. O padrão é agora. Não pode estar no futuro. |
| `fee` | number Opcional | Taxa opcional de vencimento/liquidação na moeda do contrato. minimum = 0 |
| `note` | string Opcional | Nota opcional apresentada em WorthTrail. maxLength = 500 |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "record_option_expiration",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000008",
    "fee": 1
  }
}
````

## `search_option_chain`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém maturidades de opções e contratos correspondentes para um subjacente, com IDs de resultados de pesquisa.

Campos de resultado (conforme aplicável) · `underlying` · `expirations` · `contracts`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `underlying` | string Obrigatório | Símbolo subjacente, como AMD, KO, META ou AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string Opcional | Data de validade opcional (YYYY-MM-DD). Omita a lista de expirações disponíveis e a cadeia mais próxima. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number Opcional | Filtro opcional de preço máximo de exercício. minimum = 0 |
| `min_strike` | number Opcional | Filtro de preço de exercício mínimo opcional. minimum = 0 |
| `side` | string Opcional | Para filtrar os contratos de opções, utilize call ou put. call · put |
| `source` | string Opcional | Fonte de dados de opção. O predefinido é yahooFinance. yahooFinance · webull |

### Exemplo de chamada · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## Guias relacionados

- [Referência das ferramentas MCP](https://worthtrail.app/pt-pt/mcp/tools/)
- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Histórico de versões da carteira e do MCP](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
