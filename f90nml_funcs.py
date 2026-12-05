"""مولّد تلقائياً — مكتبة f90nml لـ APL.

مكتبة f90nml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية f90nml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

F90NML_FUNCS = {
    "ف_90_نمل_اقرأ": "f90nml.read",
    "ف_90_نمل_اكتب": "f90nml.write",
    "ف_90_نمل_باتش": "f90nml.patch",
    "ف_90_نمل_بارسير_بارسير": "f90nml.parser.Parser",
    "ف_90_نمل_بارسير_بارسير_اقرأ": "f90nml.parser.Parser.read",
    "ف_90_نمل_بارسير_بارسير_ريدس": "f90nml.parser.Parser.reads",
    "ف_90_نمل_بارسير_بريباد_اري": "f90nml.parser.prepad_array",
    "ف_90_نمل_بارسير_تشيك_فور_قيمة": "f90nml.parser.check_for_value",
    "ف_90_نمل_بارسير_حشو_اري": "f90nml.parser.pad_array",
    "ف_90_نمل_بارسير_ديليست": "f90nml.parser.delist",
    "ف_90_نمل_بارسير_ميرج_ديكتس": "f90nml.parser.merge_dicts",
    "ف_90_نمل_بارسير_ميرج_قيم": "f90nml.parser.merge_values",
    "ف_90_نمل_بارسير_ميرج_ليستس": "f90nml.parser.merge_lists",
    "ف_90_نمل_ريدس": "f90nml.reads",
    "ف_90_نمل_سكانير_سكان": "f90nml.scanner.scan",
    "ف_90_نمل_سكانير_نوتشار": "f90nml.scanner.notchar",
    "ف_90_نمل_فبي_بيبول": "f90nml.fpy.pybool",
    "ف_90_نمل_فبي_بيستر": "f90nml.fpy.pystr",
    "ف_90_نمل_فبي_بيفلوت": "f90nml.fpy.pyfloat",
    "ف_90_نمل_فبي_بيكومبليكس": "f90nml.fpy.pycomplex",
    "ف_90_نمل_فينديكس_F_فهرس": "f90nml.findex.FIndex",
    "ف_90_نمل_فينديكس_F_فهرس_التالي": "f90nml.findex.FIndex.next",
    "ف_90_نمل_كلي_بارس": "f90nml.cli.parse",
    "ف_90_نمل_ناميليست_كوجراوب": "f90nml.namelist.Cogroup",
    "ف_90_نمل_ناميليست_كوجراوب_حدّث": "f90nml.namelist.Cogroup.update",
    "ف_90_نمل_ناميليست_ناميليست": "f90nml.namelist.Namelist",
    "ف_90_نمل_ناميليست_ناميليست_أضف_كوجراوب": "f90nml.namelist.Namelist.add_cogroup",
    "ف_90_نمل_ناميليست_ناميليست_إنشاء_كوجراوب": "f90nml.namelist.Namelist.create_cogroup",
    "ف_90_نمل_ناميليست_ناميليست_اكتب": "f90nml.namelist.Namelist.write",
    "ف_90_نمل_ناميليست_ناميليست_باتش": "f90nml.namelist.Namelist.patch",
    "ف_90_نمل_ناميليست_ناميليست_توديكت": "f90nml.namelist.Namelist.todict",
    "ف_90_نمل_ناميليست_ناميليست_جراوبس": "f90nml.namelist.Namelist.groups",
    "ف_90_نمل_ناميليست_ناميليست_جلب": "f90nml.namelist.Namelist.get",
    "ف_90_نمل_ناميليست_ناميليست_عناصر": "f90nml.namelist.Namelist.items",
    "ف_90_نمل_ناميليست_ناميليست_مفاتيح": "f90nml.namelist.Namelist.keys",
    "ف_90_نمل_ناميليست_نمل_مفتاح": "f90nml.namelist.NmlKey",
    "ف_90_نمل_ناميليست_هل_نولابل_قائمة": "f90nml.namelist.is_nullable_list",
}

F90NML_CONSTS = {
}

IMPORT_MODULES = ['f90nml', 'f90nml.cli', 'f90nml.findex', 'f90nml.fpy', 'f90nml.namelist', 'f90nml.parser', 'f90nml.scanner']
IMPORT_CHECK = r"(?<![\w.])(?:f90nml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

F90NML_HELP = [
    "# f90nml - مكتبة f90nml للغة APL",
]

_F90NML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _f90nml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in F90NML_CONSTS:
        return F90NML_CONSTS[word]
    if word in F90NML_FUNCS:
        return F90NML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def F90NML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _F90NML_TOKEN.sub(_f90nml_replace, text)
