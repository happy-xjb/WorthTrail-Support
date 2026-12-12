[HTML](https://worthtrail.app/pt-pt/mcp/tools/access/)

# Alterações de agentes e cópias de segurança

Alterações de agentes e cópias de segurança: permissões, parâmetros, resultados e exemplos de chamada. Verificado para v1.4.69. Consulte as [regras comuns de permissões, respostas, erros e novas tentativas](https://worthtrail.app/pt-pt/mcp/tools/#protocol).

## Ferramentas nesta página

- [`get_backup_status`](https://worthtrail.app/pt-pt/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/pt-pt/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/pt-pt/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/pt-pt/mcp/tools/access/#upload_backup)

## `get_backup_status`

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Devolve a disponibilidade do iCloud, datas das cópias de segurança e estado das alterações locais para cópia manual.

Campos devolvidos (quando aplicável) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Sem parâmetros de entrada.

### Exemplo de chamada · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Leitura · Acesso de agentes ativado e aplicação desbloqueada

Lista as alterações locais recentes de agentes e a respetiva elegibilidade para anulação.

Campos devolvidos (quando aplicável) · `changes`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza a anulação de uma alteração elegível. A anulação não cria uma nova entrada reversível no registo.

Campos devolvidos (quando aplicável) · `status` · `preview`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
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

Escrita · permissão de registo e pré-visualização confirmada

Pré-visualiza o envio de uma cópia de segurança para a base de dados privada do iCloud. Uma cópia mais recente na nuvem pode impedir o envio.

Campos devolvidos (quando aplicável) · `status` · `preview` · `change_id` · `can_undo`

| Parâmetro | Tipo e obrigatoriedade | Significado, predefinições e restrições |
| --- | --- | --- |
| `confirmation` | string Opcional | O código da visualização desta ferramenta. Omita-o para obter a visualização. |

### Exemplo de chamada · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Guias relacionados

- [Referência de ferramentas MCP WorthTrail](https://worthtrail.app/pt-pt/mcp/tools/)
- [Consultar o património e registar operações de investimento](https://worthtrail.app/pt-pt/mcp/)
- [Histórico de versões](https://worthtrail.app/pt-pt/changelog/)

[Descarregar na App Store](https://apps.apple.com/app/id6777620163)

Atualizado em 2026-12-11
