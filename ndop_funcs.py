"""مولّد تلقائياً — مكتبة ndop لـ APL.

مكتبة ndop للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ndop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NDOP_FUNCS = {
    "ندوب_NB_استثناء": "ndop.NBException",
    "ندوب_اقرأ_إعداد": "ndop.read_config",
    "ندوب_جلب_سيرتش_بارس": "ndop.get_search_pars",
    "ندوب_جلب_ندوب_شب_بيانات": "ndop.get_ndop_shp_data",
    "ندوب_جلب_ندوب_كسف_بيانات": "ndop.get_ndop_csv_data",
    "ندوب_ستور_إعداد": "ndop.store_config",
    "ندوب_سيرتش_صفّي": "ndop.search_filter",
    "ندوب_فيل": "ndop.fail",
    "ندوب_قائمة_من_فال": "ndop.list_of_val",
    "ندوب_لوجين": "ndop.login",
}

NDOP_CONSTS = {
    "ندوب_LOGIN_URL": "ndop.LOGIN_URL",
    "ندوب_سيرتش_URL": "ndop.SEARCH_URL",
    "ندوب_لوكاتيونس_URL": "ndop.LOCATIONS_URL",
}

IMPORT_MODULES = ['ndop']
IMPORT_CHECK = r"(?<![\w.])(?:ndop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NDOP_HELP = [
    "# ndop - مكتبة ndop للغة APL",
]

_NDOP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ndop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NDOP_CONSTS:
        return NDOP_CONSTS[word]
    if word in NDOP_FUNCS:
        return NDOP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NDOP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NDOP_TOKEN.sub(_ndop_replace, text)
