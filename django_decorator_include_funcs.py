"""مولّد تلقائياً — مكتبة django_decorator_include لـ APL.

مكتبة decorator_include للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية decorator_include، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_DECORATOR_INCLUDE_FUNCS = {
    "مزخرف_تضمين_ديكوراتيد_باتيرنس": "decorator_include.DecoratedPatterns",
    "مزخرف_تضمين_ديكوراتيد_باتيرنس_اب_اسم": "decorator_include.DecoratedPatterns.app_name",
    "مزخرف_تضمين_ديكوراتيد_باتيرنس_ديكورات_باتيرن": "decorator_include.DecoratedPatterns.decorate_pattern",
    "مزخرف_تضمين_ديكوراتيد_باتيرنس_ورلباتيرنس": "decorator_include.DecoratedPatterns.urlpatterns",
    "مزخرف_تضمين_ديكوراتيد_باتيرنس_ورلكونف_مودول": "decorator_include.DecoratedPatterns.urlconf_module",
    "مزخرف_تضمين_مزخرف_تضمين": "decorator_include.decorator_include",
}

DJANGO_DECORATOR_INCLUDE_CONSTS = {
}

IMPORT_MODULES = ['decorator_include']
IMPORT_CHECK = r"(?<![\w.])(?:decorator_include)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_DECORATOR_INCLUDE_HELP = [
    "# django_decorator_include - مكتبة decorator_include للغة APL",
]

_DJANGO_DECORATOR_INCLUDE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_decorator_include_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_DECORATOR_INCLUDE_CONSTS:
        return DJANGO_DECORATOR_INCLUDE_CONSTS[word]
    if word in DJANGO_DECORATOR_INCLUDE_FUNCS:
        return DJANGO_DECORATOR_INCLUDE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_DECORATOR_INCLUDE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_DECORATOR_INCLUDE_TOKEN.sub(_django_decorator_include_replace, text)
