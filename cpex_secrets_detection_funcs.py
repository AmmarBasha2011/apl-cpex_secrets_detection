"""مولّد تلقائياً — مكتبة cpex_secrets_detection لـ APL.

مكتبة cpex_secrets_detection للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cpex_secrets_detection، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CPEX_SECRETS_DETECTION_FUNCS = {
    "سي_بيكس_سيكرتس_سيكريتس_ديتيكتيون_روست_بي_سكان_كونتينير": "cpex_secrets_detection.secrets_detection_rust.py_scan_container",
    "سي_بيكس_سيكرتس_سيكريتس_ديتيكتيون_سيكريتس_ديتيكتيون_بلوجين": "cpex_secrets_detection.secrets_detection.SecretsDetectionPlugin",
    "سي_بيكس_سيكرتس_سيكريتس_ديتيكتيون_سيكريتس_ديتيكتيون_بلوجين_برومبت_بر_فيتش": "cpex_secrets_detection.secrets_detection.SecretsDetectionPlugin.prompt_pre_fetch",
    "سي_بيكس_سيكرتس_سيكريتس_ديتيكتيون_سيكريتس_ديتيكتيون_بلوجين_تول_بر_ينفوك": "cpex_secrets_detection.secrets_detection.SecretsDetectionPlugin.tool_pre_invoke",
    "سي_بيكس_سيكرتس_سيكريتس_ديتيكتيون_سيكريتس_ديتيكتيون_بلوجين_تول_بوست_ينفوك": "cpex_secrets_detection.secrets_detection.SecretsDetectionPlugin.tool_post_invoke",
    "سي_بيكس_سيكرتس_سيكريتس_ديتيكتيون_سيكريتس_ديتيكتيون_بلوجين_ريساورك_بوست_فيتش": "cpex_secrets_detection.secrets_detection.SecretsDetectionPlugin.resource_post_fetch",
}

CPEX_SECRETS_DETECTION_CONSTS = {
}

IMPORT_MODULES = ['cpex_secrets_detection', 'cpex_secrets_detection.secrets_detection', 'cpex_secrets_detection.secrets_detection_rust']
IMPORT_CHECK = r"(?<![\w.])(?:cpex_secrets_detection)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CPEX_SECRETS_DETECTION_HELP = [
    "# cpex_secrets_detection - مكتبة cpex_secrets_detection للغة APL",
]

_CPEX_SECRETS_DETECTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cpex_secrets_detection_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CPEX_SECRETS_DETECTION_CONSTS:
        return CPEX_SECRETS_DETECTION_CONSTS[word]
    if word in CPEX_SECRETS_DETECTION_FUNCS:
        return CPEX_SECRETS_DETECTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CPEX_SECRETS_DETECTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CPEX_SECRETS_DETECTION_TOKEN.sub(_cpex_secrets_detection_replace, text)
