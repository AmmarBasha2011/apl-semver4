Last updated: 2026-12-04

# مكتبة semver4 للغة APL

مكتبة semver4 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `semver4`.

## التثبيت

```
عمار مكتبة تحميل semver4
```

أو من داخل مشروعك:

```apl
استورد semver4
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `semver4`، فلازم تكون متسطبة:

```
pip install semver4
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 30، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون` | `semver4.baseversion.BaseVersion` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_جسون_ديك` | `semver4.baseversion.BaseVersion.json_dec` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_جسون_ديكود_فونكتيون` | `semver4.baseversion.BaseVersion.json_decode_function` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_جسون_ينك` | `semver4.baseversion.BaseVersion.json_enc` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_جسون_ينكود_فونكتيون` | `semver4.baseversion.BaseVersion.json_encode_function` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_جلب_فاليد_فيرسيون_ريجيكس` | `semver4.baseversion.BaseVersion.get_valid_version_regex` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ديك` | `semver4.baseversion.BaseVersion.dec` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ديك_باتش` | `semver4.baseversion.BaseVersion.dec_patch` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ديك_فيكس` | `semver4.baseversion.BaseVersion.dec_fix` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ديك_ماجور` | `semver4.baseversion.BaseVersion.dec_major` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ديك_مينور` | `semver4.baseversion.BaseVersion.dec_minor` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_فاليدات` | `semver4.baseversion.BaseVersion.validate` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ينك` | `semver4.baseversion.BaseVersion.inc` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ينك_باتش` | `semver4.baseversion.BaseVersion.inc_patch` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ينك_فيكس` | `semver4.baseversion.BaseVersion.inc_fix` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ينك_ماجور` | `semver4.baseversion.BaseVersion.inc_major` | دالة |
| `سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ينك_مينور` | `semver4.baseversion.BaseVersion.inc_minor` | دالة |
| `سيمفير_4_سيم_فيرسيون` | `semver4.SemVersion` | دالة |
| `سيمفير_4_فيرسيون_4` | `semver4.Version4` | دالة |
| `سيمفير_4_يامل_جلب_ريبريسينتير` | `semver4.yaml.get_representer` | دالة |
| `سيمفير_4_يامل_جلب_سيمفيرسيون_دومبير` | `semver4.yaml.get_semversion_dumper` | دالة |
| `سيمفير_4_يامل_جلب_سيمفيرسيون_لودير` | `semver4.yaml.get_semversion_loader` | دالة |
| `سيمفير_4_يامل_جلب_فيرسيون_4_دومبير` | `semver4.yaml.get_version4_dumper` | دالة |
| `سيمفير_4_يامل_جلب_فيرسيون_4_لودير` | `semver4.yaml.get_version4_loader` | دالة |
| `سيمفير_4_يرورس_أساس_خطأ` | `semver4.errors.BaseError` | دالة |
| `سيمفير_4_يرورس_ديكريس_فيرسيون_خطأ` | `semver4.errors.DecreaseVersionError` | دالة |
| `سيمفير_4_يرورس_فيكس_جزء_نوت_سوبورتيد` | `semver4.errors.FixPartNotSupported` | دالة |
| `سيمفير_4_يرورس_نوت_كومبارابل_خطأ` | `semver4.errors.NotComparableError` | دالة |
| `سيمفير_4_يرورس_ينفاليد_فيرسيون_جزء_خطأ` | `semver4.errors.InvalidVersionPartError` | دالة |
| `سيمفير_4_يرورس_ينفاليد_فيرسيون_خطأ` | `semver4.errors.InvalidVersionError` | دالة |
