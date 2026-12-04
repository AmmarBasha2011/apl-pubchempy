"""مولّد تلقائياً — مكتبة pubchempy لـ APL.

مكتبة pubchempy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pubchempy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PUBCHEMPY_FUNCS = {
    "بوبتشيمبي_إنشاء_هتب_خطأ": "pubchempy.create_http_error",
    "بوبتشيمبي_اتوم": "pubchempy.Atom",
    "بوبتشيمبي_اتوم_إلى_قاموس": "pubchempy.Atom.to_dict",
    "بوبتشيمبي_اتوم_ضبط_كورديناتيس": "pubchempy.Atom.set_coordinates",
    "بوبتشيمبي_اسي": "pubchempy.Assay",
    "بوبتشيمبي_اسي_إلى_قاموس": "pubchempy.Assay.to_dict",
    "بوبتشيمبي_اسي_فروم_يد": "pubchempy.Assay.from_aid",
    "بوبتشيمبي_باد_ريكويست_خطأ": "pubchempy.BadRequestError",
    "بوبتشيمبي_بروجيكت_كاتيجوري": "pubchempy.ProjectCategory",
    "بوبتشيمبي_بوب_تشيم_HTTP_خطأ": "pubchempy.PubChemHTTPError",
    "بوبتشيمبي_بوب_تشيم_بي_خطأ": "pubchempy.PubChemPyError",
    "بوبتشيمبي_بوب_تشيم_بي_ديبريكاتيون_وارنينج": "pubchempy.PubChemPyDeprecationWarning",
    "بوبتشيمبي_بوند": "pubchempy.Bond",
    "بوبتشيمبي_بوند_إلى_قاموس": "pubchempy.Bond.to_dict",
    "بوبتشيمبي_بوند_نوع": "pubchempy.BondType",
    "بوبتشيمبي_جلب": "pubchempy.get",
    "بوبتشيمبي_جلب_اسيس": "pubchempy.get_assays",
    "بوبتشيمبي_جلب_بروبيرتيس": "pubchempy.get_properties",
    "بوبتشيمبي_جلب_جسون": "pubchempy.get_json",
    "بوبتشيمبي_جلب_سدف": "pubchempy.get_sdf",
    "بوبتشيمبي_جلب_سوبستانسيس": "pubchempy.get_substances",
    "بوبتشيمبي_جلب_سيدس": "pubchempy.get_cids",
    "بوبتشيمبي_جلب_سيدس_2": "pubchempy.get_sids",
    "بوبتشيمبي_جلب_سينونيمس": "pubchempy.get_synonyms",
    "بوبتشيمبي_جلب_كل_ساورسيس": "pubchempy.get_all_sources",
    "بوبتشيمبي_جلب_كومباوندس": "pubchempy.get_compounds",
    "بوبتشيمبي_جلب_يدس": "pubchempy.get_aids",
    "بوبتشيمبي_دونلود": "pubchempy.download",
    "بوبتشيمبي_ديبريكاتيد": "pubchempy.deprecated",
    "بوبتشيمبي_ريسبونس_بارس_خطأ": "pubchempy.ResponseParseError",
    "بوبتشيمبي_ريكويست": "pubchempy.request",
    "بوبتشيمبي_سوبستانسيس_إلى_فرام": "pubchempy.substances_to_frame",
    "بوبتشيمبي_سوبستانك": "pubchempy.Substance",
    "بوبتشيمبي_سوبستانك_إلى_سيريس": "pubchempy.Substance.to_series",
    "بوبتشيمبي_سوبستانك_إلى_قاموس": "pubchempy.Substance.to_dict",
    "بوبتشيمبي_سوبستانك_فروم_سيد": "pubchempy.Substance.from_sid",
    "بوبتشيمبي_سيرفير_بوسي_خطأ": "pubchempy.ServerBusyError",
    "بوبتشيمبي_سيرفير_خطأ": "pubchempy.ServerError",
    "بوبتشيمبي_كوردينات_نوع": "pubchempy.CoordinateType",
    "بوبتشيمبي_كومباوند": "pubchempy.Compound",
    "بوبتشيمبي_كومباوند_إلى_سيريس": "pubchempy.Compound.to_series",
    "بوبتشيمبي_كومباوند_إلى_قاموس": "pubchempy.Compound.to_dict",
    "بوبتشيمبي_كومباوند_فروم_سيد": "pubchempy.Compound.from_cid",
    "بوبتشيمبي_كومباوند_يد_نوع": "pubchempy.CompoundIdType",
    "بوبتشيمبي_كومباوندس_إلى_فرام": "pubchempy.compounds_to_frame",
    "بوبتشيمبي_مهلة_خطأ": "pubchempy.TimeoutError",
    "بوبتشيمبي_ميثود_نوت_الويد_خطأ": "pubchempy.MethodNotAllowedError",
    "بوبتشيمبي_ميمويزيد_بروبيرتي": "pubchempy.memoized_property",
    "بوبتشيمبي_نوت_فاوند_خطأ": "pubchempy.NotFoundError",
    "بوبتشيمبي_ونيمبليمينتيد_خطأ": "pubchempy.UnimplementedError",
}

PUBCHEMPY_CONSTS = {
    "بوبتشيمبي_API_BASE": "pubchempy.API_BASE",
    "بوبتشيمبي_بروجيكت_كاتيجوري_ASSAY_فيندور": "pubchempy.ProjectCategory.ASSAY_VENDOR",
    "بوبتشيمبي_بروجيكت_كاتيجوري_MLPCN": "pubchempy.ProjectCategory.MLPCN",
    "بوبتشيمبي_بروجيكت_كاتيجوري_MLPCN_AP": "pubchempy.ProjectCategory.MLPCN_AP",
    "بوبتشيمبي_بروجيكت_كاتيجوري_MLSCN": "pubchempy.ProjectCategory.MLSCN",
    "بوبتشيمبي_بروجيكت_كاتيجوري_MLSCN_AP": "pubchempy.ProjectCategory.MLSCN_AP",
    "بوبتشيمبي_بروجيكت_كاتيجوري_OTHER": "pubchempy.ProjectCategory.OTHER",
    "بوبتشيمبي_بروجيكت_كاتيجوري_جاورنال_ارتيكل": "pubchempy.ProjectCategory.JOURNAL_ARTICLE",
    "بوبتشيمبي_بروجيكت_كاتيجوري_رنيجي": "pubchempy.ProjectCategory.RNAIGI",
    "بوبتشيمبي_بروجيكت_كاتيجوري_ليتيراتور_اوثور": "pubchempy.ProjectCategory.LITERATURE_AUTHOR",
    "بوبتشيمبي_بروجيكت_كاتيجوري_ليتيراتور_بوبليشير": "pubchempy.ProjectCategory.LITERATURE_PUBLISHER",
    "بوبتشيمبي_بروجيكت_كاتيجوري_ليتيراتور_يكستراكتيد": "pubchempy.ProjectCategory.LITERATURE_EXTRACTED",
    "بوبتشيمبي_بوند_نوع_IONIC": "pubchempy.BondType.IONIC",
    "بوبتشيمبي_بوند_نوع_تريبل": "pubchempy.BondType.TRIPLE",
    "بوبتشيمبي_بوند_نوع_داتيف": "pubchempy.BondType.DATIVE",
    "بوبتشيمبي_بوند_نوع_داوبل": "pubchempy.BondType.DOUBLE",
    "بوبتشيمبي_بوند_نوع_سينجل": "pubchempy.BondType.SINGLE",
    "بوبتشيمبي_بوند_نوع_كوادروبل": "pubchempy.BondType.QUADRUPLE",
    "بوبتشيمبي_بوند_نوع_كومبليكس": "pubchempy.BondType.COMPLEX",
    "بوبتشيمبي_بوند_نوع_ونكنون": "pubchempy.BondType.UNKNOWN",
    "بوبتشيمبي_كوردينات_نوع_THREE_D": "pubchempy.CoordinateType.THREE_D",
    "بوبتشيمبي_كوردينات_نوع_TWO_D": "pubchempy.CoordinateType.TWO_D",
    "بوبتشيمبي_كوردينات_نوع_UNITS_PIXEL": "pubchempy.CoordinateType.UNITS_PIXEL",
    "بوبتشيمبي_كوردينات_نوع_UNITS_انجسترومس": "pubchempy.CoordinateType.UNITS_ANGSTROMS",
    "بوبتشيمبي_كوردينات_نوع_UNITS_بوينتس": "pubchempy.CoordinateType.UNITS_POINTS",
    "بوبتشيمبي_كوردينات_نوع_UNITS_ستدبوندس": "pubchempy.CoordinateType.UNITS_STDBONDS",
    "بوبتشيمبي_كوردينات_نوع_UNITS_نانوميتيرس": "pubchempy.CoordinateType.UNITS_NANOMETERS",
    "بوبتشيمبي_كوردينات_نوع_UNITS_ونكنون": "pubchempy.CoordinateType.UNITS_UNKNOWN",
    "بوبتشيمبي_كوردينات_نوع_اليجنيد": "pubchempy.CoordinateType.ALIGNED",
    "بوبتشيمبي_كوردينات_نوع_اوجمينتيد": "pubchempy.CoordinateType.AUGMENTED",
    "بوبتشيمبي_كوردينات_نوع_ستاندارديزيد": "pubchempy.CoordinateType.STANDARDIZED",
    "بوبتشيمبي_كوردينات_نوع_سوبميتيد": "pubchempy.CoordinateType.SUBMITTED",
    "بوبتشيمبي_كوردينات_نوع_كومباكت": "pubchempy.CoordinateType.COMPACT",
    "بوبتشيمبي_كوردينات_نوع_كومبوتيد": "pubchempy.CoordinateType.COMPUTED",
    "بوبتشيمبي_كوردينات_نوع_يكسبيريمينتال": "pubchempy.CoordinateType.EXPERIMENTAL",
    "بوبتشيمبي_كومباوند_يد_نوع_تاوتومير": "pubchempy.CompoundIdType.TAUTOMER",
    "بوبتشيمبي_كومباوند_يد_نوع_ديبوسيتيد": "pubchempy.CompoundIdType.DEPOSITED",
    "بوبتشيمبي_كومباوند_يد_نوع_ستاندارديزيد": "pubchempy.CompoundIdType.STANDARDIZED",
    "بوبتشيمبي_كومباوند_يد_نوع_كومبونينت": "pubchempy.CompoundIdType.COMPONENT",
    "بوبتشيمبي_كومباوند_يد_نوع_ميكستور": "pubchempy.CompoundIdType.MIXTURE",
    "بوبتشيمبي_كومباوند_يد_نوع_نيوتراليزيد": "pubchempy.CompoundIdType.NEUTRALIZED",
    "بوبتشيمبي_كومباوند_يد_نوع_ونكنون": "pubchempy.CompoundIdType.UNKNOWN",
    "بوبتشيمبي_كومباوند_يد_نوع_يونيزيد": "pubchempy.CompoundIdType.IONIZED",
}

IMPORT_MODULES = ['pubchempy']
IMPORT_CHECK = r"(?<![\w.])(?:pubchempy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PUBCHEMPY_HELP = [
    "# pubchempy - مكتبة pubchempy للغة APL",
]

_PUBCHEMPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pubchempy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PUBCHEMPY_CONSTS:
        return PUBCHEMPY_CONSTS[word]
    if word in PUBCHEMPY_FUNCS:
        return PUBCHEMPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PUBCHEMPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PUBCHEMPY_TOKEN.sub(_pubchempy_replace, text)
