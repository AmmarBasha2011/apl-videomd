"""مولّد تلقائياً — مكتبة videomd لـ APL.

مكتبة videomd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية videomd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VIDEOMD_FUNCS = {
    "فيديومد_اقرأ": "videomd.read",
    "فيديومد_اقرأ_ملف": "videomd.read_file",
    "فيديومد_بارس_تيميلين_سطر": "videomd.parse_timeline_line",
    "فيديومد_بارس_سين_سطر": "videomd.parse_scene_line",
    "فيديومد_بارس_طبّق_سطر": "videomd.parse_map_line",
    "فيديومد_بلوك": "videomd.block",
    "فيديومد_تشيك": "videomd.check",
    "فيديومد_تيميلين_فيليس": "videomd.timeline_files",
    "فيديومد_ستشيما": "videomd.schema",
    "فيديومد_شوت_ملف": "videomd.shot_file",
    "فيديومد_كلي_مين": "videomd.cli.main",
}

VIDEOMD_CONSTS = {
    "فيديومد_DIR": "videomd.DIR",
    "فيديومد_ENTRY": "videomd.ENTRY",
    "فيديومد_MAP_BLOCK": "videomd.MAP_BLOCK",
    "فيديومد_TIME_توليرانك": "videomd.TIME_TOLERANCE",
    "فيديومد_تيميلين_BLOCK": "videomd.TIMELINE_BLOCK",
    "فيديومد_سينيس_BLOCK": "videomd.SCENES_BLOCK",
    "فيديومد_فورمات": "videomd.FORMAT",
    "فيديومد_فيرسيون": "videomd.VERSION",
    "فيديومد_كلي_فيرسيون": "videomd.cli.VERSION",
}

IMPORT_MODULES = ['videomd', 'videomd.cli']
IMPORT_CHECK = r"(?<![\w.])(?:videomd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VIDEOMD_HELP = [
    "# videomd - مكتبة videomd للغة APL",
]

_VIDEOMD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _videomd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VIDEOMD_CONSTS:
        return VIDEOMD_CONSTS[word]
    if word in VIDEOMD_FUNCS:
        return VIDEOMD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VIDEOMD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VIDEOMD_TOKEN.sub(_videomd_replace, text)
