"""مولّد تلقائياً — مكتبة pymodoro_timer لـ APL.

مكتبة pomodoro للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pomodoro، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMODORO_TIMER_FUNCS = {
    "بومودورو_افيتشير_بانير": "pomodoro.afficher_banniere",
    "بومودورو_افيتشير_فين_سيسيون": "pomodoro.afficher_fin_session",
    "بومودورو_فورماتير_تيمبس": "pomodoro.formater_temps",
    "بومودورو_كرير_بارسيور_ارجومينتس": "pomodoro.creer_parseur_arguments",
    "بومودورو_كومبت_ا_ريباورس": "pomodoro.compte_a_rebours",
    "بومودورو_كونفيجورير_تيرمينال": "pomodoro.configurer_terminal",
    "بومودورو_مين": "pomodoro.main",
    "بومودورو_يفاسير_ليجن": "pomodoro.effacer_ligne",
    "بومودورو_يكسيكوتير_دورة_بومودورو": "pomodoro.executer_cycle_pomodoro",
    "بومودورو_يميتر_سون": "pomodoro.emettre_son",
}

PYMODORO_TIMER_CONSTS = {
    "بومودورو_DUREE_PAUSE_ديفاوت": "pomodoro.DUREE_PAUSE_DEFAUT",
    "بومودورو_DUREE_PAUSE_لونجوي_ديفاوت": "pomodoro.DUREE_PAUSE_LONGUE_DEFAUT",
    "بومودورو_DUREE_ترافيل_ديفاوت": "pomodoro.DUREE_TRAVAIL_DEFAUT",
}

IMPORT_MODULES = ['pomodoro']
IMPORT_CHECK = r"(?<![\w.])(?:pomodoro)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMODORO_TIMER_HELP = [
    "# pymodoro_timer - مكتبة pomodoro للغة APL",
]

_PYMODORO_TIMER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymodoro_timer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMODORO_TIMER_CONSTS:
        return PYMODORO_TIMER_CONSTS[word]
    if word in PYMODORO_TIMER_FUNCS:
        return PYMODORO_TIMER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMODORO_TIMER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMODORO_TIMER_TOKEN.sub(_pymodoro_timer_replace, text)
