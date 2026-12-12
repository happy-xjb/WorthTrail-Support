[HTML](https://worthtrail.app/ar/mcp/tools/plans/)

# الالتزامات والودائع والخطط

الأذونات والمدخلات والنتائج وأمثلة الاستدعاء لمجموعة الالتزامات والودائع والخطط. تم التحقق مقابل v1.4.69. اقرأ [قواعد الأذونات والاستجابة والأخطاء وإعادة المحاولة المشتركة](https://worthtrail.app/ar/mcp/tools/#protocol).

## الأدوات في هذه الصفحة

- [`add_liability`](https://worthtrail.app/ar/mcp/tools/plans/#add_liability)
- [`delete_liability`](https://worthtrail.app/ar/mcp/tools/plans/#delete_liability)
- [`list_liability_transactions`](https://worthtrail.app/ar/mcp/tools/plans/#list_liability_transactions)
- [`list_plan_occurrences`](https://worthtrail.app/ar/mcp/tools/plans/#list_plan_occurrences)
- [`list_recurring_plans`](https://worthtrail.app/ar/mcp/tools/plans/#list_recurring_plans)
- [`list_term_deposit_events`](https://worthtrail.app/ar/mcp/tools/plans/#list_term_deposit_events)
- [`list_term_deposits`](https://worthtrail.app/ar/mcp/tools/plans/#list_term_deposits)
- [`open_term_deposit`](https://worthtrail.app/ar/mcp/tools/plans/#open_term_deposit)
- [`record_liability_increase`](https://worthtrail.app/ar/mcp/tools/plans/#record_liability_increase)
- [`record_liability_repayment`](https://worthtrail.app/ar/mcp/tools/plans/#record_liability_repayment)
- [`save_investment_plan`](https://worthtrail.app/ar/mcp/tools/plans/#save_investment_plan)
- [`save_repayment_plan`](https://worthtrail.app/ar/mcp/tools/plans/#save_repayment_plan)
- [`set_liability_balance`](https://worthtrail.app/ar/mcp/tools/plans/#set_liability_balance)
- [`set_plan_state`](https://worthtrail.app/ar/mcp/tools/plans/#set_plan_state)
- [`settle_term_deposit`](https://worthtrail.app/ar/mcp/tools/plans/#settle_term_deposit)
- [`update_liability`](https://worthtrail.app/ar/mcp/tools/plans/#update_liability)

## `add_liability`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين إنشاء التزام برصيده الافتتاحي وعملته.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `balance` | number مطلوب | المبلغ المستحق (يُسمح بـ 0 لبطاقة ائتمان أو خط ائتمان مسدَّد). minimum = 0 |
| `currency` | string مطلوب | رمز عملة ISO. |
| `name` | string مطلوب | اسم الالتزام. maxLength = 100 / minLength = 1 |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `notes` | string اختياري | ملاحظات اختيارية تظهر في WorthTrail. maxLength = 500 |
| `tags` | object اختياري | وسوم اختيارية بصيغة {"مجموعة الوسوم": "الوسم"} بالاسم أو المعرّف من list_tags؛ القيمة null تمسح المجموعة والمجموعات المتروكة تحتفظ بوسمها. أنشئ المجموعات أو الوسوم غير الموجودة أولاً عبر save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "add_liability",
  "arguments": {
    "name": "Loan",
    "currency": "USD",
    "balance": 10000
  }
}
````

## `delete_liability`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين الحذف الدائم للالتزام ودفتره وخطة سداده التلقائية.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `liability_id` | string مطلوب | من list_liabilities. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "delete_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_liability_transactions`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد رصيد الالتزام وسجلات السداد والزيادات والتصحيحات.

حقول النتيجة (حسب الحالة) · `liability` · `balance` · `state` · `transactions`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `liability_id` | string مطلوب | من list_liabilities. |
| `limit` | integer اختياري | الافتراضي 50. maximum = 500 / minimum = 1 |

### مثال استدعاء · tools/call

````
{
  "name": "list_liability_transactions",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005"
  }
}
````

## `list_plan_occurrences`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد سجلات تنفيذ خطط الاستثمار والسداد مقسّمة على صفحات.

حقول النتيجة (حسب الحالة) · `runs` · `next_offset`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `end_date` | string اختياري | مستحق في هذا اليوم أو قبله. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `limit` | integer اختياري | الافتراضي 200. maximum = 5000 / minimum = 1 |
| `offset` | integer اختياري | عدد الصفوف المتجاوزة للصفحة التالية. الافتراضي 0. minimum = 0 |
| `plan_id` | string اختياري | عمليات تنفيذ هذه الخطة فقط، من list_recurring_plans. |
| `plan_kind` | string اختياري |  investment · repayment |
| `start_date` | string اختياري | مستحق في هذا اليوم أو بعده. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### مثال استدعاء · tools/call

````
{
  "name": "list_plan_occurrences",
  "arguments": {
    "limit": 20
  }
}
````

## `list_recurring_plans`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد خطط الاستثمار والسداد مع خيار تضمين الخطط المنتهية.

حقول النتيجة (حسب الحالة) · `plans`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `include_ended` | boolean اختياري | تضمين الخطط المنتهية أيضاً. الافتراضي false. |

### مثال استدعاء · tools/call

````
{
  "name": "list_recurring_plans",
  "arguments": {
    "include_ended": true
  }
}
````

## `list_term_deposit_events`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد أحداث دورة حياة الوديعة بما فيها الفائدة والتسوية مقسّمة على صفحات.

حقول النتيجة (حسب الحالة) · `events` · `next_offset`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string اختياري | أحداث هذه الوديعة فقط. |
| `limit` | integer اختياري | الافتراضي 200. maximum = 5000 / minimum = 1 |
| `offset` | integer اختياري | عدد الصفوف المتجاوزة للصفحة التالية. الافتراضي 0. minimum = 0 |

### مثال استدعاء · tools/call

````
{
  "name": "list_term_deposit_events",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `list_term_deposits`

قراءة · عند تفعيل Agent Access وفتح التطبيق

يعيد الودائع لأجل ورأس المال وأسعار الفائدة وتاريخ الاستحقاق وتفاصيل التسوية.

حقول النتيجة (حسب الحالة) · `term_deposits`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `include_closed` | boolean اختياري | تضمين الودائع المستحقة والمسحوبة والمجددة أيضاً. الافتراضي false. |

### مثال استدعاء · tools/call

````
{
  "name": "list_term_deposits",
  "arguments": {}
}
````

## `open_term_deposit`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين فتح وديعة لأجل. أدخل مدة أو تاريخ استحقاق وسعر فائدة سنوياً ككسر عشري.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `annual_rate` | number مطلوب | سعر الفائدة السنوي الاسمي ككسر عشري: 0.0215 يعني 2.15%. maximum = 1 / minimum = 0 |
| `currency` | string مطلوب | رمز عملة ISO. |
| `name` | string مطلوب | اسم المنتج. maxLength = 100 / minLength = 1 |
| `principal` | number مطلوب |  exclusiveMinimum = 0 |
| `at_maturity` | string اختياري | الافتراضي confirm_manually: يطلب WorthTrail من المستخدم تأكيد المبلغ. confirm_manually · pay_out_automatically · renew_automatically |
| `cash_account_id` | string اختياري | حساب نقدي اختياري يُسحب منه رأس المال. |
| `institution` | string اختياري | اسم البنك أو المزود (اختياري). maxLength = 100 |
| `interest_destination` | string اختياري | وجهة الفائدة؛ يتطلب cash_account تحديد payout_cash_account_id. الافتراضي add_to_deposit. add_to_deposit · cash_account · external |
| `interest_frequency` | string اختياري | الافتراضي at_maturity. at_maturity · monthly · quarterly · semiannual · annual |
| `maturity_date` | string اختياري |  pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `notes` | string اختياري | ملاحظات اختيارية تظهر في WorthTrail. maxLength = 500 |
| `payout_cash_account_id` | string اختياري | الحساب النقدي الذي يستلم الفائدة ومبلغ الاستحقاق. |
| `start_date` | string اختياري | YYYY-MM-DD؛ الافتراضي هو اليوم ولا يمكن أن يكون في المستقبل. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `tags` | object اختياري | وسوم اختيارية بصيغة {"مجموعة الوسوم": "الوسم"} بالاسم أو المعرّف من list_tags؛ القيمة null تمسح المجموعة والمجموعات المتروكة تحتفظ بوسمها. أنشئ المجموعات أو الوسوم غير الموجودة أولاً عبر save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `term_days` | integer اختياري |  maximum = 18250 / minimum = 1 |
| `term_months` | integer اختياري |  maximum = 600 / minimum = 1 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "open_term_deposit",
  "arguments": {
    "name": "Six-month deposit",
    "currency": "USD",
    "principal": 1000,
    "annual_rate": 0.02,
    "term_months": 6
  }
}
````

## `record_liability_increase`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين زيادة التزام قائم بمبلغ موجب.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `amount` | number مطلوب | المبلغ المضاف إلى الدين. exclusiveMinimum = 0 |
| `liability_id` | string مطلوب | التزام نشط من list_liabilities. |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "record_liability_increase",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 250
  }
}
````

## `record_liability_repayment`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين دفعة سداد مع خيار التمويل من حساب نقدي.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `amount` | number مطلوب | المبلغ المسدَّد؛ لا يتجاوز المستحق. exclusiveMinimum = 0 |
| `liability_id` | string مطلوب | التزام نشط من list_liabilities. |
| `cash_account_id` | string اختياري | حساب نقدي اختياري تُدفع منه دفعة السداد. |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "record_liability_repayment",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200
  }
}
````

## `save_investment_plan`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين إنشاء أو تحديث خطة استثمار. تتطلب الخطط الجديدة الأصل ومبلغاً أو كمية.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `amount` | number اختياري | المبلغ لكل عملية شراء، أو الوحدات مع fixed_quantity. مطلوب للخطة الجديدة. exclusiveMinimum = 0 |
| `amount_mode` | string اختياري | استثمار مبلغ ثابت (الافتراضي) أو شراء عدد ثابت من الوحدات. fixed_amount · fixed_quantity |
| `asset_id` | string اختياري | الأصل المراد شراؤه من list_positions. مطلوب للخطة الجديدة. |
| `cash_account_id` | string اختياري | حساب نقدي اختياري بالعملة نفسها للدفع؛ القيمة null تزيله عند التعديل. |
| `day_of_month` | integer اختياري | للخطة الشهرية؛ يستخدم الشهر الأقصر آخر يوم فيه. الافتراضي يوم تاريخ البداية. maximum = 31 / minimum = 1 |
| `end_date` | string | null اختياري | تاريخ نهاية اختياري YYYY-MM-DD؛ القيمة null تزيله عند التعديل. |
| `fixed_price` | number اختياري | الشراء بهذا السعر في كل مرة بدلاً من سعر السوق. مطلوب للأصول المقيّمة يدوياً. exclusiveMinimum = 0 |
| `frequency` | string اختياري | مطلوب للخطة الجديدة. daily · weekly · biweekly · monthly |
| `plan_id` | string اختياري | خطة اختيارية للتعديل من list_recurring_plans. |
| `start_date` | string اختياري | اليوم الأول YYYY-MM-DD؛ اليوم أو لاحقاً. الافتراضي هو اليوم للخطة الجديدة. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string اختياري | التوقيت المحلي HH:mm. الافتراضي 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer اختياري | 1 للأحد … 7 للسبت للخطط الأسبوعية ونصف الشهرية. الافتراضي يوم الأسبوع لتاريخ البداية. maximum = 7 / minimum = 1 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "save_investment_plan",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "amount": 100,
    "frequency": "monthly"
  }
}
````

## `save_repayment_plan`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين إنشاء أو تحديث خطة سداد. تتطلب الخطط الجديدة التزاماً ومبلغ سداد.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `allows_negative_cash` | boolean اختياري | مواصلة السداد حتى لو انخفض رصيد الحساب النقدي دون الصفر. الافتراضي false. |
| `amount` | number اختياري | المبلغ المسدَّد في كل مرة. مطلوب للخطة الجديدة. exclusiveMinimum = 0 |
| `cash_account_id` | string اختياري | حساب نقدي اختياري بالعملة نفسها للدفع؛ القيمة null تزيله عند التعديل. |
| `day_of_month` | integer اختياري | للخطة الشهرية؛ يستخدم الشهر الأقصر آخر يوم فيه. الافتراضي يوم تاريخ البداية. maximum = 31 / minimum = 1 |
| `end_date` | string | null اختياري | تاريخ نهاية اختياري YYYY-MM-DD؛ القيمة null تزيله عند التعديل. |
| `frequency` | string اختياري | مطلوب للخطة الجديدة. daily · weekly · biweekly · monthly |
| `liability_id` | string اختياري | من list_liabilities. مطلوب للخطة الجديدة. |
| `plan_id` | string اختياري | خطة اختيارية للتعديل من list_recurring_plans. |
| `start_date` | string اختياري | اليوم الأول YYYY-MM-DD؛ اليوم أو لاحقاً. الافتراضي هو اليوم للخطة الجديدة. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `time` | string اختياري | التوقيت المحلي HH:mm. الافتراضي 09:00. pattern = "^\\d{2}:\\d{2}$" |
| `weekday` | integer اختياري | 1 للأحد … 7 للسبت للخطط الأسبوعية ونصف الشهرية. الافتراضي يوم الأسبوع لتاريخ البداية. maximum = 7 / minimum = 1 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "save_repayment_plan",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "amount": 200,
    "frequency": "monthly"
  }
}
````

## `set_liability_balance`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تصحيح الرصيد المستحق فعلياً.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `balance` | number مطلوب | المبلغ المستحق في ذلك التاريخ. minimum = 0 |
| `liability_id` | string مطلوب | من list_liabilities. |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "set_liability_balance",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "balance": 8500
  }
}
````

## `set_plan_state`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين إيقاف خطة متكررة مؤقتاً أو استئنافها أو إنهاءها.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `plan_id` | string مطلوب | من list_recurring_plans. |
| `state` | string مطلوب |  paused · active · ended |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "set_plan_state",
  "arguments": {
    "plan_id": "00000000-0000-4000-8000-000000000007",
    "state": "paused"
  }
}
````

## `settle_term_deposit`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تسوية الاستحقاق أو السحب المبكر. يتطلب السحب الجزئي تحديد رأس المال.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | معرّف asset_id للوديعة من list_term_deposits. |
| `kind` | string مطلوب |  maturity · full_withdrawal · partial_withdrawal |
| `cash_account_id` | string اختياري | حساب نقدي اختياري بالعملة نفسها يستلم الأموال. |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `fee` | number اختياري |  minimum = 0 |
| `interest` | number اختياري | الفائدة المستلمة معها. minimum = 0 |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `penalty` | number اختياري | غرامة السحب المبكر إن وجدت. minimum = 0 |
| `principal` | number اختياري | رأس المال المسحوب؛ الافتراضي كامل المبلغ. مطلوب مع partial_withdrawal. exclusiveMinimum = 0 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "settle_term_deposit",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "kind": "partial_withdrawal",
    "principal": 100
  }
}
````

## `update_liability`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تعديل اسم الالتزام أو تاريخ بدايته أو ملاحظاته أو وسومه.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `liability_id` | string مطلوب | من list_liabilities. |
| `name` | string اختياري | الاسم الجديد. maxLength = 100 / minLength = 1 |
| `notes` | string اختياري | ملاحظات اختيارية تظهر في WorthTrail. maxLength = 500 |
| `start_date` | string اختياري | وقت بداية الرصيد الافتتاحي: ISO 8601 أو YYYY-MM-DD لمنتصف النهار. اتركه فارغاً للإبقاء على البداية الحالية. لا يمكن أن يكون بعد الآن أو بعد أول قيد لاحق أو بداية خطة سداد تلقائية. |
| `tags` | object اختياري | وسوم اختيارية بصيغة {"مجموعة الوسوم": "الوسم"} بالاسم أو المعرّف من list_tags؛ القيمة null تمسح المجموعة والمجموعات المتروكة تحتفظ بوسمها. أنشئ المجموعات أو الوسوم غير الموجودة أولاً عبر save_tag_group. additionalProperties = {"type": ["string", "null"]} |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "update_liability",
  "arguments": {
    "liability_id": "00000000-0000-4000-8000-000000000005",
    "name": "Home loan"
  }
}
````

## أدلة ذات صلة

- [مرجع أدوات WorthTrail MCP](https://worthtrail.app/ar/mcp/tools/)
- [قراءة محفظتك وتسجيل صفقات الاستثمار عبر MCP](https://worthtrail.app/ar/mcp/)
- [سجل الإصدارات](https://worthtrail.app/ar/changelog/)

[التنزيل من App Store](https://apps.apple.com/app/id6777620163)

آخر تحديث 2026-12-12
