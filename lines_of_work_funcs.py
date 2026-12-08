"""مولّد تلقائياً — مكتبة lines_of_work لـ APL.

مكتبة lines_of_work للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lines_of_work، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LINES_OF_WORK_FUNCS = {
    "أسطر_من_ورك_أنواع_اجينت": "lines_of_work.types.Agent",
    "أسطر_من_ورك_أنواع_سوبكاتيجوري": "lines_of_work.types.Subcategory",
    "أسطر_من_ورك_أنواع_كنوليدج": "lines_of_work.types.Knowledge",
    "أسطر_من_ورك_أنواع_يندوستري": "lines_of_work.types.Industry",
    "أسطر_من_ورك_قائمة_سوبكاتيجوري_يدس": "lines_of_work.list_subcategory_ids",
    "أسطر_من_ورك_قائمة_ورك_يدس": "lines_of_work.list_work_ids",
    "أسطر_من_ورك_قائمة_يندوستري_يدس": "lines_of_work.list_industry_ids",
    "أسطر_من_ورك_ورك": "lines_of_work.Work",
    "أسطر_من_ورك_ورك_جلب_كنوليدج": "lines_of_work.Work.get_knowledge",
    "أسطر_من_ورك_ورك_قائمة_كنوليدج_يدس": "lines_of_work.Work.list_knowledge_ids",
}

LINES_OF_WORK_CONSTS = {
}

IMPORT_MODULES = ['lines_of_work', 'lines_of_work.types']
IMPORT_CHECK = r"(?<![\w.])(?:lines_of_work)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LINES_OF_WORK_HELP = [
    "# lines_of_work - مكتبة lines_of_work للغة APL",
]

_LINES_OF_WORK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lines_of_work_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LINES_OF_WORK_CONSTS:
        return LINES_OF_WORK_CONSTS[word]
    if word in LINES_OF_WORK_FUNCS:
        return LINES_OF_WORK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LINES_OF_WORK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LINES_OF_WORK_TOKEN.sub(_lines_of_work_replace, text)
