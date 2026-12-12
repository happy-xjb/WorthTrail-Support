[HTML](https://worthtrail.app/ar/mcp/tools/assets/)

# الأصول والحسابات والوسوم

الأذونات والمدخلات والنتائج وأمثلة الاستدعاء لمجموعة الأصول والحسابات والوسوم. تم التحقق مقابل v1.4.69. اقرأ [قواعد الأذونات والاستجابة والأخطاء وإعادة المحاولة المشتركة](https://worthtrail.app/ar/mcp/tools/#protocol).

## الأدوات في هذه الصفحة

- [`add_cash_account`](https://worthtrail.app/ar/mcp/tools/assets/#add_cash_account)
- [`add_manual_asset`](https://worthtrail.app/ar/mcp/tools/assets/#add_manual_asset)
- [`add_market_asset`](https://worthtrail.app/ar/mcp/tools/assets/#add_market_asset)
- [`add_market_assets`](https://worthtrail.app/ar/mcp/tools/assets/#add_market_assets)
- [`close_position`](https://worthtrail.app/ar/mcp/tools/assets/#close_position)
- [`delete_asset`](https://worthtrail.app/ar/mcp/tools/assets/#delete_asset)
- [`delete_asset_price`](https://worthtrail.app/ar/mcp/tools/assets/#delete_asset_price)
- [`delete_tag_group`](https://worthtrail.app/ar/mcp/tools/assets/#delete_tag_group)
- [`list_asset_prices`](https://worthtrail.app/ar/mcp/tools/assets/#list_asset_prices)
- [`list_closed_positions`](https://worthtrail.app/ar/mcp/tools/assets/#list_closed_positions)
- [`list_deleted_records`](https://worthtrail.app/ar/mcp/tools/assets/#list_deleted_records)
- [`list_tags`](https://worthtrail.app/ar/mcp/tools/assets/#list_tags)
- [`record_asset_price`](https://worthtrail.app/ar/mcp/tools/assets/#record_asset_price)
- [`save_tag_group`](https://worthtrail.app/ar/mcp/tools/assets/#save_tag_group)
- [`search_assets`](https://worthtrail.app/ar/mcp/tools/assets/#search_assets)
- [`update_asset`](https://worthtrail.app/ar/mcp/tools/assets/#update_asset)
- [`update_closing_record`](https://worthtrail.app/ar/mcp/tools/assets/#update_closing_record)

## `add_cash_account`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين إنشاء حساب نقدي برصيد افتتاحي وعملة. يعيد asset_id عند التأكيد.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `balance` | number مطلوب | الرصيد بتلك العملة. |
| `currency` | string مطلوب | رمز عملة ISO، مثل CNY أو USD أو SAR. |
| `name` | string مطلوب | اسم الحساب. maxLength = 100 / minLength = 1 |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `notes` | string اختياري | ملاحظات اختيارية تظهر في WorthTrail. maxLength = 500 |
| `tags` | object اختياري | وسوم اختيارية بصيغة {"مجموعة الوسوم": "الوسم"} بالاسم أو المعرّف من list_tags؛ القيمة null تمسح المجموعة والمجموعات المتروكة تحتفظ بوسمها. أنشئ المجموعات أو الوسوم غير الموجودة أولاً عبر save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين إنشاء أصل يُقيّم يدوياً. يعيد asset_id عند التأكيد.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `currency` | string مطلوب | رمز عملة ISO. |
| `name` | string مطلوب | اسم الأصل. maxLength = 100 / minLength = 1 |
| `price` | number مطلوب | القيمة الحالية لكل وحدة. exclusiveMinimum = 0 |
| `quantity` | number مطلوب | الوحدات المحتفظ بها؛ 1 للعنصر المفرد. exclusiveMinimum = 0 |
| `average_cost` | number اختياري | تكلفة اختيارية لكل وحدة. minimum = 0 |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `notes` | string اختياري | ملاحظات اختيارية تظهر في WorthTrail. maxLength = 500 |
| `symbol` | string اختياري | رمز مختصر اختياري؛ الافتراضي هو الاسم. maxLength = 20 |
| `tags` | object اختياري | وسوم اختيارية بصيغة {"مجموعة الوسوم": "الوسم"} بالاسم أو المعرّف من list_tags؛ القيمة null تمسح المجموعة والمجموعات المتروكة تحتفظ بوسمها. أنشئ المجموعات أو الوسوم غير الموجودة أولاً عبر save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين فتح مركز مسعّر من نتيجة بحث، بما في ذلك مطابقة الرموز القائمة. يعيد asset_id عند التأكيد.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `quantity` | number مطلوب | الوحدات المحتفظ بها. exclusiveMinimum = 0 |
| `result_id` | string مطلوب | من search_assets، مثل yahooFinance-ETN. |
| `allow_duplicate` | boolean اختياري | الافتراضي false ويرفض إدراجاً مملوكاً بالفعل. القيمة true تضيف مركزاً منفصلاً للإدراج نفسه كما في حساب آخر. |
| `average_cost` | number اختياري | متوسط التكلفة الاختياري لكل وحدة بعملة الأصل. بدونه لا تُتبع التكلفة أو الربح. مطلوب مع cash_account_id بصفته سعر الشراء. minimum = 0 |
| `cash_account_id` | string اختياري | حساب نقدي اختياري بالعملة نفسها دفع مقابل الأصل. |
| `date` | string اختياري | تاريخ بدء حيازة الأصل: ISO 8601 أو YYYY-MM-DD لمنتصف النهار محلياً. الافتراضي هو الآن. |
| `fee` | number اختياري | رسوم صفقة افتتاحية اختيارية بعملة الأصل. تُضاف إلى التكلفة الأولية والتدفق النقدي الخارج. تتطلب average_cost. minimum = 0 |
| `name` | string اختياري | اسم اختياري للعرض بدلاً من اسم السوق. maxLength = 100 |
| `notes` | string اختياري | ملاحظات اختيارية تظهر في WorthTrail. maxLength = 500 |
| `tags` | object اختياري | وسوم اختيارية بصيغة {"مجموعة الوسوم": "الوسم"} بالاسم أو المعرّف من list_tags؛ القيمة null تمسح المجموعة والمجموعات المتروكة تحتفظ بوسمها. أنشئ المجموعات أو الوسوم غير الموجودة أولاً عبر save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يتحقق مسبقاً من حتى 50 مركزاً مسعّراً جديداً. يعيد asset_ids عند التأكيد، أو status rejected وتفاصيل العناصر بلا رمز تأكيد عند الرفض.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo` · `asset_ids`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `items` | array[object] مطلوب |  maxItems = 50 / minItems = 1 |
| `items[].quantity` | number مطلوب | الوحدات المحتفظ بها. exclusiveMinimum = 0 |
| `items[].result_id` | string مطلوب | من search_assets، مثل yahooFinance-ETN. |
| `items[].allow_duplicate` | boolean اختياري | الافتراضي false ويرفض إدراجاً مملوكاً بالفعل. القيمة true تضيف مركزاً منفصلاً للإدراج نفسه كما في حساب آخر. |
| `items[].average_cost` | number اختياري | متوسط التكلفة الاختياري لكل وحدة بعملة الأصل. بدونه لا تُتبع التكلفة أو الربح. مطلوب مع cash_account_id بصفته سعر الشراء. minimum = 0 |
| `items[].cash_account_id` | string اختياري | حساب نقدي اختياري بالعملة نفسها دفع مقابل الأصل. |
| `items[].date` | string اختياري | تاريخ بدء حيازة الأصل: ISO 8601 أو YYYY-MM-DD لمنتصف النهار محلياً. الافتراضي هو الآن. |
| `items[].fee` | number اختياري | رسوم صفقة افتتاحية اختيارية بعملة الأصل. تُضاف إلى التكلفة الأولية والتدفق النقدي الخارج. تتطلب average_cost. minimum = 0 |
| `items[].name` | string اختياري | اسم اختياري للعرض بدلاً من اسم السوق. maxLength = 100 |
| `items[].notes` | string اختياري | ملاحظات اختيارية تظهر في WorthTrail. maxLength = 500 |
| `items[].tags` | object اختياري | وسوم اختيارية بصيغة {"مجموعة الوسوم": "الوسم"} بالاسم أو المعرّف من list_tags؛ القيمة null تمسح المجموعة والمجموعات المتروكة تحتفظ بوسمها. أنشئ المجموعات أو الوسوم غير الموجودة أولاً عبر save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين إغلاق المركز بالكامل مع تسوية نقدية اختيارية. يجب أن يراعي تاريخ الإغلاق الصفقات السابقة.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | مركز مفتوح (ليس نقداً ولا وديعة لأجل) من list_positions. |
| `cash_account_id` | string اختياري | حساب نقدي اختياري بالعملة نفسها يستلم العوائد. |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `fee` | number اختياري | رسوم إغلاق اختيارية بعملة المركز. minimum = 0 |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `price` | number اختياري | السعر لكل وحدة؛ الافتراضي هو السعر الحالي. minimum = 0 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين الحذف الدائم لأصل أو حساب نقدي أو وديعة مع سجلها الكامل.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | من list_positions. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "delete_asset",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `delete_asset_price`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين حذف سعر يدوي واحد محدد بمعرّف الأصل ومعرّف السجل.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | الأصل المقيّم يدوياً. |
| `record_id` | string مطلوب | من list_asset_prices. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين حذف مجموعة وإزالة وسومها من الأصول والالتزامات. لا يمكن التراجع عن ذلك.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `group_id` | string مطلوب | من list_tags. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "delete_tag_group",
  "arguments": {
    "group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `list_asset_prices`

قراءة · عند تفعيل وصول الوكلاء وفتح التطبيق

يعيد سجل الأسعار ومعرّفات السجلات لأصل يُقيّم يدوياً.

حقول النتيجة (حسب الحالة) · `asset` · `currency` · `current_price` · `prices`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | أصل مقيّم يدوياً من list_positions. |

### مثال استدعاء · tools/call

````
{
  "name": "list_asset_prices",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_closed_positions`

قراءة · عند تفعيل وصول الوكلاء وفتح التطبيق

يعيد المراكز المغلقة والودائع المسوّاة مع تواريخ الإغلاق والنتائج المحققة المتاحة.

حقول النتيجة (حسب الحالة) · `positions` · `next_offset`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `end_date` | string اختياري | مغلق في هذا اليوم أو قبله. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer اختياري | الافتراضي 200. maximum = 2000 / minimum = 1 |
| `offset` | integer اختياري | عدد الصفوف المتجاوزة للصفحة التالية. الافتراضي 0. minimum = 0 |
| `start_date` | string اختياري | مغلق في هذا اليوم أو بعده. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### مثال استدعاء · tools/call

````
{
  "name": "list_closed_positions",
  "arguments": {
    "limit": 10
  }
}
````

## `list_deleted_records`

قراءة · عند تفعيل وصول الوكلاء وفتح التطبيق

يعيد سجلاً مقسّماً على صفحات للأصول والالتزامات المحذوفة والسجلات المرتبطة بها.

حقول النتيجة (حسب الحالة) · `records` · `next_offset`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `limit` | integer اختياري | الافتراضي 200. maximum = 2000 / minimum = 1 |
| `offset` | integer اختياري | عدد الصفوف المتجاوزة للصفحة التالية. الافتراضي 0. minimum = 0 |

### مثال استدعاء · tools/call

````
{
  "name": "list_deleted_records",
  "arguments": {
    "limit": 10
  }
}
````

## `list_tags`

قراءة · عند تفعيل وصول الوكلاء وفتح التطبيق

يعيد مجموعات الوسوم وأسماء الوسوم ومعرّفاتها للتجميع حسب الحساب أو غيره.

حقول النتيجة (حسب الحالة) · `groups`

لا توجد معاملات.

### مثال استدعاء · tools/call

````
{
  "name": "list_tags",
  "arguments": {}
}
````

## `record_asset_price`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تسجيل سعر وحدة يدوي في تاريخ محدد. قد يحدد أحدث تقييم السعر الحالي.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | أصل مقيّم يدوياً من list_positions. |
| `price` | number مطلوب | القيمة لكل وحدة بعملة الأصل. exclusiveMinimum = 0 |
| `date` | string اختياري | اليوم YYYY-MM-DD. الافتراضي هو اليوم ولا يمكن أن يكون في المستقبل أو قبل إضافة الأصل. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين إنشاء أو تعديل مجموعة وسوم ووسومها المرتبة.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `name` | string مطلوب | اسم المجموعة، مثل الحساب أو المخاطر. maxLength = 50 / minLength = 1 |
| `tags` | array[string] مطلوب | وسوم المجموعة بالترتيب. maxItems = 50 / minItems = 1 |
| `group_id` | string اختياري | مجموعة اختيارية للتعديل من list_tags. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

قراءة · عند تفعيل وصول الوكلاء وفتح التطبيق

يعيد الأدوات المالية المطابقة ومعرّفات النتائج. يمكن تضييق البحث حسب المصدر والعملة.

حقول النتيجة (حسب الحالة) · `results`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `query` | string مطلوب | رمز أو اسم، مثل AAPL أو 2222.SR أو 贵州茅台. maxLength = 100 / minLength = 1 |
| `currency` | string اختياري | مرشح عملة اختياري لنتائج البحث. |
| `source` | string اختياري | مرشح مصدر بيانات اختياري للبحث في ذلك المصدر فقط. yahooFinance · webull · binance · okx · twse · sinaFinance · bankWealth |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تغيير اسم الأصل أو وسومه أو ملاحظته أو تاريخ إضافته.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | من list_positions. |
| `added_date` | string اختياري | وقت بدء حيازة الأصل (أو بداية رصيد الحساب النقدي)، بصيغة ISO 8601 أو YYYY-MM-DD (منتصف النهار محلياً). يمكن تقديمه، أما تأخيره فحتى أول صفقة أو قيد نقدي فقط، ولا ينقل صفقة الفتح التي تُعدَّل عبر update_transaction. |
| `name` | string اختياري | الاسم الجديد. للأصل السوقي يعيد النص الفارغ اسم السوق الأصلي. maxLength = 100 |
| `notes` | string اختياري | ملاحظات اختيارية تظهر في WorthTrail. maxLength = 500 |
| `tags` | object اختياري | وسوم اختيارية بصيغة {"مجموعة الوسوم": "الوسم"} بالاسم أو المعرّف من list_tags؛ القيمة null تمسح المجموعة والمجموعات المتروكة تحتفظ بوسمها. أنشئ المجموعات أو الوسوم غير الموجودة أولاً عبر save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تعديل مركز مغلق وإعادة حساب الربح المحقق والنقد المرتبط.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | مركز مغلق من list_closed_positions. |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `fee` | number | null اختياري | رسوم الإغلاق المحدثة بعملة المركز؛ مرّر null لمسحها. ينطبق فقط عند وجود صفقة إغلاق. minimum = 0 |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `price` | number اختياري | سعر الإغلاق المحدث لكل وحدة بعملة المركز. minimum = 0 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "update_closing_record",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "fee": 2
  }
}
````

## أدلة ذات صلة

- [مرجع أدوات WorthTrail MCP](https://worthtrail.app/ar/mcp/tools/)
- [قراءة محفظتك وتسجيل صفقات الاستثمار عبر MCP](https://worthtrail.app/ar/mcp/)
- [سجل الإصدارات](https://worthtrail.app/ar/changelog/)

[التنزيل من App Store](https://apps.apple.com/app/id6777620163)

آخر تحديث 2026-12-12
