[HTML](https://worthtrail.app/ar/mcp/tools/options/)

# عقود الخيارات والتسوية

الأذونات والمدخلات والنتائج وأمثلة الاستدعاء لمجموعة عقود الخيارات والتسوية. تم التحقق مقابل v1.4.69. اقرأ [قواعد الأذونات والاستجابة والأخطاء وإعادة المحاولة المشتركة](https://worthtrail.app/ar/mcp/tools/#protocol).

## الأدوات في هذه الصفحة

- [`add_option_position`](https://worthtrail.app/ar/mcp/tools/options/#add_option_position)
- [`record_option_assignment`](https://worthtrail.app/ar/mcp/tools/options/#record_option_assignment)
- [`record_option_expiration`](https://worthtrail.app/ar/mcp/tools/options/#record_option_expiration)
- [`search_option_chain`](https://worthtrail.app/ar/mcp/tools/options/#search_option_chain)

## `add_option_position`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين فتح مركز شراء أو بيع لخيار من نتيجة بحث أو شروط عقد يدوية. يعيد asset_id.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo` · `asset_id`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `premium` | number مطلوب | علاوة التنفيذ لكل سهم بعملة العقد. minimum = 0 |
| `quantity` | integer مطلوب | عدد صحيح غير صفري من العقود. الموجب للشراء المفتوح والسالب للبيع المفتوح. |
| `cash_account_id` | string اختياري | حساب نقدي اختياري بالعملة نفسها. يدفع الشراء (الكمية×العلاوة×المضاعف+الرسوم) ويستلم البيع (|الكمية|×العلاوة×المضاعف−الرسوم). |
| `currency` | string اختياري | رمز عملة العقد ISO عند الإدخال اليدوي. الافتراضي USD. |
| `current_price` | number اختياري | علاوة السوق الحالية الاختيارية لكل سهم للعقود اليدوية/التاريخية. الافتراضي هو premium. minimum = 0 |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `expiration` | string اختياري | تاريخ الانتهاء YYYY-MM-DD (مطلوب عند إغفال result_id). تُسمح التواريخ الماضية للتعبئة التاريخية. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `fee` | number اختياري | عمولة أو رسوم افتتاحية اختيارية بعملة العقد. minimum = 0 |
| `multiplier` | number اختياري | مضاعف العقد (الأسهم لكل عقد) عند الإدخال اليدوي. الافتراضي 100. exclusiveMinimum = 0 |
| `name` | string اختياري | اسم عرض بديل اختياري. maxLength = 100 |
| `notes` | string اختياري | ملاحظات اختيارية تظهر في WorthTrail. maxLength = 500 |
| `result_id` | string اختياري | من search_option_chain للعقود المتابعة سوقياً. اتركه فارغاً عند إدخال حقول العقد يدوياً. |
| `side` | string اختياري | نوع الخيار: call أو put (مطلوب عند إغفال result_id). call · put |
| `strike` | number اختياري | سعر التنفيذ لكل سهم (مطلوب عند إغفال result_id). exclusiveMinimum = 0 |
| `tags` | object اختياري | وسوم اختيارية بصيغة {"مجموعة الوسوم": "الوسم"} بالاسم أو المعرّف من list_tags؛ القيمة null تمسح المجموعة والمجموعات المتروكة تحتفظ بوسمها. أنشئ المجموعات أو الوسوم غير الموجودة أولاً عبر save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `underlying` | string اختياري | رمز الأصل الأساسي (مطلوب عند إغفال result_id)، مثل AMD. maxLength = 30 / minLength = 1 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين التخصيص أو التنفيذ وتسليم الأصل الأساسي والتسوية النقدية الاختيارية. طابق الأصل الأساسي واتجاه العقد.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | مركز الخيار المفتوح من list_positions. |
| `adjust_stock_cost_by_premium` | boolean اختياري | عند شراء الأسهم، تُدمج صافي علاوة الخيار في تكلفة السهم (وفق منهجية IBKR) ويُضبط الربح المحقق للخيار على 0. الافتراضي true. |
| `cash_account_id` | string اختياري | حساب نقدي اختياري بالعملة نفسها يدفع ثمن الأسهم المكتسبة أو يستلم عائد البيع. |
| `create_manual_underlying` | boolean اختياري | اضبطه على true لإنشاء حيازة سهم مقيّمة يدوياً (دون مصدر بيانات سوق) عند شراء الأسهم دون underlying_asset_id أو underlying_result_id. الافتراضي false. |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `kind` | string اختياري | الافتراضي assignment لخيارات البيع وexercise لخيارات الشراء. assignment · exercise |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `stock_fee` | number اختياري | عمولة اختيارية على طرف تسليم الأسهم. minimum = 0 |
| `underlying_asset_id` | string اختياري | حيازة مفتوحة قائمة للسهم الأساسي لإضافة الأسهم إليها أو البيع منها. مطلوب عند البيع، وعند الشراء مرّر أحد underlying_asset_id أو underlying_result_id أو create_manual_underlying: true. |
| `underlying_result_id` | string اختياري | من search_assets، يُستخدم عندما ينشئ شراء الأسهم مركز سهم جديداً متابعاً سوقياً. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين إغلاق عقد خيار منتهٍ بلا قيمة، مع رسوم اختيارية.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | مركز الخيار المفتوح من list_positions. |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `fee` | number اختياري | رسوم انتهاء أو تسوية اختيارية بعملة العقد. minimum = 0 |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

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

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد تواريخ انتهاء الخيارات والعقود المطابقة لأصل أساسي مع معرّفات نتائج البحث.

حقول النتيجة (حسب الحالة) · `underlying` · `expirations` · `contracts`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `underlying` | string مطلوب | رمز الأصل الأساسي، مثل AMD أو KO أو META أو AAPL. maxLength = 30 / minLength = 1 |
| `expiration` | string اختياري | تاريخ انتهاء اختياري (YYYY-MM-DD). اتركه فارغاً لسرد تواريخ الانتهاء المتاحة وأقرب سلسلة. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `max_strike` | number اختياري | مرشح اختياري للحد الأقصى لسعر التنفيذ. minimum = 0 |
| `min_strike` | number اختياري | مرشح اختياري للحد الأدنى لسعر التنفيذ. minimum = 0 |
| `side` | string اختياري | مرشح اختياري لعقود call أو put. call · put |
| `source` | string اختياري | مصدر بيانات الخيارات. الافتراضي yahooFinance. yahooFinance · webull |

### مثال استدعاء · tools/call

````
{
  "name": "search_option_chain",
  "arguments": {
    "underlying": "AAPL",
    "side": "put"
  }
}
````

## أدلة ذات صلة

- [مرجع أدوات WorthTrail MCP](https://worthtrail.app/ar/mcp/tools/)
- [قراءة محفظتك وتسجيل صفقات الاستثمار عبر MCP](https://worthtrail.app/ar/mcp/)
- [سجل الإصدارات](https://worthtrail.app/ar/changelog/)

[التنزيل من App Store](https://apps.apple.com/app/id6777620163)

آخر تحديث 2026-12-12
