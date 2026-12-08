"""مولّد تلقائياً — مكتبة python_youtube_downloader لـ APL.

مكتبة downloader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية downloader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_YOUTUBE_DOWNLOADER_FUNCS = {
    "دونلودير_جد_دونلود_ورل": "downloader.find_download_url",
    "دونلودير_جلب_سيستيم_معلومات": "downloader.get_system_info",
    "دونلودير_جلب_فربك_مسار": "downloader.get_frpc_path",
    "دونلودير_جلب_كورينت_فيرسيون": "downloader.get_current_version",
    "دونلودير_جلب_لاتيست_ريليس": "downloader.get_latest_release",
    "دونلودير_دونلود_فربك": "downloader.download_frpc",
    "دونلودير_يكستراكت_فربك": "downloader.extract_frpc",
}

PYTHON_YOUTUBE_DOWNLOADER_CONSTS = {
    "دونلودير_جيثوب_API": "downloader.GITHUB_API",
}

IMPORT_MODULES = ['downloader']
IMPORT_CHECK = r"(?<![\w.])(?:downloader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_YOUTUBE_DOWNLOADER_HELP = [
    "# python_youtube_downloader - مكتبة downloader للغة APL",
]

_PYTHON_YOUTUBE_DOWNLOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_youtube_downloader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_YOUTUBE_DOWNLOADER_CONSTS:
        return PYTHON_YOUTUBE_DOWNLOADER_CONSTS[word]
    if word in PYTHON_YOUTUBE_DOWNLOADER_FUNCS:
        return PYTHON_YOUTUBE_DOWNLOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_YOUTUBE_DOWNLOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_YOUTUBE_DOWNLOADER_TOKEN.sub(_python_youtube_downloader_replace, text)
