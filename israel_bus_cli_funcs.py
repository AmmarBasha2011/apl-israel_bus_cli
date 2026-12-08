"""مولّد تلقائياً — مكتبة israel_bus_cli لـ APL.

مكتبة israel_bus_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية israel_bus_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ISRAEL_BUS_CLI_FUNCS = {
    "يسرايل_بوس_كلي_بوس_معلومات_جلب_أسطر_حسب_إيقاف": "israel_bus_cli.bus_info.get_lines_by_stop",
    "يسرايل_بوس_كلي_بوس_معلومات_جلب_ستوبس_نير_لوكاتيون": "israel_bus_cli.bus_info.get_stops_near_location",
    "يسرايل_بوس_كلي_بوس_معلومات_سيرتش_ادريس": "israel_bus_cli.bus_info.search_address",
    "يسرايل_بوس_كلي_بوس_معلومات_سيليكت_أسطر_حسب_رقم": "israel_bus_cli.bus_info.select_lines_by_number",
    "يسرايل_بوس_كلي_بوس_معلومات_فورمات_اريفال": "israel_bus_cli.bus_info.format_arrival",
    "يسرايل_بوس_كلي_بوس_معلومات_فورمات_سطر": "israel_bus_cli.bus_info.format_line",
    "يسرايل_بوس_كلي_بوس_معلومات_يكستراكت_إيقاف_اسم": "israel_bus_cli.bus_info.extract_stop_name",
    "يسرايل_بوس_كلي_بوس_معلومات_يكستراكت_إيقاف_يد": "israel_bus_cli.bus_info.extract_stop_id",
    "يسرايل_بوس_كلي_كلي_بارس_ارجس": "israel_bus_cli.cli.parse_args",
    "يسرايل_بوس_كلي_كلي_برومبت_ادريس": "israel_bus_cli.cli.prompt_address",
    "يسرايل_بوس_كلي_كلي_شو_أسطر_فور_إيقاف": "israel_bus_cli.cli.show_lines_for_stop",
    "يسرايل_بوس_كلي_كلي_قائمة_نيربي_ستوبس": "israel_bus_cli.cli.list_nearby_stops",
    "يسرايل_بوس_كلي_كلي_مين": "israel_bus_cli.cli.main",
    "يسرايل_بوس_كلي_كلي_ينتيراكتيف_مين": "israel_bus_cli.cli.interactive_main",
}

ISRAEL_BUS_CLI_CONSTS = {
    "يسرايل_بوس_كلي_بوس_معلومات_نوميناتيم_USER_AGENT": "israel_bus_cli.bus_info.NOMINATIM_USER_AGENT",
    "يسرايل_بوس_كلي_كلي_افتراضي_راديوس": "israel_bus_cli.cli.DEFAULT_RADIUS",
}

IMPORT_MODULES = ['israel_bus_cli', 'israel_bus_cli.bus_info', 'israel_bus_cli.cli']
IMPORT_CHECK = r"(?<![\w.])(?:israel_bus_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ISRAEL_BUS_CLI_HELP = [
    "# israel_bus_cli - مكتبة israel_bus_cli للغة APL",
]

_ISRAEL_BUS_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _israel_bus_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ISRAEL_BUS_CLI_CONSTS:
        return ISRAEL_BUS_CLI_CONSTS[word]
    if word in ISRAEL_BUS_CLI_FUNCS:
        return ISRAEL_BUS_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ISRAEL_BUS_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ISRAEL_BUS_CLI_TOKEN.sub(_israel_bus_cli_replace, text)
