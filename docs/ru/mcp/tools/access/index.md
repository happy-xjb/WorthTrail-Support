[HTML](https://worthtrail.app/ru/mcp/tools/access/)

# Изменения агентов и резервные копии

Изменения агентов и резервные копии: права доступа, параметры, результаты и примеры вызовов. Проверено для v1.4.69. Изучите [общие правила прав, ответов, ошибок и повторов](https://worthtrail.app/ru/mcp/tools/#protocol).

## Инструменты на этой странице

- [`get_backup_status`](https://worthtrail.app/ru/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/ru/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/ru/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/ru/mcp/tools/access/#upload_backup)

## `get_backup_status`

Чтение · Доступ агентов включён и приложение разблокировано

Возвращает доступность iCloud, время последних резервных копий и статус локальных изменений для ручного резервного копирования.

Поля результата (если применимо) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

Без входных параметров.

### Пример вызова · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Чтение · Доступ агентов включён и приложение разблокировано

Возвращает недавние локальные изменения агентов и возможность их отмены.

Поля результата (если применимо) · `changes`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `limit` | integer Необязательно | По умолчанию 20. maximum = 200 / minimum = 1 |

### Пример вызова · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Запись · разрешение на запись и подтверждение предпросмотра

Показывает предпросмотр отмены подходящего изменения. Сама отмена не создаёт новой обратимой записи в журнале.

Поля результата (если применимо) · `status` · `preview`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `change_id` | string Обязательно | С list_agent_changes. |
| `confirmation` | string Необязательно | Код из предварительной версии этого инструмента. Опустите его, чтобы получить предварительный просмотр. |

### Пример вызова · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Запись · разрешение на запись и подтверждение предпросмотра

Показывает предпросмотр загрузки резервной копии в приватную базу iCloud. Более новая облачная копия может заблокировать загрузку.

Поля результата (если применимо) · `status` · `preview` · `change_id` · `can_undo`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `confirmation` | string Необязательно | Код из предварительной версии этого инструмента. Опустите его, чтобы получить предварительный просмотр. |

### Пример вызова · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Связанные руководства

- [Справочник MCP-инструментов WorthTrail](https://worthtrail.app/ru/mcp/tools/)
- [Просмотр активов и учёт инвестиционных сделок](https://worthtrail.app/ru/mcp/)
- [История версий](https://worthtrail.app/ru/changelog/)

[Скачать в App Store](https://apps.apple.com/app/id6777620163)

Обновлено 2026-12-11
