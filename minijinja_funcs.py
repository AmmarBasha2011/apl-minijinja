"""مولّد تلقائياً — مكتبة minijinja لـ APL.

مكتبة minijinja للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية minijinja، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINIJINJA_FUNCS = {
    "مينيجينجا_باس_حالة": "minijinja.pass_state",
    "مينيجينجا_تيمبلات_خطأ": "minijinja.TemplateError",
    "مينيجينجا_حمّل_فروم_مسار": "minijinja.load_from_path",
    "مينيجينجا_ريندير_نص": "minijinja.render_str",
    "مينيجينجا_ساف": "minijinja.safe",
    "مينيجينجا_يفال_يكسبر": "minijinja.eval_expr",
    "مينيجينجا_ينفيرونمينت": "minijinja.Environment",
    "مينيجينجا_ينفيرونمينت_ريندير_نص": "minijinja.Environment.render_str",
    "مينيجينجا_ينفيرونمينت_يفال_يكسبر": "minijinja.Environment.eval_expr",
}

MINIJINJA_CONSTS = {
}

IMPORT_MODULES = ['minijinja']
IMPORT_CHECK = r"(?<![\w.])(?:minijinja)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINIJINJA_HELP = [
    "# minijinja - مكتبة minijinja للغة APL",
]

_MINIJINJA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _minijinja_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINIJINJA_CONSTS:
        return MINIJINJA_CONSTS[word]
    if word in MINIJINJA_FUNCS:
        return MINIJINJA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINIJINJA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINIJINJA_TOKEN.sub(_minijinja_replace, text)
