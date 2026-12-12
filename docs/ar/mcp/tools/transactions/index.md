[HTML](https://worthtrail.app/ar/mcp/tools/transactions/)

# صفقات الاستثمار والنقد

الأذونات والمدخلات والنتائج وأمثلة الاستدعاء لمجموعة صفقات الاستثمار والنقد. تم التحقق مقابل v1.4.69. اقرأ [قواعد الأذونات والاستجابة والأخطاء وإعادة المحاولة المشتركة](https://worthtrail.app/ar/mcp/tools/#protocol).

## الأدوات في هذه الصفحة

- [`correct_holding`](https://worthtrail.app/ar/mcp/tools/transactions/#correct_holding)
- [`delete_transaction`](https://worthtrail.app/ar/mcp/tools/transactions/#delete_transaction)
- [`list_history`](https://worthtrail.app/ar/mcp/tools/transactions/#list_history)
- [`list_transactions`](https://worthtrail.app/ar/mcp/tools/transactions/#list_transactions)
- [`record_batch_transactions`](https://worthtrail.app/ar/mcp/tools/transactions/#record_batch_transactions)
- [`record_buy`](https://worthtrail.app/ar/mcp/tools/transactions/#record_buy)
- [`record_cash_change`](https://worthtrail.app/ar/mcp/tools/transactions/#record_cash_change)
- [`record_cash_fee`](https://worthtrail.app/ar/mcp/tools/transactions/#record_cash_fee)
- [`record_cash_interest`](https://worthtrail.app/ar/mcp/tools/transactions/#record_cash_interest)
- [`record_cash_transfer`](https://worthtrail.app/ar/mcp/tools/transactions/#record_cash_transfer)
- [`record_corporate_action`](https://worthtrail.app/ar/mcp/tools/transactions/#record_corporate_action)
- [`record_sell`](https://worthtrail.app/ar/mcp/tools/transactions/#record_sell)
- [`record_unit_yield`](https://worthtrail.app/ar/mcp/tools/transactions/#record_unit_yield)
- [`update_cash_transaction`](https://worthtrail.app/ar/mcp/tools/transactions/#update_cash_transaction)
- [`update_transaction`](https://worthtrail.app/ar/mcp/tools/transactions/#update_transaction)

## `correct_holding`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تصحيحاً مؤرخاً للكمية الفعلية للأصل أو تكلفته وفق كشف الوسيط.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | أصل من list_positions. |
| `average_cost` | number اختياري | متوسط التكلفة لكل وحدة بعملة الأصل. minimum = 0 |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `diluted_cost` | number اختياري | التكلفة المخففة لكل وحدة بعملة الأصل بدلاً من average_cost. minimum = 0 |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `quantity` | number اختياري | الإجمالي الذي ينبغي أن يملكه الأصل في ذلك التاريخ. الافتراضي هو الكمية الحالية (تصحيح للتكلفة فقط). |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "correct_holding",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 20,
    "average_cost": 125
  }
}
````

## `delete_transaction`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين حذف سجل أصل أو نقد أو التزام مؤهل وإعادة حساب رصيده. لا يمكن التراجع عن الحذف.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `transaction_id` | string مطلوب | من list_transactions أو list_liability_transactions. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "delete_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `list_history`

قراءة · عند تفعيل وصول الوكلاء وفتح التطبيق

يعيد خطاً زمنياً مقسّماً على صفحات لكامل المحفظة حسب التاريخ أو الأصل أو الالتزام أو الفئة أو النوع.

حقول النتيجة (حسب الحالة) · `records` · `next_offset`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string اختياري | السجلات المتعلقة بهذا الأصل فقط، مفتوحاً أو مغلقاً. |
| `category` | string اختياري |  trades · corporateActions · cash · income · liabilities · termDeposits |
| `end_date` | string اختياري | في هذا اليوم أو قبله. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `kind` | string اختياري |  buy · sell · closePosition · setQuantity · cashIn · cashOut · transfer · openingBalance · dividend · interest · unitYield · liabilityRepayment · liabilityIncrease · liabilityAdjustment · liabilityOpening · depositOpening · depositTopUp · depositInterest · depositWithdrawal · depositMaturity · depositSale · depositRenewal · split · reverseSplit · bonusIssue |
| `liability_id` | string اختياري | السجلات المتعلقة بهذا الالتزام فقط. |
| `limit` | integer اختياري | الافتراضي 200. maximum = 5000 / minimum = 1 |
| `offset` | integer اختياري | عدد الصفوف المتجاوزة للصفحة التالية. الافتراضي 0. minimum = 0 |
| `start_date` | string اختياري | في هذا اليوم أو بعده. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |

### مثال استدعاء · tools/call

````
{
  "name": "list_history",
  "arguments": {
    "start_date": "2026-06-01",
    "end_date": "2026-06-30"
  }
}
````

## `list_transactions`

قراءة · عند تفعيل وصول الوكلاء وفتح التطبيق

يعيد الصفقات والتصحيحات لأصل واحد أو قيود حساب نقدي واحد مع معرّفات السجلات.

حقول النتيجة (حسب الحالة) · `asset` · `cash_account` · `currency` · `trades` · `entries`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | أصل مفتوح أو مغلق أو حساب نقدي من list_positions أو list_closed_positions. |
| `limit` | integer اختياري | الافتراضي 50. maximum = 500 / minimum = 1 |

### مثال استدعاء · tools/call

````
{
  "name": "list_transactions",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001"
  }
}
````

## `record_batch_transactions`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يتحقق مسبقاً من 1 إلى 100 صف بالترتيب المرسل ويعيد معاينة لكل صف أو validation_failed. يغطي تأكيد واحد وسجل تغيير واحد الدفعة كاملة.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `items` | array[object] مطلوب | قائمة مرتبة لكائنات المعاملات. يتطلب كل كائن الحقل type (أحد: cash_change أو cash_interest أو cash_fee أو cash_transfer أو buy أو sell) مع نفس حقول الأداة الفردية المقابلة دون confirmation. maxItems = 100 / minItems = 1 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "record_batch_transactions",
  "arguments": {
    "items": [
      {
        "type": "buy",
        "asset_id": "00000000-0000-4000-8000-000000000001",
        "quantity": 5,
        "price": 80,
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "date": "2026-06-02"
      },
      {
        "type": "cash_fee",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 2,
        "date": "2026-06-03"
      },
      {
        "type": "cash_interest",
        "cash_account_id": "00000000-0000-4000-8000-000000000002",
        "amount": 4,
        "date": "2026-06-04"
      }
    ]
  }
}
````

## `record_buy`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين عملية شراء أو اكتتاب صندوق مؤكد على أصل قائم. يلزم السعر عند وجود رسوم أو تسوية نقدية بالعملة نفسها.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | الأصل من list_positions. |
| `quantity` | number مطلوب | الوحدات المتداولة. exclusiveMinimum = 0 |
| `cash_account_id` | string اختياري | حساب نقدي اختياري بالعملة نفسها يدفع قيمة الشراء أو يستلم عائد البيع. |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `fee` | number اختياري | رسوم صفقة اختيارية (عمولة/ضريبة) بعملة الأصل. تُضاف إلى تكلفة الشراء والتدفق الخارج وتُخصم من الربح المحقق وعائد البيع. تتطلب price. minimum = 0 |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `price` | number اختياري | سعر اختياري لكل وحدة بعملة الأصل. بدونه تتغير الكمية دون متوسط التكلفة ولا يسجل البيع ربحاً محققاً. مطلوب مع cash_account_id. minimum = 0 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "record_buy",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 10,
    "price": 125,
    "fee": 1,
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "date": "2026-06-02T10:30:00-04:00"
  }
}
````

## `record_cash_change`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين إيداعاً أو سحباً نقدياً بعملة الحساب باستخدام مبلغ بإشارة.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `amount` | number مطلوب | مبلغ بإشارة بعملة الحساب. |
| `cash_account_id` | string مطلوب | الحساب النقدي من list_positions (من نوع cash). |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "record_cash_change",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 500
  }
}
````

## `record_cash_fee`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين مصروفاً استثمارياً مستقلاً يُخصم من النقد. أدخل مبلغ رسوم موجباً.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `amount` | number مطلوب | مبلغ رسوم موجب بعملة الحساب. exclusiveMinimum = 0 |
| `cash_account_id` | string مطلوب | الحساب النقدي الذي يدفع الرسوم من list_positions (من نوع cash). |
| `asset_id` | string اختياري | أصل اختياري ترتبط به هذه الرسوم (مثل رسوم حفظ ADR). |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "record_cash_fee",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 2
  }
}
````

## `record_cash_interest`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين فائدة موجبة تُضاف إلى النقد وتُحتسب ضمن دخل الاستثمار.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `amount` | number مطلوب | مبلغ فائدة موجب بعملة الحساب. exclusiveMinimum = 0 |
| `cash_account_id` | string مطلوب | الحساب النقدي الذي يحصل على الفائدة من list_positions (من نوع cash). |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "record_cash_interest",
  "arguments": {
    "cash_account_id": "00000000-0000-4000-8000-000000000002",
    "amount": 4
  }
}
````

## `record_cash_transfer`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تحويلاً نقدياً أو صرف عملات مرتبطاً مع العمولة. أدخل المبلغ المستلم في حساب الوجهة لصرف العملات.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `amount` | number مطلوب | المبلغ الخارج من حساب المصدر بعملة المصدر. exclusiveMinimum = 0 |
| `from_cash_account_id` | string مطلوب | الحساب الذي تخرج منه الأموال. |
| `to_cash_account_id` | string مطلوب | الحساب الذي تصل إليه الأموال. |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `fee` | number اختياري | عمولة تحويل أو صرف عملات اختيارية بعملة حساب الرسوم. تُحتسب مصروفاً استثمارياً وتُلغى ذرياً مع التحويل. minimum = 0 |
| `fee_account` | string اختياري | الحساب الذي يدفع الرسوم. الافتراضي destination لصرف العملات وsource لتحويلات العملة نفسها. source · destination |
| `fee_cash_account_id` | string اختياري | حساب نقدي ثالث اختياري يدفع الرسوم (مثل عمولة USD على صرف HKD→CNY). يتجاوز fee_account. |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `received_amount` | number اختياري | المبلغ الواصل إلى حساب الوجهة بعملته. مطلوب لصرف العملات ويُغفل (أو يطابق amount) لتحويلات العملة نفسها. exclusiveMinimum = 0 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "record_cash_transfer",
  "arguments": {
    "from_cash_account_id": "00000000-0000-4000-8000-000000000002",
    "to_cash_account_id": "00000000-0000-4000-8000-000000000003",
    "amount": 100,
    "received_amount": 720
  }
}
````

## `record_corporate_action`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تجزئة سهم أو تجزئة عكسية أو أسهم منحة لأصل مؤهل باستخدام تاريخ الاستحقاق والنسبة.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | أصل مدرج من list_positions. |
| `denominator` | integer مطلوب | الأسهم قبل الإجراء (مثل 1 لتجزئة 3 مقابل 1، و5 لتجزئة عكسية 1 مقابل 5، و10 لمنحة 2 لكل 10). يجب أن يختلف عن numerator. minimum = 1 |
| `ex_date` | string مطلوب | تاريخ الاستحقاق (YYYY-MM-DD) الذي تسري فيه التجزئة أو أسهم المنحة. pattern = "^\\d{4}-\\d{2}-\\d{2}$" |
| `numerator` | integer مطلوب | الأسهم بعد الإجراء (مثل 3 لتجزئة 3 مقابل 1، و1 لتجزئة عكسية 1 مقابل 5، و12 لمنحة 2 لكل 10). minimum = 1 |
| `kind` | string اختياري | نوع الإجراء الاختياري؛ الافتراضي split عندما يكون numerator > denominator وإلا reverse_split. split · reverse_split · bonus_issue |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "record_corporate_action",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "ex_date": "2026-06-02",
    "numerator": 3,
    "denominator": 1
  }
}
````

## `record_sell`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين عملية بيع أو استرداد صندوق ضمن الوحدات المتاحة. يحسب البيع المسعّر الربح المحقق عند توفر التكلفة.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | الأصل من list_positions. |
| `quantity` | number مطلوب | الوحدات المتداولة. exclusiveMinimum = 0 |
| `cash_account_id` | string اختياري | حساب نقدي اختياري بالعملة نفسها يدفع قيمة الشراء أو يستلم عائد البيع. |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `fee` | number اختياري | رسوم صفقة اختيارية (عمولة/ضريبة) بعملة الأصل. تُضاف إلى تكلفة الشراء والتدفق الخارج وتُخصم من الربح المحقق وعائد البيع. تتطلب price. minimum = 0 |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `price` | number اختياري | سعر اختياري لكل وحدة بعملة الأصل. بدونه تتغير الكمية دون متوسط التكلفة ولا يسجل البيع ربحاً محققاً. مطلوب مع cash_account_id. minimum = 0 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "record_sell",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 3,
    "price": 130,
    "fee": 1
  }
}
````

## `record_unit_yield`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين دخلاً مستلماً على شكل وحدات إضافية من الأصل.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `asset_id` | string مطلوب | أصل من list_positions. |
| `quantity` | number مطلوب | الوحدات المستلمة. exclusiveMinimum = 0 |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "record_unit_yield",
  "arguments": {
    "asset_id": "00000000-0000-4000-8000-000000000001",
    "quantity": 0.5
  }
}
````

## `update_cash_transaction`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تعديل قيد نقدي مدعوم أو تحويل صرف عملات مرتبط. تعتمد الحقول الصالحة على النوع.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `transaction_id` | string مطلوب | معرّف قيد نقدي من list_transactions. |
| `amount` | number اختياري | المبلغ الجديد بعملة القيد (بإشارة لـ manualAdjustment، و>= 0 لـ openingBalance، و> 0 للتحويلات والصرف). |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `fee` | number | null اختياري | للتحويلات أو صرف العملات فقط: مبلغ الرسوم الجديد بعملة حساب الرسوم؛ null أو 0 يزيل الرسوم المرفقة. minimum = 0 |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `received_amount` | number اختياري | لصرف العملات فقط: المبلغ الجديد المستلم بعملة الوجهة. exclusiveMinimum = 0 |
| `sent_amount` | number اختياري | لصرف العملات فقط: المبلغ الجديد المرسل بعملة المصدر. exclusiveMinimum = 0 |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "update_cash_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "amount": 480
  }
}
````

## `update_transaction`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين تعديل صفقة أو تصحيح حيازة أو عائد وحدات. تعتمد الحقول القابلة للتعديل على نوع السجل.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `transaction_id` | string مطلوب | معرّف شراء أو بيع أو تصحيح حيازة من list_transactions. |
| `action` | string اختياري | الافتراضي هو النوع الحالي. ليس لتصحيح الحيازة. buy · sell |
| `average_cost` | number | null اختياري | متوسط التكلفة لكل وحدة لتصحيح الحيازة؛ تتركه null ليُحسب بسعر السوق. لتصحيح الحيازة فقط. minimum = 0 |
| `date` | string اختياري | وقت الحدوث: ISO 8601 (بالتوقيت المحلي إن خلا من الإزاحة) أو YYYY-MM-DD لمنتصف ذلك اليوم. الافتراضي هو الآن ولا يمكن أن يكون في المستقبل. |
| `fee` | number | null اختياري | رسوم الصفقة بعملة الأصل؛ null أو 0 يمسحها. الافتراضي الرسوم الحالية. ليس لتصحيح الحيازة. minimum = 0 |
| `note` | string اختياري | ملاحظة اختيارية تظهر في WorthTrail. maxLength = 500 |
| `price` | number | null اختياري | السعر لكل وحدة بعملة الأصل؛ null يمسحه. الافتراضي السعر الحالي. ليس لتصحيح الحيازة. minimum = 0 |
| `quantity` | number اختياري | وحدات الصفقة (أكبر من صفر) أو الكمية التي يضبطها التصحيح. الافتراضي القيمة الحالية. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "update_transaction",
  "arguments": {
    "transaction_id": "00000000-0000-4000-8000-000000000004",
    "quantity": 4,
    "price": 120
  }
}
````

## أدلة ذات صلة

- [مرجع أدوات WorthTrail MCP](https://worthtrail.app/ar/mcp/tools/)
- [قراءة محفظتك وتسجيل صفقات الاستثمار عبر MCP](https://worthtrail.app/ar/mcp/)
- [سجل الإصدارات](https://worthtrail.app/ar/changelog/)

[التنزيل من App Store](https://apps.apple.com/app/id6777620163)

آخر تحديث 2026-12-12
