"""مولّد تلقائياً — مكتبة jsonseq لـ APL.

مكتبة jsonseq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonseq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONSEQ_FUNCS = {
    "جسونسيق_ديكود_JSON_تسلسل_ديكودير": "jsonseq.decode.JSONSeqDecoder",
    "جسونسيق_ديكود_JSON_تسلسل_ديكودير_ديكود": "jsonseq.decode.JSONSeqDecoder.decode",
    "جسونسيق_ينكود_JSON_تسلسل_ينكودير": "jsonseq.encode.JSONSeqEncoder",
    "جسونسيق_ينكود_JSON_تسلسل_ينكودير_يتيرينكود": "jsonseq.encode.JSONSeqEncoder.iterencode",
    "جسونسيق_ينكود_JSON_تسلسل_ينكودير_ينكود": "jsonseq.encode.JSONSeqEncoder.encode",
}

JSONSEQ_CONSTS = {
}

IMPORT_MODULES = ['jsonseq', 'jsonseq.decode', 'jsonseq.encode']
IMPORT_CHECK = r"(?<![\w.])(?:jsonseq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONSEQ_HELP = [
    "# jsonseq - مكتبة jsonseq للغة APL",
]

_JSONSEQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonseq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONSEQ_CONSTS:
        return JSONSEQ_CONSTS[word]
    if word in JSONSEQ_FUNCS:
        return JSONSEQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONSEQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONSEQ_TOKEN.sub(_jsonseq_replace, text)
