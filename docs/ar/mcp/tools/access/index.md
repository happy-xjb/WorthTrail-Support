[HTML](https://worthtrail.app/ar/mcp/tools/access/)

# تغييرات الوكيل والنسخ الاحتياطي

الأذونات والمدخلات والنتائج وأمثلة الاستدعاء لمجموعة تغييرات الوكيل والنسخ الاحتياطي. تم التحقق مقابل v1.4.69. اقرأ [قواعد الأذونات والاستجابة والأخطاء وإعادة المحاولة المشتركة](https://worthtrail.app/ar/mcp/tools/#protocol).

## الأدوات في هذه الصفحة

- [`get_backup_status`](https://worthtrail.app/ar/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/ar/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/ar/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/ar/mcp/tools/access/#upload_backup)

## `get_backup_status`

قراءة · عند تفعيل وصول الوكلاء وفتح التطبيق

يعيد توفر iCloud وتواريخ النسخ الاحتياطي وحالة التغييرات المحلية لإجراء النسخ الصريح.

حقول النتيجة (حسب الحالة) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

لا توجد معاملات.

### مثال استدعاء · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

قراءة · عند تفعيل وصول الوكلاء وفتح التطبيق

يعيد تغييرات الوكيل المحلية الأخيرة وأهليتها للتراجع.

حقول النتيجة (حسب الحالة) · `changes`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `limit` | integer اختياري | الافتراضي 20. maximum = 200 / minimum = 1 |

### مثال استدعاء · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين التراجع عن تغيير مؤهل. لا ينشئ التراجع نفسه سجل تغيير جديداً قابلاً للتراجع.

حقول النتيجة (حسب الحالة) · `status` · `preview`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `change_id` | string مطلوب | من list_agent_changes. |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

كتابة · يتطلب إذن التسجيل وتأكيد المعاينة

يعاين رفع نسخة احتياطية إلى قاعدة بيانات iCloud الخاصة. قد تمنع نسخة سحابية أحدث عملية الرفع.

حقول النتيجة (حسب الحالة) · `status` · `preview` · `change_id` · `can_undo`

| المعامل | النوع والإلزامية | المعنى والافتراضيات والقيود |
| --- | --- | --- |
| `confirmation` | string اختياري | الرمز الناتج عن معاينة هذه الأداة. اتركه فارغاً للحصول على المعاينة. |

### مثال استدعاء · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## أدلة ذات صلة

- [مرجع أدوات WorthTrail MCP](https://worthtrail.app/ar/mcp/tools/)
- [قراءة محفظتك وتسجيل صفقات الاستثمار عبر MCP](https://worthtrail.app/ar/mcp/)
- [سجل الإصدارات](https://worthtrail.app/ar/changelog/)

[التنزيل من App Store](https://apps.apple.com/app/id6777620163)

آخر تحديث 2026-12-12
