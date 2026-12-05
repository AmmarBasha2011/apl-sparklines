"""مولّد تلقائياً — مكتبة sparklines لـ APL.

مكتبة sparklines للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sparklines، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPARKLINES_FUNCS = {
    "سباركلينيس_روس_الوكات_روس": "sparklines.rows.allocate_rows",
    "سباركلينيس_روس_بروبورتيونال": "sparklines.rows.proportional",
    "سباركلينيس_روس_ريسولف_ميكسيد_روس": "sparklines.rows.resolve_mixed_rows",
    "سباركلينيس_روس_يديل_نوم_روس": "sparklines.rows.ideal_num_rows",
    "سباركلينيس_سكال_باتش": "sparklines.scale.batch",
    "سباركلينيس_سكال_سكال_قيم": "sparklines.scale.scale_values",
    "سباركلينيس_سكال_قائمة_اربط": "sparklines.scale.list_join",
}

SPARKLINES_CONSTS = {
    "سباركلينيس_HAVE_تيرمكولور": "sparklines.HAVE_TERMCOLOR",
    "سباركلينيس_انسي_HAVE_تيرمكولور": "sparklines.ansi.HAVE_TERMCOLOR",
    "سباركلينيس_ريندير_HAVE_تيرمكولور": "sparklines.render.HAVE_TERMCOLOR",
}

IMPORT_MODULES = ['sparklines', 'sparklines.ansi', 'sparklines.render', 'sparklines.rows', 'sparklines.scale', 'sparklines.sparklines']
IMPORT_CHECK = r"(?<![\w.])(?:sparklines)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPARKLINES_HELP = [
    "# sparklines - مكتبة sparklines للغة APL",
]

_SPARKLINES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sparklines_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPARKLINES_CONSTS:
        return SPARKLINES_CONSTS[word]
    if word in SPARKLINES_FUNCS:
        return SPARKLINES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPARKLINES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPARKLINES_TOKEN.sub(_sparklines_replace, text)
