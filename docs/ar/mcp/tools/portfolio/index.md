[HTML](https://worthtrail.app/ar/mcp/tools/portfolio/)

# المحفظة والأداء واللقطات

الأذونات والمدخلات والنتائج وأمثلة الاستدعاء لمجموعة المحفظة والأداء واللقطات. تم التحقق مقابل v1.4.69. اقرأ [قواعد الأذونات والاستجابة والأخطاء وإعادة المحاولة المشتركة](https://worthtrail.app/ar/mcp/tools/#protocol).

## الأدوات في هذه الصفحة

- [`create_snapshot`](https://worthtrail.app/ar/mcp/tools/portfolio/#create_snapshot)
- [`delete_snapshots`](https://worthtrail.app/ar/mcp/tools/portfolio/#delete_snapshots)
- [`get_allocation`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_allocation)
- [`get_asset_history`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_asset_history)
- [`get_cost_basis`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_cost_basis)
- [`get_daily_earnings`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_daily_earnings)
- [`get_data_status`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_data_status)
- [`get_drawdown`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_drawdown)
- [`get_exchange_rates`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_exchange_rates)
- [`get_fire`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_fire)
- [`get_net_worth`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_net_worth)
- [`get_performance`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_performance)
- [`get_snapshot_detail`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_snapshot_detail)
- [`get_snapshots`](https://worthtrail.app/ar/mcp/tools/portfolio/#get_snapshots)
- [`list_liabilities`](https://worthtrail.app/ar/mcp/tools/portfolio/#list_liabilities)
- [`list_positions`](https://worthtrail.app/ar/mcp/tools/portfolio/#list_positions)
- [`list_snapshot_records`](https://worthtrail.app/ar/mcp/tools/portfolio/#list_snapshot_records)
- [`set_base_currency`](https://worthtrail.app/ar/mcp/tools/portfolio/#set_base_currency)
- [`update_fire_settings`](https://worthtrail.app/ar/mcp/tools/portfolio/#update_fire_settings)

## `create_snapshot`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين حفظ لقطة يدوية لليوم، مع استبدال أي سجل يدوي سابق لليوم نفسه.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "create_snapshot",
  "arguments": {}
}
````

## `delete_snapshots`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين الحذف حسب معرّفات اللقطات. لا يمكن التراجع عنه وقد يعاد ملء السجل التلقائي.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `snapshot_ids` | array[string] مطلوب | المعرّفات من list_snapshot_records. maxItems = 500 / minItems = 1 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد الأصول والالتزامات وصافي القيمة والأوزان لكل وسم في مجموعة، بما في ذلك العناصر غير الموسومة.

حقول النتيجة (حسب الحالة) · `tag_group` · `total_assets` · `groups`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `tag_group_id` | string مطلوب | من list_tags. |
| `currency` | string اختياري | رمز عملة ISO لعرض المبالغ. الافتراضي هو العملة الأساسية للمستخدم. |

### مثال استدعاء · tools/call

````
{
  "name": "get_allocation",
  "arguments": {
    "tag_group_id": "00000000-0000-4000-8000-000000000006"
  }
}
````

## `get_asset_history`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد الكميات والأسعار والتكلفة والقيمة والتوزيعات المعلقة المؤرخة لأصل مفتوح أو مغلق أو محذوف.

حقول النتيجة (حسب الحالة) · `asset_id` · `days` · `next_offset`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | من list_positions أو list_closed_positions أو لقطة. |
| `currency` | string اختياري | رمز عملة ISO لعرض المبالغ. الافتراضي هو العملة الأساسية للمستخدم. |
| `end_date` | string اختياري | اليوم الأخير، شاملاً. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer اختياري | الافتراضي 500. maximum = 5000 / minimum = 1 |
| `offset` | integer اختياري | عدد الصفوف المتجاوزة للصفحة التالية. الافتراضي 0. minimum = 0 |
| `start_date` | string اختياري | اليوم الأول، شاملاً. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### مثال استدعاء · tools/call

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

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد المراكز ذات التكلفة وتكلفتها وقيمتها وأرباحها المحققة وغير المحققة إضافة إلى أرباح المراكز المغلقة.

حقول النتيجة (حسب الحالة) · `holdings` · `cost_basis` · `unrealized_gain` · `closed_positions_realized_gain`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `currency` | string اختياري | رمز عملة ISO لعرض المبالغ. الافتراضي هو العملة الأساسية للمستخدم. |

### مثال استدعاء · tools/call

````
{
  "name": "get_cost_basis",
  "arguments": {}
}
````

## `get_daily_earnings`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد الفترات الزمنية مع الأرباح والعائد والقيمة النهائية، ويمكنه تضمين مساهمات كل أصل.

حقول النتيجة (حسب الحالة) · `period` · `scope` · `periods` · `next_offset`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string اختياري | يُستخدم عندما يكون النطاق asset. |
| `currency` | string اختياري | رمز عملة ISO لعرض المبالغ. الافتراضي هو العملة الأساسية للمستخدم. |
| `end_date` | string اختياري | الفترات التي تبدأ في هذا اليوم أو قبله فقط. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_contributions` | boolean اختياري | يسرد أيضاً مساهمة كل أصل والتزام. حتى 400 فترة لكل استدعاء. |
| `limit` | integer اختياري | الافتراضي 400. maximum = 5000 / minimum = 1 |
| `offset` | integer اختياري | عدد الصفوف المتجاوزة للصفحة التالية. الافتراضي 0. minimum = 0 |
| `period` | string اختياري | الافتراضي day. day · week · month · year |
| `scope` | string اختياري | الافتراضي net_worth. يتطلب asset معرّف asset_id (مفتوح أو مغلق)، ويتطلب tag معرّف tag_group_id ومعرّف tag_id لوسم واحد بدلاً من المجموعة كاملة. net_worth · total_assets · asset · tag |
| `start_date` | string اختياري | الفترات التي تبدأ في هذا اليوم أو بعده فقط. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string اختياري | مع النطاق tag، من list_tags. |
| `tag_id` | string اختياري | مع النطاق tag: وسم واحد من المجموعة. اتركه فارغاً للمجموعة كاملة. |

### مثال استدعاء · tools/call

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

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد حالة الأسعار والمصادر المفعّلة والفجوات التاريخية وتقدم التعبئة اللاحقة.

حقول النتيجة (حسب الحالة) · `quotes` · `incomplete_history_days` · `price_history_gaps`

لا توجد معاملات.

### مثال استدعاء · tools/call

````
{
  "name": "get_data_status",
  "arguments": {}
}
````

## `get_drawdown`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد التراجع الحالي والأقصى وفترات الهبوط مع تواريخ القمة والقاع والتعافي.

حقول النتيجة (حسب الحالة) · `current_drawdown` · `maximum_drawdown` · `declines`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `range` | string مطلوب | تنتهي 1W و1M و3M و6M و1Y الآن؛ تبدأ MTD وYTD من بداية الشهر أو السنة؛ تغطي ALL كامل السجل؛ يتطلب CUSTOM تاريخي البداية والنهاية. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string اختياري | يُستخدم عندما يكون النطاق asset. |
| `currency` | string اختياري | رمز عملة ISO لعرض المبالغ. الافتراضي هو العملة الأساسية للمستخدم. |
| `end_date` | string اختياري | اليوم الأخير لنطاق CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean اختياري | يعيد أيضاً التراجع اليومي لكل يوم. الافتراضي false. |
| `scope` | string اختياري | الافتراضي net_worth. يتطلب asset معرّف asset_id (مفتوح أو مغلق)، ويتطلب tag معرّف tag_group_id ومعرّف tag_id لوسم واحد بدلاً من المجموعة كاملة. net_worth · total_assets · asset · tag |
| `start_date` | string اختياري | اليوم الأول لنطاق CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string اختياري | مع النطاق tag، من list_tags. |
| `tag_id` | string اختياري | مع النطاق tag: وسم واحد من المجموعة. اتركه فارغاً للمجموعة كاملة. |

### مثال استدعاء · tools/call

````
{
  "name": "get_drawdown",
  "arguments": {
    "range": "1Y"
  }
}
````

## `get_exchange_rates`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد أسعار الصرف مقابل الدولار الأمريكي وبالعملة الأساسية مع معلومات المصدر. يحدد التاريخ الأسعار المحفوظة.

حقول النتيجة (حسب الحالة) · `units_per_usd` · `value_in_base_currency` · `base_currency`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `date` | string اختياري | يوم سابق؛ تُعاد أسعار الصرف من سجله اليومي. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### مثال استدعاء · tools/call

````
{
  "name": "get_exchange_rates",
  "arguments": {}
}
````

## `get_fire`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد افتراضات FIRE والنطاق والهدف والدخل السلبي وتقديرات التقدم.

حقول النتيجة (حسب الحالة) · `settings` · `counted_scope` · `counted` · `passive_income`

لا توجد معاملات.

### مثال استدعاء · tools/call

````
{
  "name": "get_fire",
  "arguments": {}
}
````

## `get_net_worth`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد صافي الثروة والأصول والالتزامات والعدد وأرباح المراكز ذات التكلفة المسجلة.

حقول النتيجة (حسب الحالة) · `net_worth` · `total_assets` · `total_liabilities` · `positions_with_cost` · `unrealized_gain` · `today_change`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `currency` | string اختياري | رمز عملة ISO لعرض المبالغ. الافتراضي هو العملة الأساسية للمستخدم. |

### مثال استدعاء · tools/call

````
{
  "name": "get_net_worth",
  "arguments": {
    "currency": "USD"
  }
}
````

## `get_performance`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد قيم البداية والنهاية والتغير وعائد الاستثمار. قد يعيد السجل غير الكافي قيماً فارغة، ويتطلب CUSTOM كلا التاريخين.

حقول النتيجة (حسب الحالة) · `scope` · `range` · `current_value` · `start_value` · `end_value` · `change`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `range` | string مطلوب | تنتهي 1W و1M و3M و6M و1Y الآن؛ تبدأ MTD وYTD من بداية الشهر أو السنة؛ تغطي ALL كامل السجل؛ يتطلب CUSTOM تاريخي البداية والنهاية. 1W · 1M · MTD · 3M · YTD · 6M · 1Y · ALL · CUSTOM |
| `asset_id` | string اختياري | يُستخدم عندما يكون النطاق asset. |
| `currency` | string اختياري | رمز عملة ISO لعرض المبالغ. الافتراضي هو العملة الأساسية للمستخدم. |
| `curve` | string اختياري | يعرض value (الافتراضي) قيمة النطاق، بينما يعرض earnings الأرباح والخسائر التراكمية من اليوم الأول. value · earnings |
| `end_date` | string اختياري | اليوم الأخير لنطاق CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `include_points` | boolean اختياري | يعيد أيضاً جميع نقاط الرسم البياني. الافتراضي false. |
| `scope` | string اختياري | الافتراضي net_worth. يتطلب asset معرّف asset_id (مفتوح أو مغلق)، ويتطلب tag معرّف tag_group_id ومعرّف tag_id لوسم واحد بدلاً من المجموعة كاملة. net_worth · total_assets · asset · tag |
| `start_date` | string اختياري | اليوم الأول لنطاق CUSTOM. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tag_group_id` | string اختياري | مع النطاق tag، من list_tags. |
| `tag_id` | string اختياري | مع النطاق tag: وسم واحد من المجموعة. اتركه فارغاً للمجموعة كاملة. |

### مثال استدعاء · tools/call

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

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد مقتنيات لقطة واحدة وديونها وأسعار الصرف ومصدر الأسعار والاكتمال.

حقول النتيجة (حسب الحالة) · `date` · `assets` · `liabilities` · `exchange_rates_to_usd` · `completeness`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `currency` | string اختياري | رمز عملة ISO لعرض المبالغ. الافتراضي هو العملة الأساسية للمستخدم. |
| `date` | string اختياري | يوم محدد؛ يُستخدم سجله اليومي. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `snapshot_id` | string اختياري | سجل من list_snapshot_records. |

### مثال استدعاء · tools/call

````
{
  "name": "get_snapshot_detail",
  "arguments": {
    "date": "2026-06-02"
  }
}
````

## `get_snapshots`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد قيم صافي الثروة والأصول والالتزامات المؤرخة وعدد الأيام المصدرية. يتحكم max_points في أخذ العينات.

حقول النتيجة (حسب الحالة) · `currency` · `day_count` · `points`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `currency` | string اختياري | رمز عملة ISO لعرض المبالغ. الافتراضي هو العملة الأساسية للمستخدم. |
| `end_date` | string اختياري | اليوم الأخير شاملاً. الافتراضي هو اليوم. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_points` | integer اختياري | الافتراضي 120. maximum = 20000 / minimum = 2 |
| `start_date` | string اختياري | اليوم الأول شاملاً. الافتراضي هو أقدم سجل. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### مثال استدعاء · tools/call

````
{
  "name": "get_snapshots",
  "arguments": {
    "max_points": 30
  }
}
````

## `list_liabilities`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد إجمالي الالتزامات بعملة التقرير وسجلات الالتزامات الفردية.

حقول النتيجة (حسب الحالة) · `currency` · `total` · `liabilities`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `currency` | string اختياري | رمز عملة ISO لعرض المبالغ. الافتراضي هو العملة الأساسية للمستخدم. |

### مثال استدعاء · tools/call

````
{
  "name": "list_liabilities",
  "arguments": {}
}
````

## `list_positions`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد المراكز المفتوحة والنقد مع المعرّفات والعملة الأصلية والوحدات والقيم والتكلفة والأوزان والوسوم. تتحكم currency بعملة التقرير.

حقول النتيجة (حسب الحالة) · `currency` · `as_of` · `positions`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `category` | string اختياري | مراكز هذه الفئة فقط. تشمل custom النقد والودائع والأصول المقيّمة يدوياً. stock · bond · option · future · fund · crypto · custom |
| `currency` | string اختياري | رمز عملة ISO لعرض المبالغ. الافتراضي هو العملة الأساسية للمستخدم. |

### مثال استدعاء · tools/call

````
{
  "name": "list_positions",
  "arguments": {
    "currency": "CNY"
  }
}
````

## `list_snapshot_records`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد معرّفات سجلات اللقطات المؤرخة ومصادرها لعرض التفاصيل أو الحذف.

حقول النتيجة (حسب الحالة) · `currency` · `records`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `end_date` | string اختياري | اليوم الأخير، YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer اختياري | الافتراضي 100. maximum = 500 / minimum = 1 |
| `start_date` | string اختياري | اليوم الأول، YYYY-MM-DD. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### مثال استدعاء · tools/call

````
{
  "name": "list_snapshot_records",
  "arguments": {
    "limit": 10
  }
}
````

## `set_base_currency`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تبديل عملة التقرير الأساسية للمحفظة.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `currency` | string مطلوب | رمز عملة ISO 4217، مثل USD أو SAR أو CNY. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "set_base_currency",
  "arguments": {
    "currency": "USD"
  }
}
````

## `update_fire_settings`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تعديل افتراضات FIRE. استخدم الإنفاق السنوي بالعملة الأساسية والنسب ككسور عشرية.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `annual_contribution` | number | null اختياري | المبلغ المضاف سنوياً بالعملة الأساسية؛ القيمة null تلقائية (صافي التدفقات الخارجية خلال الاثني عشر شهراً الماضية). minimum = 0 |
| `annual_spending` | number اختياري | تكلفة السنة الواحدة بالعملة الأساسية. exclusiveMinimum = 0 |
| `birth_year` | integer | null اختياري | مع plan_to_age للتخطيط حتى ذلك العمر؛ كلاهما null للتخطيط بمعدل السحب وحده. |
| `expected_return` | number اختياري | العائد السنوي ككسر عشري، للتوقع فقط. exclusiveMinimum = -1 / maximum = 1 |
| `include_dividends` | boolean اختياري | احتساب توزيعات الاثني عشر شهراً القادمة ضمن الدخل السلبي. |
| `include_interest` | boolean اختياري | احتساب فوائد الودائع لأجل للا ثني عشر شهراً القادمة ضمن الدخل السلبي. |
| `plan_to_age` | integer | null اختياري | العمر المستهدف للتخطيط؛ يجب أن يكون مستقبلياً. |
| `withdrawal_rate` | number اختياري | كسر عشري؛ 0.04 تمثل قاعدة 4%. توفر الصفحة 0.03 و0.035 و0.04 وأي معدل آخر. exclusiveMaximum = 1 / exclusiveMinimum = 0 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "update_fire_settings",
  "arguments": {
    "annual_spending": 36000,
    "withdrawal_rate": 0.04
  }
}
````

## أدلة ذات صلة

- [مرجع أدوات WorthTrail MCP](https://worthtrail.app/ar/mcp/tools/)
- [قراءة محفظتك وتسجيل صفقات الاستثمار عبر MCP](https://worthtrail.app/ar/mcp/)
- [سجل الإصدارات](https://worthtrail.app/ar/changelog/)

[التنزيل من App Store](https://apps.apple.com/app/id6777620163)

آخر تحديث 2026-12-12
