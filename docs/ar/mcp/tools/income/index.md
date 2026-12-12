[HTML](https://worthtrail.app/ar/mcp/tools/income/)

# التوزيعات ومطابقة الكشوف

الأذونات والمدخلات والنتائج وأمثلة الاستدعاء لمجموعة التوزيعات ومطابقة الكشوف. تم التحقق مقابل v1.4.69. اقرأ [قواعد الأذونات والاستجابة والأخطاء وإعادة المحاولة المشتركة](https://worthtrail.app/ar/mcp/tools/#protocol).

## الأدوات في هذه الصفحة

- [`get_dividend_forecast`](https://worthtrail.app/ar/mcp/tools/income/#get_dividend_forecast)
- [`get_dividend_settings`](https://worthtrail.app/ar/mcp/tools/income/#get_dividend_settings)
- [`get_reconciliation`](https://worthtrail.app/ar/mcp/tools/income/#get_reconciliation)
- [`list_dividend_events`](https://worthtrail.app/ar/mcp/tools/income/#list_dividend_events)
- [`list_dividends`](https://worthtrail.app/ar/mcp/tools/income/#list_dividends)
- [`record_reconciliation`](https://worthtrail.app/ar/mcp/tools/income/#record_reconciliation)
- [`record_statement_dividend`](https://worthtrail.app/ar/mcp/tools/income/#record_statement_dividend)
- [`set_dividend_basis_tag_group`](https://worthtrail.app/ar/mcp/tools/income/#set_dividend_basis_tag_group)
- [`set_dividend_ignored`](https://worthtrail.app/ar/mcp/tools/income/#set_dividend_ignored)
- [`update_dividend_default`](https://worthtrail.app/ar/mcp/tools/income/#update_dividend_default)
- [`update_dividend_record`](https://worthtrail.app/ar/mcp/tools/income/#update_dividend_record)
- [`update_dividend_setting`](https://worthtrail.app/ar/mcp/tools/income/#update_dividend_setting)

## `get_dividend_forecast`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد التوزيعات المعلنة والمقدّرة خلال الاثني عشر شهراً القادمة حسب الشهر والدفعة والأصل.

حقول النتيجة (حسب الحالة) · `currency` · `next_twelve_months` · `months` · `payments` · `holdings`

لا توجد معاملات.

### مثال استدعاء · tools/call

````
{
  "name": "get_dividend_forecast",
  "arguments": {}
}
````

## `get_dividend_settings`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد إعدادات قيد التوزيعات على مستوى الأصل والافتراضيات على مستوى الوسم.

حقول النتيجة (حسب الحالة) · `basis_tag_group` · `defaults` · `holdings`

لا توجد معاملات.

### مثال استدعاء · tools/call

````
{
  "name": "get_dividend_settings",
  "arguments": {}
}
````

## `get_reconciliation`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد الكميات والنقد عند تاريخ قطع الكشف والفروقات مقابل التوقعات المرسلة.

حقول النتيجة (حسب الحالة) · `time_zone` · `cutoff_exclusive` · `positions` · `cash_accounts`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `date` | string مطلوب | تاريخ إغلاق الكشف، شاملاً. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `cash_account_id` | string اختياري | يقصر النقد على هذا الحساب؛ ومن دون وسم يشمل الأوراق المالية المسوّاة عبره. |
| `expected_cash` | object اختياري | ربط معرّف الحساب بالرصيد الختامي المتوقع. additionalProperties = {"type": "number"} |
| `expected_quantities` | object اختياري | ربط معرّف الأصل بالوحدات الختامية المتوقعة. لا تُقارن المراكز المتروكة. additionalProperties = {"type": "number"} |
| `limit` | integer اختياري | الافتراضي 200. maximum = 2000 / minimum = 1 |
| `offset` | integer اختياري | عدد الصفوف المتجاوزة للصفحة التالية. الافتراضي 0. minimum = 0 |
| `start_date` | string اختياري | اليوم الأول لقيود الدفتر الداعمة، شاملاً. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_id` | string اختياري | وسم من list_tags. |
| `time_zone` | string اختياري | منطقة زمنية IANA، مثل America/New_York. الافتراضي هو المنطقة الزمنية لتقارير المحفظة. |

### مثال استدعاء · tools/call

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

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد أحداث التوزيعات من مزود البيانات والمبالغ لكل وحدة.

حقول النتيجة (حسب الحالة) · `holdings`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string اختياري | أحداث هذا الأصل فقط. |

### مثال استدعاء · tools/call

````
{
  "name": "list_dividend_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_dividends`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد سجلات التوزيعات مقسّمة على صفحات حسب تاريخ الاستحقاق مع المبالغ وحالة القيد.

حقول النتيجة (حسب الحالة) · `records` · `next_offset`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string اختياري | توزيعات هذا الأصل فقط. |
| `end_date` | string اختياري | تاريخ الاستحقاق في هذا اليوم أو قبله. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer اختياري | الافتراضي 200. maximum = 5000 / minimum = 1 |
| `offset` | integer اختياري | عدد الصفوف المتجاوزة للصفحة التالية. الافتراضي 0. minimum = 0 |
| `start_date` | string اختياري | تاريخ الاستحقاق في هذا اليوم أو بعده. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `state` | string اختياري |  pending · paid · ignored |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تصحيحات الكشف معاً. يتيح batch_id الثابت إعادة المحاولة المطابقة، بينما تفشل إعادة استخدامه بمعاملات مختلفة.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `batch_id` | string مطلوب | معرّف فريد وثابت للكشف أو دفعة التصحيح. |
| `cash_entries` | array[object] اختياري | — |
| `cash_entries[].amount` | number مطلوب | — |
| `cash_entries[].date` | string مطلوب | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `cash_entries[].cash_account_id` | string اختياري | الحساب النقدي للتسوية الجديدة. |
| `cash_entries[].cash_entry_id` | string اختياري | تسوية نقدية يدوية قائمة للتعديل. |
| `cash_entries[].note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `cash_entries[].reference` | string اختياري | معرّف فريد وثابت للتسوية الجديدة. |
| `date` | string اختياري | تاريخ قطع الكشف لمعاينة النقد. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividend_edits` | array[object] اختياري |  معاملات التوزيعات النقدية من update_dividend_record دون confirmation أو accept_provider_revision. |
| `dividends` | array[object] اختياري | — |
| `dividends[].asset_id` | string مطلوب | أصل مفتوح أو مغلق. |
| `dividends[].ex_dividend_date` | string مطلوب | تاريخ الاستحقاق كما يظهر في الكشف. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].gross_amount` | number مطلوب |  exclusiveMinimum = 0 |
| `dividends[].payment_date` | string مطلوب | تاريخ الدفع كما يظهر في الكشف. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `dividends[].reference` | string مطلوب | معرّف فريد وثابت للتوزيع. |
| `dividends[].withholding_amount` | number مطلوب |  minimum = 0 |
| `dividends[].cash_account_id` | string اختياري | حساب استلام النقد. اتركه فارغاً لتسجيل الدخل فقط. |
| `dividends[].currency` | string اختياري | عملة التوزيعات. الافتراضي هو عملة المركز. |
| `dividends[].eligible_quantity` | number اختياري |  exclusiveMinimum = 0 |
| `dividends[].existing_cash_entry_ids` | array[string] اختياري | التسويات اليدوية القائمة للإجمالي والضريبة والرسوم بهذا الترتيب. اترك الأطراف الصفرية. |
| `dividends[].fees` | number اختياري |  minimum = 0 |
| `dividends[].kind` | string اختياري |  regular · special |
| `dividends[].record_id` | string اختياري | سجل المزود القائم المراد استبداله عند اللزوم. |
| `expected_cash` | object اختياري | ربط معرّف الحساب النقدي بالرصيد الختامي المتوقع. additionalProperties = {"type": "number"} |
| `repair_closed_dividends` | boolean اختياري | تجاهل سجلات المزود غير المعدلة التي يقع تاريخ استحقاقها بعد الإغلاق. ينطبق على جميع الأصول ما لم يُحدد tag_id. |
| `tag_id` | string اختياري | حصر الأصول والحسابات المتأثرة بهذا الوسم من list_tags. |
| `time_zone` | string اختياري | المنطقة الزمنية IANA للكشف، مثل America/New_York. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين توزيع أرباح دقيق من الكشف بالإجمالي والضريبة والرسوم، مع خيار استبدال سجل المزود المطابق.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | أصل مفتوح أو مغلق. |
| `ex_dividend_date` | string مطلوب | تاريخ الاستحقاق كما يظهر في الكشف. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `gross_amount` | number مطلوب |  exclusiveMinimum = 0 |
| `payment_date` | string مطلوب | تاريخ الدفع كما يظهر في الكشف. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `reference` | string مطلوب | معرّف فريد وثابت للتوزيع. |
| `withholding_amount` | number مطلوب |  minimum = 0 |
| `cash_account_id` | string اختياري | حساب استلام النقد. اتركه فارغاً لتسجيل الدخل فقط. |
| `currency` | string اختياري | عملة التوزيعات. الافتراضي هو عملة المركز. |
| `eligible_quantity` | number اختياري |  exclusiveMinimum = 0 |
| `existing_cash_entry_ids` | array[string] اختياري | التسويات اليدوية القائمة للإجمالي والضريبة والرسوم بهذا الترتيب. اترك الأطراف الصفرية. |
| `fees` | number اختياري |  minimum = 0 |
| `kind` | string اختياري |  regular · special |
| `record_id` | string اختياري | سجل المزود القائم المراد استبداله عند اللزوم. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين اختيار مجموعة الوسوم التي تحدد افتراضيات التوزيعات.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `tag_group_id` | string | null مطلوب | من list_tags؛ القيمة null تعني بلا مجموعة. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "set_dividend_basis_tag_group",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `set_dividend_ignored`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تجاهل سجل توزيعات أو استعادته.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `ignored` | boolean مطلوب | — |
| `record_id` | string مطلوب | من list_dividends. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تغيير إعدادات التوزيعات الافتراضية لوسم أو للأصول غير الموسومة.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `default_id` | string مطلوب | معرّف وسم من مجموعة الوسوم الأساسية أو untagged؛ من get_dividend_settings. |
| `cash_accounts` | object اختياري | ربط رمز العملة بمعرّف الحساب النقدي بالعملة نفسها أو null لمسحه. تحتفظ العملات المتروكة بإعدادها. additionalProperties = {"type": ["string", "null"]} |
| `receipt_method` | string اختياري |  cash · reinvested |
| `update_existing_records` | boolean اختياري | إعادة حساب السجلات القائمة أيضاً بالنسبة السابقة. الافتراضي false. |
| `withholding_rate` | number | null اختياري | كسر عشري؛ القيمة null تعني عدم الاقتطاع. maximum = 1 / minimum = 0 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تعديل تواريخ التوزيع أو قيده أو مبالغه. تقبل سجلات الكشوف أيضاً الإجمالي والضريبة والرسوم الدقيقة.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `record_id` | string مطلوب | من list_dividends. |
| `accept_provider_revision` | boolean اختياري | اعتماد القيم الأحدث من مصدر البيانات؛ لا تمرّر أي حقول أخرى. |
| `amount_per_unit` | number اختياري | التوزيع لكل وحدة قبل الضريبة بعملة السجل. minimum = 0 |
| `cash_account_id` | string | null اختياري | مع النقد: الحساب النقدي الذي يُدفع فيه بعملة السجل؛ null يسجله كدخل فقط. ينطبق أي استلام مختلف على هذا السجل وحده. |
| `eligible_quantity` | number اختياري | الوحدات المؤهلة في تاريخ الاستحقاق. minimum = 0 |
| `fees` | number اختياري | الرسوم الدقيقة لتوزيع الكشف. minimum = 0 |
| `gross_amount` | number اختياري | الإجمالي الدقيق لتوزيع الكشف. exclusiveMinimum = 0 |
| `payment_date` | string اختياري | تاريخ الدفع. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `receipt_method` | string اختياري |  cash · reinvested |
| `reinvested_quantity` | number | null اختياري | مع إعادة الاستثمار: الوحدات المشتراة؛ تحسبها null من سعر إغلاق يوم الدفع. exclusiveMinimum = 0 |
| `withholding_amount` | number اختياري | الضريبة الدقيقة لتوزيع الكشف. minimum = 0 |
| `withholding_rate` | number اختياري | الضريبة المقتطعة ككسر عشري (0.1 تعني 10%). maximum = 1 / minimum = 0 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تغيير معالجة التوزيعات أو نسبة الاقتطاع الضريبي لأصل معين.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | أصل له توزيعات من get_dividend_settings. |
| `cash_account_id` | string | null اختياري | مع النقد: الحساب بعملة الأصل؛ null يسجل التوزيعات كدخل فقط. |
| `receipt_method` | string اختياري |  cash · reinvested |
| `update_existing_records` | boolean اختياري | إعادة حساب السجلات القائمة بالنسبة السابقة أيضاً. الافتراضي false (للتوزيعات المستقبلية فقط). |
| `withholding_rate` | number | null اختياري | كسر عشري؛ القيمة null تعني عدم الاقتطاع. maximum = 1 / minimum = 0 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "update_dividend_setting",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "withholding_rate": 0.15
  }
}
````

## أدلة ذات صلة

- [مرجع أدوات WorthTrail MCP](https://worthtrail.app/ar/mcp/tools/)
- [قراءة محفظتك وتسجيل صفقات الاستثمار عبر MCP](https://worthtrail.app/ar/mcp/)
- [سجل الإصدارات](https://worthtrail.app/ar/changelog/)

[التنزيل من App Store](https://apps.apple.com/app/id6777620163)

آخر تحديث 2026-12-12
