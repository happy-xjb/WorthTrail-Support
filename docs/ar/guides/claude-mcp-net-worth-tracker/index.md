[HTML](https://worthtrail.app/ar/guides/claude-mcp-net-worth-tracker/)

# استخدام Claude Code لقراءة محفظتك وتسجيل صفقة

شغّل Claude Code على جهاز Mac الذي يعمل عليه WorthTrail أو على حاسوب قريب على نفس شبكة Wi-Fi الموثوقة مع iPhone أو iPad. ابدأ بقراءة مثل «ما إجمالي أصولي والتزاماتي؟» وفعّل التسجيل فقط عند الحاجة لإدخال قيود.

## الاتصال من الطرفية

- على Mac افتح وصول الوكيل. وعلى iPhone أو iPad ابدأ الجلسة واسمح بإذن الشبكة المحلية وأبقِ الشاشة مفتوحة على شبكة Wi-Fi موثوقة.
- استخدم العنوان والرمز المعروضين في WorthTrail لتسجيل الخادم بالأمر التالي (استبدل العنوان بعرض الهاتف في جلسة LAN).
- في Claude Code افتح `/mcp` للتحقق من الاتصال واطلب `get_net_worth` و`list_positions` قبل تفعيل الكتابة.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## من أول قراءة إلى قيد مؤكّد

جرّب «أي صناديقي لديه تكلفة مسجّلة؟» ثم فعّل السماح للوكلاء بتسجيل التغييرات واطلب معاينة شراء 12 وحدة إضافية بسعر 8.50 بعملة الصندوق. راجع الأصل والتاريخ والسعر وحساب النقد ثم وافق ليعتمد Claude القيد برمز التأكيد.

## Claude Desktop والموصلات البعيدة

الأمر أعلاه يضبط Claude Code، بينما تتصل موصلات Anthropic البعيدة من السحابة ولا تستطيع الوصول مباشرة إلى نقطة HTTP محلية على جهازك. [وثائق Claude Code MCP](https://code.claude.com/docs/en/mcp) · [متطلبات موصلات Anthropic](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## الأسئلة الشائعة

### يعرض هاتفي عنواناً لكن Claude لا يستطيع الاتصال، ماذا أتحقق منه؟

استخدم عنوان ومنفذ LAN الظاهرين وأبقِ الشاشة مفتوحة واستخدم أحدث رمز؛ فعنوان 127.0.0.1 على الحاسوب يشير إلى الحاسوب نفسه.

توفّرت دفعات المعاملات الأصلية على Mac في 1.4.64 وجلسات الشبكة المحلية على iPhone وiPad في 1.4.65. المراجعة على 1.4.69.

## أدلة ذات صلة

- [قراءة محفظتك وتسجيل صفقات الاستثمار عبر MCP](https://worthtrail.app/ar/mcp/)
- [إدخال كشف صفقات تاريخية في دفعة واحدة معتمدة](https://worthtrail.app/ar/guides/bulk-investment-transactions/)
- [تسجيل صفقات الأسهم والصناديق باستخدام Codex](https://worthtrail.app/ar/guides/codex-investment-tracking/)
- [صفقات الاستثمار والنقد](https://worthtrail.app/ar/mcp/tools/transactions/)

[التنزيل من App Store](https://apps.apple.com/app/id6777620163)

آخر تحديث 2026-12-12
