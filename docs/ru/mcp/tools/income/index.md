[HTML](https://worthtrail.app/ru/mcp/tools/income/)

# Дивиденды и сверка выписок

Дивиденды и сверка выписок: права доступа, параметры, результаты и примеры вызовов. Проверено для v1.4.69. Изучите [общие правила прав, ответов, ошибок и повторов](https://worthtrail.app/ru/mcp/tools/#protocol).

## Инструменты на этой странице

- [`get_dividend_forecast`](https://worthtrail.app/ru/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/ru/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/ru/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/ru/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/ru/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/ru/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/ru/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/ru/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/ru/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/ru/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/ru/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/ru/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

Чтение · Доступ агентов включён и приложение разблокировано

Возвращает объявленные и прогнозные дивиденды на ближайшие 12 месяцев по месяцам, выплатам и позициям.

Поля результата (если применимо) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

Без входных параметров.

### Пример вызова · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

Чтение · Доступ агентов включён и приложение разблокировано

Возвращает настройки учёта дивидендов на уровне позиций и тегов по умолчанию.

Поля результата (если применимо) · `basis_tag_group` · `defaults` · `holdings`

Без входных параметров.

### Пример вызова · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

Чтение · Доступ агентов включён и приложение разблокировано

Возвращает количества и остатки денежных средств на дату отсечки выписки, а также расхождения с ожидаемыми значениями.

Поля результата (если применимо) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `date` | string Обязательно | Заключительный день заявления включительно. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string Необязательно | Ограничить наличные на этом счете; без тега, включают ценные бумаги, расчеты через который осуществляются через него. |
| `expected_cash` | object Необязательно | Идентификатор аккаунта для ожидаемого конечного баланса. additionalProperties = {"type": "number"} |
| `expected_quantities` | object Необязательно | Идентификатор актива для ожидаемых конечных единиц. Пропущенные позиции остаются несравненными. additionalProperties = {"type": "number"} |
| `limit` | integer Необязательно | По умолчанию 200. maximum = 2000 / minimum = 1 |
| `offset` | integer Необязательно | Строки, которые нужно пропустить, для следующей страницы. По умолчанию 0. minimum = 0 |
| `start_date` | string Необязательно | Первый день поддержки записей в книге учета включительно. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string Необязательно | Тег из list_tags. |
| `time_zone` | string Необязательно | IANA часовой пояс, например America/New_York. По умолчанию используется часовой пояс для отчетов по портфелю. |

### Пример вызова · tools/call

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

Чтение · Доступ агентов включён и приложение разблокировано

Возвращает дивидендные события поставщиков данных и суммы на единицу.

Поля результата (если применимо) · `holdings`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `asset_id` | string Необязательно | Только события этого объекта. |

### Пример вызова · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

Чтение · Доступ агентов включён и приложение разблокировано

Возвращает постраничный список дивидендов по дате отсечки (ex-date) с суммами и статусом учёта.

Поля результата (если применимо) · `records` · `next_offset`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `asset_id` | string Необязательно | Только дивиденды этого актива. |
| `end_date` | string Необязательно | Экс-дивиденды не позднее этого дня. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer Необязательно | По умолчанию 200. maximum = 5000 / minimum = 1 |
| `offset` | integer Необязательно | Строки, которые нужно пропустить, для следующей страницы. По умолчанию 0. minimum = 0 |
| `start_date` | string Необязательно | Экс-дивиденды в этот день или после этой даты. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string Необязательно |  pending · paid · ignored |

### Пример вызова · tools/call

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

Запись · разрешение на запись и подтверждение предпросмотра

Показывает общий предпросмотр корректировок по выписке. Стабильный batch_id допускает идентичный повтор; повторное использование с другими параметрами отклоняется.

Поля результата (если применимо) · `status` · `preview` · `change_id` · `can_undo`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `batch_id` | string Обязательно | Уникальный, стабильный идентификатор утверждения или исправления. |
| `cash_entries` | array[object] Необязательно | — |
| `cash_entries[].amount` | number Обязательно | — |
| `cash_entries[].date` | string Обязательно | Дата и время операции: ISO 8601 (местное время без смещения) или YYYY-MM-DD для полудня этого дня. По умолчанию — сейчас. Не может быть в будущем. |
| `cash_entries[].cash_account_id` | string Необязательно | Денежный счет для новой корректировки. |
| `cash_entries[].cash_entry_id` | string Необязательно | Существующую ручную корректировку денежных средств необходимо изменить. |
| `cash_entries[].note` | string Необязательно | Дополнительное примечание показано в WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string Необязательно | Уникальный, стабильный идентификатор для новой настройки. |
| `date` | string Необязательно | Крайний день выписки для предварительного просмотра денежных средств. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] Необязательно |  Аргументы о денежных дивидендах от update_dividend_record, без подтверждения или accept_provider_revision. |
| `dividends` | array[object] Необязательно | — |
| `dividends[].asset_id` | string Обязательно | Открытый или закрытый холдинг. |
| `dividends[].ex_dividend_date` | string Обязательно | Дата без выплаты дивидендов, указанная в отчете. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number Обязательно |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string Обязательно | Дата платежа, указанная в выписке. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string Обязательно | Уникальный, стабильный идентификатор дивиденда. |
| `dividends[].withholding_amount` | number Обязательно |  minimum = 0 |
| `dividends[].cash_account_id` | string Необязательно | Счет поступления денежных средств. Опустить только доход. |
| `dividends[].currency` | string Необязательно | Валюта дивиденда. По умолчанию используется валюта позиции. |
| `dividends[].eligible_quantity` | number Необязательно |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] Необязательно | Существующие ручные корректировки брутто-суммы, налога у источника и комиссий в указанном порядке. Нулевые составляющие не указывать. |
| `dividends[].fees` | number Необязательно |  minimum = 0 |
| `dividends[].kind` | string Необязательно |  regular · special |
| `dividends[].record_id` | string Необязательно | Существующую запись о поставщике необходимо заменить при необходимости. |
| `expected_cash` | object Необязательно | Идентификатор денежного счета для ожидаемого конечного баланса. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean Необязательно | Игнорировать неотредактированные записи поставщиков, у которых предыдущий день наступает после закрытия. Применяется ко всем холдингам, если не указано tag_id. |
| `tag_id` | string Необязательно | Ограничить затронутые активы и аккаунты этим тегом с list_tags. |
| `time_zone` | string Необязательно | Укажите часовой пояс IANA, например America/New_York. |
| `confirmation` | string Необязательно | Код из предварительной версии этого инструмента. Опустите его, чтобы получить предварительный просмотр. |

### Пример вызова · tools/call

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

Запись · разрешение на запись и подтверждение предпросмотра

Показывает предпросмотр точного дивиденда из выписки с брутто-суммой, налогом и комиссиями, при необходимости заменяя запись поставщика.

Поля результата (если применимо) · `status` · `preview` · `change_id` · `can_undo`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `asset_id` | string Обязательно | Открытый или закрытый холдинг. |
| `ex_dividend_date` | string Обязательно | Дата без выплаты дивидендов, указанная в отчете. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number Обязательно |  exclusiveMinimum = 0 |
| `payment_date` | string Обязательно | Дата платежа, указанная в выписке. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string Обязательно | Уникальный, стабильный идентификатор дивиденда. |
| `withholding_amount` | number Обязательно |  minimum = 0 |
| `cash_account_id` | string Необязательно | Счет поступления денежных средств. Опустить только доход. |
| `currency` | string Необязательно | Валюта дивиденда. По умолчанию используется валюта позиции. |
| `eligible_quantity` | number Необязательно |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] Необязательно | Существующие ручные корректировки брутто-суммы, налога у источника и комиссий в указанном порядке. Нулевые составляющие не указывать. |
| `fees` | number Необязательно |  minimum = 0 |
| `kind` | string Необязательно |  regular · special |
| `record_id` | string Необязательно | Существующую запись о поставщике необходимо заменить при необходимости. |
| `confirmation` | string Необязательно | Код из предварительной версии этого инструмента. Опустите его, чтобы получить предварительный просмотр. |

### Пример вызова · tools/call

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

Запись · разрешение на запись и подтверждение предпросмотра

Показывает предпросмотр выбора группы тегов, определяющей настройки дивидендов по умолчанию.

Поля результата (если применимо) · `status` · `preview` · `change_id` · `can_undo`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `tag_group_id` | string | null Обязательно | С list_tags; null нет. |
| `confirmation` | string Необязательно | Код из предварительной версии этого инструмента. Опустите его, чтобы получить предварительный просмотр. |

### Пример вызова · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

Запись · разрешение на запись и подтверждение предпросмотра

Показывает предпросмотр игнорирования или восстановления записи о дивиденде.

Поля результата (если применимо) · `status` · `preview` · `change_id` · `can_undo`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `ignored` | boolean Обязательно | — |
| `record_id` | string Обязательно | С list_dividends. |
| `confirmation` | string Необязательно | Код из предварительной версии этого инструмента. Опустите его, чтобы получить предварительный просмотр. |

### Пример вызова · tools/call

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

Запись · разрешение на запись и подтверждение предпросмотра

Показывает предпросмотр изменения настроек дивидендов по умолчанию для тега или позиций без тегов.

Поля результата (если применимо) · `status` · `preview` · `change_id` · `can_undo`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `default_id` | string Обязательно | Используйте идентификатор тега из группы, определяющей настройки дивидендов, или литерал untagged. См. get_dividend_settings. |
| `cash_accounts` | object Необязательно | Код валюты → идентификатор денежного счета в этой валюте или null, чтобы очистить его. Валюты, оставленные в стороне, сохраняют свои. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string Необязательно |  cash · reinvested |
| `update_existing_records` | boolean Необязательно | Также пересчитайте существующие записи по прежнему курсу. По умолчанию false. |
| `withholding_rate` | number | null Необязательно | Ставка удерживаемого налога в десятичном формате. Используйте null для отсутствия подоходного налога. maximum = 1 / minimum = 0 |
| `confirmation` | string Необязательно | Код из предварительной версии этого инструмента. Опустите его, чтобы получить предварительный просмотр. |

### Пример вызова · tools/call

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

Запись · разрешение на запись и подтверждение предпросмотра

Показывает предпросмотр редактирования дат, учёта или сумм дивиденда. Записи из выписок также принимают точные суммы брутто, налога и комиссий.

Поля результата (если применимо) · `status` · `preview` · `change_id` · `can_undo`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `record_id` | string Обязательно | С list_dividends. |
| `accept_provider_revision` | boolean Необязательно | Вместо этого возьмите более новые значения источника данных; больше ничего не передавать. |
| `amount_per_unit` | number Необязательно | Дивиденды на единицу до налогообложения в валюте учета. minimum = 0 |
| `cash_account_id` | string | null Необязательно | Наличными: денежный счет, на который осуществляется оплата, в валюте записи; null учитывает это только как доход. Поступление, отличающееся от настроек инвестиционной позиции, применяется только к этой записи. |
| `eligible_quantity` | number Необязательно | Подразделения, прошедшие квалификацию в день выплаты дивидендов. minimum = 0 |
| `fees` | number Необязательно | Точные комиссии по отчету о дивидендах. minimum = 0 |
| `gross_amount` | number Необязательно | Общий валовой дивиденд до вычетов, точно такой, как указан в брокерском отчете. exclusiveMinimum = 0 |
| `payment_date` | string Необязательно | День оплаты. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string Необязательно |  cash · reinvested |
| `reinvested_quantity` | number | null Необязательно | Для reinvested укажите, сколько паев было куплено на дивиденды. Используйте null, чтобы рассчитать количество по цене закрытия на дату платежа. exclusiveMinimum = 0 |
| `withholding_amount` | number Необязательно | Точная сумма налога, удержанного с дивидендов, указанная в брокерском отчете. minimum = 0 |
| `withholding_rate` | number Необязательно | Ставка удерживаемого налога в десятичном виде, например 0.1 для 10%. maximum = 1 / minimum = 0 |
| `confirmation` | string Необязательно | Код из предварительной версии этого инструмента. Опустите его, чтобы получить предварительный просмотр. |

### Пример вызова · tools/call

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

Запись · разрешение на запись и подтверждение предпросмотра

Показывает предпросмотр изменения режима учёта дивидендов или ставки налога для позиции.

Поля результата (если применимо) · `status` · `preview` · `change_id` · `can_undo`

| Параметр | Тип и обязательность | Назначение, значения по умолчанию и ограничения |
| --- | --- | --- |
| `asset_id` | string Обязательно | Холдинг с дивидендами от get_dividend_settings. |
| `cash_account_id` | string | null Необязательно | Наличными: счет в валюте инвестиционной позиции; null учитывает дивиденды только как доход. |
| `receipt_method` | string Необязательно |  cash · reinvested |
| `update_existing_records` | boolean Необязательно | Также пересчитайте существующие записи по прежнему курсу. По умолчанию false (только будущие дивиденды). |
| `withholding_rate` | number | null Необязательно | Ставка удерживаемого налога в десятичном формате. Используйте null для отсутствия подоходного налога. maximum = 1 / minimum = 0 |
| `confirmation` | string Необязательно | Код из предварительной версии этого инструмента. Опустите его, чтобы получить предварительный просмотр. |

### Пример вызова · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## Связанные руководства

- [Справочник MCP-инструментов WorthTrail](https://worthtrail.app/ru/mcp/tools/)
- [Просмотр активов и учёт инвестиционных сделок](https://worthtrail.app/ru/mcp/)
- [История версий](https://worthtrail.app/ru/changelog/)

[Скачать в App Store](https://apps.apple.com/app/id6777620163)

Обновлено 2026-12-11
