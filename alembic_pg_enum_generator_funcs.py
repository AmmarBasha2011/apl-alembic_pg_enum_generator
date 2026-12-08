"""مولّد تلقائياً — مكتبة alembic_pg_enum_generator لـ APL.

مكتبة alembic_pg_enum_generator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alembic_pg_enum_generator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALEMBIC_PG_ENUM_GENERATOR_FUNCS = {
    "اليمبيك_بج_ينوم_جينيراتور_أضف_ينوم_قيمة_وب_أضف_ينوم_قيمة_وب": "alembic_pg_enum_generator.add_enum_value_op.AddEnumValueOp",
    "اليمبيك_بج_ينوم_جينيراتور_أضف_ينوم_قيمة_وب_أضف_ينوم_قيمة_وب_أضف_ينوم_قيمة": "alembic_pg_enum_generator.add_enum_value_op.AddEnumValueOp.add_enum_value",
    "اليمبيك_بج_ينوم_جينيراتور_أضف_ينوم_قيمة_وب_أضف_ينوم_قيمة_وب_اعكس": "alembic_pg_enum_generator.add_enum_value_op.AddEnumValueOp.reverse",
    "اليمبيك_بج_ينوم_جينيراتور_أضف_ينوم_قيمة_وب_أضف_ينوم_قيمة_وب_يكسيكوت": "alembic_pg_enum_generator.add_enum_value_op.AddEnumValueOp.execute",
    "اليمبيك_بج_ينوم_جينيراتور_أضف_ينوم_قيمة_وب_ريندير_أضف_ينوم_قيمة_وب": "alembic_pg_enum_generator.add_enum_value_op.render_add_enum_value_op",
    "اليمبيك_بج_ينوم_جينيراتور_أنواع_تابل_ريفيرينك": "alembic_pg_enum_generator.types.TableReference",
    "اليمبيك_بج_ينوم_جينيراتور_أنواع_كولومن_نوع": "alembic_pg_enum_generator.types.ColumnType",
    "اليمبيك_بج_ينوم_جينيراتور_إعداد_إعداد": "alembic_pg_enum_generator.config.Config",
    "اليمبيك_بج_ينوم_جينيراتور_إعداد_جلب_كونفيجوراتيون": "alembic_pg_enum_generator.config.get_configuration",
    "اليمبيك_بج_ينوم_جينيراتور_إعداد_ضبط_كونفيجوراتيون": "alembic_pg_enum_generator.config.set_configuration",
    "اليمبيك_بج_ينوم_جينيراتور_ديفينيد_ينومس_جلب_ديفينيد_ينومس": "alembic_pg_enum_generator.defined_enums.get_defined_enums",
    "اليمبيك_بج_ينوم_جينيراتور_ديفينيد_ينومس_جلب_كل_ينومس": "alembic_pg_enum_generator.defined_enums.get_all_enums",
    "اليمبيك_بج_ينوم_جينيراتور_ديكلاريد_ينومس_جلب_ديكلاريد_ينومس": "alembic_pg_enum_generator.declared_enums.get_declared_enums",
    "اليمبيك_بج_ينوم_جينيراتور_ديكلاريد_ينومس_جلب_ينوم_قيم": "alembic_pg_enum_generator.declared_enums.get_enum_values",
    "اليمبيك_بج_ينوم_جينيراتور_ديكلاريد_ينومس_كولومن_نوع_هل_ينوم": "alembic_pg_enum_generator.declared_enums.column_type_is_enum",
    "اليمبيك_بج_ينوم_جينيراتور_كومبار_ديسباتش_كومبار_ينومس_فور_اديتيونس": "alembic_pg_enum_generator.compare_dispatch.compare_enums_for_additions",
    "اليمبيك_بج_ينوم_جينيراتور_كونيكتيون_جلب_كونيكتيون": "alembic_pg_enum_generator.connection.get_connection",
}

ALEMBIC_PG_ENUM_GENERATOR_CONSTS = {
    "اليمبيك_بج_ينوم_جينيراتور_أضف_ينوم_قيمة_وب_TYPE_تشيكينج": "alembic_pg_enum_generator.add_enum_value_op.TYPE_CHECKING",
    "اليمبيك_بج_ينوم_جينيراتور_ديفينيد_ينومس_TYPE_تشيكينج": "alembic_pg_enum_generator.defined_enums.TYPE_CHECKING",
}

IMPORT_MODULES = ['alembic_pg_enum_generator', 'alembic_pg_enum_generator.add_enum_value_op', 'alembic_pg_enum_generator.compare_dispatch', 'alembic_pg_enum_generator.config', 'alembic_pg_enum_generator.connection', 'alembic_pg_enum_generator.declared_enums', 'alembic_pg_enum_generator.defined_enums', 'alembic_pg_enum_generator.types']
IMPORT_CHECK = r"(?<![\w.])(?:alembic_pg_enum_generator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALEMBIC_PG_ENUM_GENERATOR_HELP = [
    "# alembic_pg_enum_generator - مكتبة alembic_pg_enum_generator للغة APL",
]

_ALEMBIC_PG_ENUM_GENERATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alembic_pg_enum_generator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALEMBIC_PG_ENUM_GENERATOR_CONSTS:
        return ALEMBIC_PG_ENUM_GENERATOR_CONSTS[word]
    if word in ALEMBIC_PG_ENUM_GENERATOR_FUNCS:
        return ALEMBIC_PG_ENUM_GENERATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALEMBIC_PG_ENUM_GENERATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALEMBIC_PG_ENUM_GENERATOR_TOKEN.sub(_alembic_pg_enum_generator_replace, text)
