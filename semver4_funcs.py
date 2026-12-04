"""مولّد تلقائياً — مكتبة semver4 لـ APL.

مكتبة semver4 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية semver4، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEMVER4_FUNCS = {
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون": "semver4.baseversion.BaseVersion",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_جسون_ديك": "semver4.baseversion.BaseVersion.json_dec",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_جسون_ديكود_فونكتيون": "semver4.baseversion.BaseVersion.json_decode_function",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_جسون_ينك": "semver4.baseversion.BaseVersion.json_enc",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_جسون_ينكود_فونكتيون": "semver4.baseversion.BaseVersion.json_encode_function",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_جلب_فاليد_فيرسيون_ريجيكس": "semver4.baseversion.BaseVersion.get_valid_version_regex",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ديك": "semver4.baseversion.BaseVersion.dec",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ديك_باتش": "semver4.baseversion.BaseVersion.dec_patch",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ديك_فيكس": "semver4.baseversion.BaseVersion.dec_fix",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ديك_ماجور": "semver4.baseversion.BaseVersion.dec_major",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ديك_مينور": "semver4.baseversion.BaseVersion.dec_minor",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_فاليدات": "semver4.baseversion.BaseVersion.validate",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ينك": "semver4.baseversion.BaseVersion.inc",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ينك_باتش": "semver4.baseversion.BaseVersion.inc_patch",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ينك_فيكس": "semver4.baseversion.BaseVersion.inc_fix",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ينك_ماجور": "semver4.baseversion.BaseVersion.inc_major",
    "سيمفير_4_باسيفيرسيون_أساس_فيرسيون_ينك_مينور": "semver4.baseversion.BaseVersion.inc_minor",
    "سيمفير_4_سيم_فيرسيون": "semver4.SemVersion",
    "سيمفير_4_فيرسيون_4": "semver4.Version4",
    "سيمفير_4_يامل_جلب_ريبريسينتير": "semver4.yaml.get_representer",
    "سيمفير_4_يامل_جلب_سيمفيرسيون_دومبير": "semver4.yaml.get_semversion_dumper",
    "سيمفير_4_يامل_جلب_سيمفيرسيون_لودير": "semver4.yaml.get_semversion_loader",
    "سيمفير_4_يامل_جلب_فيرسيون_4_دومبير": "semver4.yaml.get_version4_dumper",
    "سيمفير_4_يامل_جلب_فيرسيون_4_لودير": "semver4.yaml.get_version4_loader",
    "سيمفير_4_يرورس_أساس_خطأ": "semver4.errors.BaseError",
    "سيمفير_4_يرورس_ديكريس_فيرسيون_خطأ": "semver4.errors.DecreaseVersionError",
    "سيمفير_4_يرورس_فيكس_جزء_نوت_سوبورتيد": "semver4.errors.FixPartNotSupported",
    "سيمفير_4_يرورس_نوت_كومبارابل_خطأ": "semver4.errors.NotComparableError",
    "سيمفير_4_يرورس_ينفاليد_فيرسيون_جزء_خطأ": "semver4.errors.InvalidVersionPartError",
    "سيمفير_4_يرورس_ينفاليد_فيرسيون_خطأ": "semver4.errors.InvalidVersionError",
}

SEMVER4_CONSTS = {
}

IMPORT_MODULES = ['semver4', 'semver4.baseversion', 'semver4.errors', 'semver4.yaml']
IMPORT_CHECK = r"(?<![\w.])(?:semver4)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEMVER4_HELP = [
    "# semver4 - مكتبة semver4 للغة APL",
]

_SEMVER4_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _semver4_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEMVER4_CONSTS:
        return SEMVER4_CONSTS[word]
    if word in SEMVER4_FUNCS:
        return SEMVER4_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEMVER4_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEMVER4_TOKEN.sub(_semver4_replace, text)
