Last updated: 2026-12-04

# مكتبة pubchempy للغة APL

مكتبة pubchempy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pubchempy`.

## التثبيت

```
عمار مكتبة تحميل pubchempy
```

أو من داخل مشروعك:

```apl
استورد pubchempy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pubchempy`، فلازم تكون متسطبة:

```
pip install PubChemPy
```

## الكلمات اللي بتضيفها

**93 عنصراً عربياً** (الدوال: 50، الثوابت: 43).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوبتشيمبي_إنشاء_هتب_خطأ` | `pubchempy.create_http_error` | دالة |
| `بوبتشيمبي_اتوم` | `pubchempy.Atom` | دالة |
| `بوبتشيمبي_اتوم_إلى_قاموس` | `pubchempy.Atom.to_dict` | دالة |
| `بوبتشيمبي_اتوم_ضبط_كورديناتيس` | `pubchempy.Atom.set_coordinates` | دالة |
| `بوبتشيمبي_اسي` | `pubchempy.Assay` | دالة |
| `بوبتشيمبي_اسي_إلى_قاموس` | `pubchempy.Assay.to_dict` | دالة |
| `بوبتشيمبي_اسي_فروم_يد` | `pubchempy.Assay.from_aid` | دالة |
| `بوبتشيمبي_باد_ريكويست_خطأ` | `pubchempy.BadRequestError` | دالة |
| `بوبتشيمبي_بروجيكت_كاتيجوري` | `pubchempy.ProjectCategory` | دالة |
| `بوبتشيمبي_بوب_تشيم_HTTP_خطأ` | `pubchempy.PubChemHTTPError` | دالة |
| `بوبتشيمبي_بوب_تشيم_بي_خطأ` | `pubchempy.PubChemPyError` | دالة |
| `بوبتشيمبي_بوب_تشيم_بي_ديبريكاتيون_وارنينج` | `pubchempy.PubChemPyDeprecationWarning` | دالة |
| `بوبتشيمبي_بوند` | `pubchempy.Bond` | دالة |
| `بوبتشيمبي_بوند_إلى_قاموس` | `pubchempy.Bond.to_dict` | دالة |
| `بوبتشيمبي_بوند_نوع` | `pubchempy.BondType` | دالة |
| `بوبتشيمبي_جلب` | `pubchempy.get` | دالة |
| `بوبتشيمبي_جلب_اسيس` | `pubchempy.get_assays` | دالة |
| `بوبتشيمبي_جلب_بروبيرتيس` | `pubchempy.get_properties` | دالة |
| `بوبتشيمبي_جلب_جسون` | `pubchempy.get_json` | دالة |
| `بوبتشيمبي_جلب_سدف` | `pubchempy.get_sdf` | دالة |
| `بوبتشيمبي_جلب_سوبستانسيس` | `pubchempy.get_substances` | دالة |
| `بوبتشيمبي_جلب_سيدس` | `pubchempy.get_cids` | دالة |
| `بوبتشيمبي_جلب_سيدس_2` | `pubchempy.get_sids` | دالة |
| `بوبتشيمبي_جلب_سينونيمس` | `pubchempy.get_synonyms` | دالة |
| `بوبتشيمبي_جلب_كل_ساورسيس` | `pubchempy.get_all_sources` | دالة |
| `بوبتشيمبي_جلب_كومباوندس` | `pubchempy.get_compounds` | دالة |
| `بوبتشيمبي_جلب_يدس` | `pubchempy.get_aids` | دالة |
| `بوبتشيمبي_دونلود` | `pubchempy.download` | دالة |
| `بوبتشيمبي_ديبريكاتيد` | `pubchempy.deprecated` | دالة |
| `بوبتشيمبي_ريسبونس_بارس_خطأ` | `pubchempy.ResponseParseError` | دالة |
| `بوبتشيمبي_ريكويست` | `pubchempy.request` | دالة |
| `بوبتشيمبي_سوبستانسيس_إلى_فرام` | `pubchempy.substances_to_frame` | دالة |
| `بوبتشيمبي_سوبستانك` | `pubchempy.Substance` | دالة |
| `بوبتشيمبي_سوبستانك_إلى_سيريس` | `pubchempy.Substance.to_series` | دالة |
| `بوبتشيمبي_سوبستانك_إلى_قاموس` | `pubchempy.Substance.to_dict` | دالة |
| `بوبتشيمبي_سوبستانك_فروم_سيد` | `pubchempy.Substance.from_sid` | دالة |
| `بوبتشيمبي_سيرفير_بوسي_خطأ` | `pubchempy.ServerBusyError` | دالة |
| `بوبتشيمبي_سيرفير_خطأ` | `pubchempy.ServerError` | دالة |
| `بوبتشيمبي_كوردينات_نوع` | `pubchempy.CoordinateType` | دالة |
| `بوبتشيمبي_كومباوند` | `pubchempy.Compound` | دالة |
| `بوبتشيمبي_كومباوند_إلى_سيريس` | `pubchempy.Compound.to_series` | دالة |
| `بوبتشيمبي_كومباوند_إلى_قاموس` | `pubchempy.Compound.to_dict` | دالة |
| `بوبتشيمبي_كومباوند_فروم_سيد` | `pubchempy.Compound.from_cid` | دالة |
| `بوبتشيمبي_كومباوند_يد_نوع` | `pubchempy.CompoundIdType` | دالة |
| `بوبتشيمبي_كومباوندس_إلى_فرام` | `pubchempy.compounds_to_frame` | دالة |
| `بوبتشيمبي_مهلة_خطأ` | `pubchempy.TimeoutError` | دالة |
| `بوبتشيمبي_ميثود_نوت_الويد_خطأ` | `pubchempy.MethodNotAllowedError` | دالة |
| `بوبتشيمبي_ميمويزيد_بروبيرتي` | `pubchempy.memoized_property` | دالة |
| `بوبتشيمبي_نوت_فاوند_خطأ` | `pubchempy.NotFoundError` | دالة |
| `بوبتشيمبي_ونيمبليمينتيد_خطأ` | `pubchempy.UnimplementedError` | دالة |
| `بوبتشيمبي_API_BASE` | `pubchempy.API_BASE` | ثابت |
| `بوبتشيمبي_بروجيكت_كاتيجوري_ASSAY_فيندور` | `pubchempy.ProjectCategory.ASSAY_VENDOR` | ثابت |
| `بوبتشيمبي_بروجيكت_كاتيجوري_MLPCN` | `pubchempy.ProjectCategory.MLPCN` | ثابت |
| `بوبتشيمبي_بروجيكت_كاتيجوري_MLPCN_AP` | `pubchempy.ProjectCategory.MLPCN_AP` | ثابت |
| `بوبتشيمبي_بروجيكت_كاتيجوري_MLSCN` | `pubchempy.ProjectCategory.MLSCN` | ثابت |
| `بوبتشيمبي_بروجيكت_كاتيجوري_MLSCN_AP` | `pubchempy.ProjectCategory.MLSCN_AP` | ثابت |
| `بوبتشيمبي_بروجيكت_كاتيجوري_OTHER` | `pubchempy.ProjectCategory.OTHER` | ثابت |
| `بوبتشيمبي_بروجيكت_كاتيجوري_جاورنال_ارتيكل` | `pubchempy.ProjectCategory.JOURNAL_ARTICLE` | ثابت |
| `بوبتشيمبي_بروجيكت_كاتيجوري_رنيجي` | `pubchempy.ProjectCategory.RNAIGI` | ثابت |
| `بوبتشيمبي_بروجيكت_كاتيجوري_ليتيراتور_اوثور` | `pubchempy.ProjectCategory.LITERATURE_AUTHOR` | ثابت |
| `بوبتشيمبي_بروجيكت_كاتيجوري_ليتيراتور_بوبليشير` | `pubchempy.ProjectCategory.LITERATURE_PUBLISHER` | ثابت |
| `بوبتشيمبي_بروجيكت_كاتيجوري_ليتيراتور_يكستراكتيد` | `pubchempy.ProjectCategory.LITERATURE_EXTRACTED` | ثابت |
| `بوبتشيمبي_بوند_نوع_IONIC` | `pubchempy.BondType.IONIC` | ثابت |
| `بوبتشيمبي_بوند_نوع_تريبل` | `pubchempy.BondType.TRIPLE` | ثابت |
| `بوبتشيمبي_بوند_نوع_داتيف` | `pubchempy.BondType.DATIVE` | ثابت |
| `بوبتشيمبي_بوند_نوع_داوبل` | `pubchempy.BondType.DOUBLE` | ثابت |
| `بوبتشيمبي_بوند_نوع_سينجل` | `pubchempy.BondType.SINGLE` | ثابت |
| `بوبتشيمبي_بوند_نوع_كوادروبل` | `pubchempy.BondType.QUADRUPLE` | ثابت |
| `بوبتشيمبي_بوند_نوع_كومبليكس` | `pubchempy.BondType.COMPLEX` | ثابت |
| `بوبتشيمبي_بوند_نوع_ونكنون` | `pubchempy.BondType.UNKNOWN` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_THREE_D` | `pubchempy.CoordinateType.THREE_D` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_TWO_D` | `pubchempy.CoordinateType.TWO_D` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_UNITS_PIXEL` | `pubchempy.CoordinateType.UNITS_PIXEL` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_UNITS_انجسترومس` | `pubchempy.CoordinateType.UNITS_ANGSTROMS` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_UNITS_بوينتس` | `pubchempy.CoordinateType.UNITS_POINTS` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_UNITS_ستدبوندس` | `pubchempy.CoordinateType.UNITS_STDBONDS` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_UNITS_نانوميتيرس` | `pubchempy.CoordinateType.UNITS_NANOMETERS` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_UNITS_ونكنون` | `pubchempy.CoordinateType.UNITS_UNKNOWN` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_اليجنيد` | `pubchempy.CoordinateType.ALIGNED` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_اوجمينتيد` | `pubchempy.CoordinateType.AUGMENTED` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_ستاندارديزيد` | `pubchempy.CoordinateType.STANDARDIZED` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_سوبميتيد` | `pubchempy.CoordinateType.SUBMITTED` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_كومباكت` | `pubchempy.CoordinateType.COMPACT` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_كومبوتيد` | `pubchempy.CoordinateType.COMPUTED` | ثابت |
| `بوبتشيمبي_كوردينات_نوع_يكسبيريمينتال` | `pubchempy.CoordinateType.EXPERIMENTAL` | ثابت |
| `بوبتشيمبي_كومباوند_يد_نوع_تاوتومير` | `pubchempy.CompoundIdType.TAUTOMER` | ثابت |
| `بوبتشيمبي_كومباوند_يد_نوع_ديبوسيتيد` | `pubchempy.CompoundIdType.DEPOSITED` | ثابت |
| `بوبتشيمبي_كومباوند_يد_نوع_ستاندارديزيد` | `pubchempy.CompoundIdType.STANDARDIZED` | ثابت |
| `بوبتشيمبي_كومباوند_يد_نوع_كومبونينت` | `pubchempy.CompoundIdType.COMPONENT` | ثابت |
| `بوبتشيمبي_كومباوند_يد_نوع_ميكستور` | `pubchempy.CompoundIdType.MIXTURE` | ثابت |
| `بوبتشيمبي_كومباوند_يد_نوع_نيوتراليزيد` | `pubchempy.CompoundIdType.NEUTRALIZED` | ثابت |
| `بوبتشيمبي_كومباوند_يد_نوع_ونكنون` | `pubchempy.CompoundIdType.UNKNOWN` | ثابت |
| `بوبتشيمبي_كومباوند_يد_نوع_يونيزيد` | `pubchempy.CompoundIdType.IONIZED` | ثابت |
