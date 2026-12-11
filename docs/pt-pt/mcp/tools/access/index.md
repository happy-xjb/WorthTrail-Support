[HTML](https://worthtrail.app/pt-pt/mcp/tools/access/)

# Alterações do agente e cópias de segurança

Alterações do agente e cópias de segurança. Permissões, parâmetros, resultados e exemplos de chamadas. Verificado para v1.4.69. Consulte as [regras sobre permissões, respostas, erros e novas tentativas](https://worthtrail.app/pt-pt/mcp/tools/#protocol).

## Ferramentas desta página

- [`get_backup_status`](https://worthtrail.app/pt-pt/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/pt-pt/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/pt-pt/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/pt-pt/mcp/tools/access/#upload_backup)

## `get_backup_status`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém a disponibilidade iCloud, os carimbos de data e hora de cópia de segurança e o estado de alteração local para a ação de cópia de segurança explícita.

Campos de resultado (conforme aplicável) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Esta ferramenta não aceita parâmetros de entrada.

### Exemplo de chamada · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Leitura · requer acesso de agentes e a aplicação desbloqueada

A resposta contém alterações recentes do agente local e a sua elegibilidade para desfazer.

Campos de resultado (conforme aplicável) · `changes`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- |
| `limit` | integer Opcional | O predefinido é 20. maximum = 200 / minimum = 1 |

### Exemplo de chamada · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: anular uma alteração qualificada. O desfazer em si não cria uma nova entrada de registo reversível.

Campos de resultado (conforme aplicável) · `status` · `preview`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- |
| `change_id` | string Obrigatório | De list_agent_changes. |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Escrita · requer autorização para registar alterações e confirmação da pré-visualização

Esta ferramenta mostra uma pré-visualização antes de registar a seguinte alteração: enviar um backup para a base de dados iCloud privada. Um backup na nuvem mais recente pode impedir o carregamento.

Campos de resultado (conforme aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, padrões e restrições |
| --- | --- | --- | --- | --- |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Guias relacionados

- [Referência das ferramentas MCP](https://worthtrail.app/pt-pt/mcp/tools/)
- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Histórico de versões da carteira e do MCP](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
