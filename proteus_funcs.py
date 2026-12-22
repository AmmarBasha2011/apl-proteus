"""مولّد تلقائياً — مكتبة proteus لـ APL.

مكتبة proteus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية proteus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROTEUS_FUNCS = {
    "مكتبة_إعداد_إعداد": "proteus.config.Config",
    "مكتبة_إعداد_إعداد_جلب_بروكسي": "proteus.config.Config.get_proxy",
    "مكتبة_إعداد_إعداد_جلب_بروكسي_ميثودس": "proteus.config.Config.get_proxy_methods",
    "مكتبة_إعداد_إعداد_ريسيت_كونتيكست": "proteus.config.Config.reset_context",
    "مكتبة_إعداد_إعداد_ضبط_كونتيكست": "proteus.config.Config.set_context",
    "مكتبة_إعداد_تريتوند_إعداد": "proteus.config.TrytondConfig",
    "مكتبة_إعداد_تريتوند_إعداد_جلب_بروكسي": "proteus.config.TrytondConfig.get_proxy",
    "مكتبة_إعداد_تريتوند_إعداد_جلب_بروكسي_ميثودس": "proteus.config.TrytondConfig.get_proxy_methods",
    "مكتبة_إعداد_تريتوند_بروكسي": "proteus.config.TrytondProxy",
    "مكتبة_إعداد_جلب_إعداد": "proteus.config.get_config",
    "مكتبة_إعداد_ضبط_تريتوند": "proteus.config.set_trytond",
    "مكتبة_إعداد_ضبط_كسملربك": "proteus.config.set_xmlrpc",
    "مكتبة_إعداد_ضبط_كسملربك_سيسيون": "proteus.config.set_xmlrpc_session",
    "مكتبة_إعداد_فرّغ_تاريخ": "proteus.config.dump_date",
    "مكتبة_إعداد_فرّغ_ديسيمال": "proteus.config.dump_decimal",
    "مكتبة_إعداد_فرّغ_ستروكت": "proteus.config.dump_struct",
    "مكتبة_إعداد_فرّغ_فرق_زمني": "proteus.config.dump_timedelta",
    "مكتبة_إعداد_فرّغ_لونج": "proteus.config.dump_long",
    "مكتبة_إعداد_فرّغ_وقت": "proteus.config.dump_time",
    "مكتبة_إعداد_كسملربك_إعداد": "proteus.config.XmlrpcConfig",
    "مكتبة_إعداد_كسملربك_إعداد_جلب_بروكسي": "proteus.config.XmlrpcConfig.get_proxy",
    "مكتبة_إعداد_كسملربك_إعداد_جلب_بروكسي_ميثودس": "proteus.config.XmlrpcConfig.get_proxy_methods",
    "مكتبة_إعداد_كسملربك_بروكسي": "proteus.config.XmlrpcProxy",
    "مكتبة_إعداد_كسملربك_ديكودير": "proteus.config.XMLRPCDecoder",
    "مكتبة_إعداد_كسملربك_ديكودير_ريجيستير": "proteus.config.XMLRPCDecoder.register",
    "مكتبة_إعداد_كونتيكست_ماناجير": "proteus.config.ContextManager",
    "مكتبة_إعداد_نهاية_ستروكت": "proteus.config.end_struct",
    "مكتبة_بولين_ديسكريبتور": "proteus.BooleanDescriptor",
    "مكتبة_بيسون_PYSON": "proteus.pyson.PYSON",
    "مكتبة_بيسون_PYSON_أنواع": "proteus.pyson.PYSON.types",
    "مكتبة_بيسون_PYSON_بيسون": "proteus.pyson.PYSON.pyson",
    "مكتبة_بيسون_PYSON_جلب": "proteus.pyson.PYSON.get",
    "مكتبة_بيسون_PYSON_ديكودير": "proteus.pyson.PYSONDecoder",
    "مكتبة_بيسون_PYSON_يحتوي": "proteus.pyson.PYSON.contains",
    "مكتبة_بيسون_PYSON_يفال": "proteus.pyson.PYSON.eval",
    "مكتبة_بيسون_PYSON_ين": "proteus.pyson.PYSON.in_",
    "مكتبة_بيسون_PYSON_ينكودير": "proteus.pyson.PYSONEncoder",
    "مكتبة_بيسون_PYSON_ينكودير_افتراضي": "proteus.pyson.PYSONEncoder.default",
    "مكتبة_بيسون_اند": "proteus.pyson.And",
    "مكتبة_بيسون_اند_أنواع": "proteus.pyson.And.types",
    "مكتبة_بيسون_اند_بيسون": "proteus.pyson.And.pyson",
    "مكتبة_بيسون_اند_يفال": "proteus.pyson.And.eval",
    "مكتبة_بيسون_تاريخ": "proteus.pyson.Date",
    "مكتبة_بيسون_تاريخ_أنواع": "proteus.pyson.Date.types",
    "مكتبة_بيسون_تاريخ_بيسون": "proteus.pyson.Date.pyson",
    "مكتبة_بيسون_تاريخ_ووقت": "proteus.pyson.DateTime",
    "مكتبة_بيسون_تاريخ_ووقت_أنواع": "proteus.pyson.DateTime.types",
    "مكتبة_بيسون_تاريخ_ووقت_بيسون": "proteus.pyson.DateTime.pyson",
    "مكتبة_بيسون_تاريخ_ووقت_يفال": "proteus.pyson.DateTime.eval",
    "مكتبة_بيسون_تاريخ_يفال": "proteus.pyson.Date.eval",
    "مكتبة_بيسون_جريتير": "proteus.pyson.Greater",
    "مكتبة_بيسون_جريتير_أنواع": "proteus.pyson.Greater.types",
    "مكتبة_بيسون_جريتير_بيسون": "proteus.pyson.Greater.pyson",
    "مكتبة_بيسون_جريتير_يفال": "proteus.pyson.Greater.eval",
    "مكتبة_بيسون_جلب": "proteus.pyson.Get",
    "مكتبة_بيسون_جلب_أنواع": "proteus.pyson.Get.types",
    "مكتبة_بيسون_جلب_بيسون": "proteus.pyson.Get.pyson",
    "مكتبة_بيسون_جلب_يفال": "proteus.pyson.Get.eval",
    "مكتبة_بيسون_طول": "proteus.pyson.Len",
    "مكتبة_بيسون_طول_أنواع": "proteus.pyson.Len.types",
    "مكتبة_بيسون_طول_بيسون": "proteus.pyson.Len.pyson",
    "مكتبة_بيسون_طول_يفال": "proteus.pyson.Len.eval",
    "مكتبة_بيسون_فرق_زمني": "proteus.pyson.TimeDelta",
    "مكتبة_بيسون_فرق_زمني_أنواع": "proteus.pyson.TimeDelta.types",
    "مكتبة_بيسون_فرق_زمني_بيسون": "proteus.pyson.TimeDelta.pyson",
    "مكتبة_بيسون_فرق_زمني_يفال": "proteus.pyson.TimeDelta.eval",
    "مكتبة_بيسون_ليس": "proteus.pyson.Less",
    "مكتبة_بيسون_ليس_بيسون": "proteus.pyson.Less.pyson",
    "مكتبة_بيسون_ليس_يفال": "proteus.pyson.Less.eval",
    "مكتبة_بيسون_منطقي": "proteus.pyson.Bool",
    "مكتبة_بيسون_منطقي_أنواع": "proteus.pyson.Bool.types",
    "مكتبة_بيسون_منطقي_بيسون": "proteus.pyson.Bool.pyson",
    "مكتبة_بيسون_منطقي_يفال": "proteus.pyson.Bool.eval",
    "مكتبة_بيسون_نوت": "proteus.pyson.Not",
    "مكتبة_بيسون_نوت_أنواع": "proteus.pyson.Not.types",
    "مكتبة_بيسون_نوت_بيسون": "proteus.pyson.Not.pyson",
    "مكتبة_بيسون_نوت_يفال": "proteus.pyson.Not.eval",
    "مكتبة_بيسون_ور": "proteus.pyson.Or",
    "مكتبة_بيسون_ور_بيسون": "proteus.pyson.Or.pyson",
    "مكتبة_بيسون_ور_يفال": "proteus.pyson.Or.eval",
    "مكتبة_بيسون_يف": "proteus.pyson.If",
    "مكتبة_بيسون_يف_أنواع": "proteus.pyson.If.types",
    "مكتبة_بيسون_يف_بيسون": "proteus.pyson.If.pyson",
    "مكتبة_بيسون_يف_يفال": "proteus.pyson.If.eval",
    "مكتبة_بيسون_يفال": "proteus.pyson.Eval",
    "مكتبة_بيسون_يفال_أنواع": "proteus.pyson.Eval.types",
    "مكتبة_بيسون_يفال_بيسون": "proteus.pyson.Eval.pyson",
    "مكتبة_بيسون_يفال_يفال": "proteus.pyson.Eval.eval",
    "مكتبة_بيسون_يكوال": "proteus.pyson.Equal",
    "مكتبة_بيسون_يكوال_أنواع": "proteus.pyson.Equal.types",
    "مكتبة_بيسون_يكوال_بيسون": "proteus.pyson.Equal.pyson",
    "مكتبة_بيسون_يكوال_يفال": "proteus.pyson.Equal.eval",
    "مكتبة_بيسون_ين": "proteus.pyson.In",
    "مكتبة_بيسون_ين_أنواع": "proteus.pyson.In.types",
    "مكتبة_بيسون_ين_بيسون": "proteus.pyson.In.pyson",
    "مكتبة_بيسون_ين_يفال": "proteus.pyson.In.eval",
    "مكتبة_بيناري_ديسكريبتور": "proteus.BinaryDescriptor",
    "مكتبة_تاريخ_ديسكريبتور": "proteus.DateDescriptor",
    "مكتبة_تاريخ_وقت_ديسكريبتور": "proteus.DateTimeDescriptor",
    "مكتبة_حرف_ديسكريبتور": "proteus.CharDescriptor",
    "مكتبة_دوالميثود": "proteus.dualmethod",
    "مكتبة_ريبورت": "proteus.Report",
    "مكتبة_ريبورت_يكسيكوت": "proteus.Report.execute",
    "مكتبة_ريفيرينك_ديسكريبتور": "proteus.ReferenceDescriptor",
    "مكتبة_ريفيرينك_قيمة_ديسكريبتور": "proteus.ReferenceValueDescriptor",
    "مكتبة_ريفيرينك_يفال_ديسكريبتور": "proteus.ReferenceEvalDescriptor",
    "مكتبة_سيليكتيون_ديسكريبتور": "proteus.SelectionDescriptor",
    "مكتبة_عشري_ديسكريبتور": "proteus.FloatDescriptor",
    "مكتبة_فيلد_ديسكريبتور": "proteus.FieldDescriptor",
    "مكتبة_قاموس_ديسكريبتور": "proteus.DictDescriptor",
    "مكتبة_قيمة_ديسكريبتور": "proteus.ValueDescriptor",
    "مكتبة_كثير_2_كثير_ديسكريبتور": "proteus.Many2ManyDescriptor",
    "مكتبة_كثير_2_كثير_قيمة_ديسكريبتور": "proteus.Many2ManyValueDescriptor",
    "مكتبة_كثير_2_كثير_يفال_ديسكريبتور": "proteus.Many2ManyEvalDescriptor",
    "مكتبة_كثير_2_واحد_ديسكريبتور": "proteus.Many2OneDescriptor",
    "مكتبة_كثير_2_واحد_قيمة_ديسكريبتور": "proteus.Many2OneValueDescriptor",
    "مكتبة_كثير_2_واحد_يفال_ديسكريبتور": "proteus.Many2OneEvalDescriptor",
    "مكتبة_لاونتش_اكتيون": "proteus.launch_action",
    "مكتبة_موديل": "proteus.Model",
    "مكتبة_موديل_احذف": "proteus.Model.delete",
    "مكتبة_موديل_جد": "proteus.Model.find",
    "مكتبة_موديل_جلب": "proteus.Model.get",
    "مكتبة_موديل_دوبليكات": "proteus.Model.duplicate",
    "مكتبة_موديل_ريسيت": "proteus.Model.reset",
    "مكتبة_موديل_ريلود": "proteus.Model.reload",
    "مكتبة_موديل_ساف": "proteus.Model.save",
    "مكتبة_موديل_قائمة": "proteus.ModelList",
    "مكتبة_موديل_قائمة_أدرج": "proteus.ModelList.insert",
    "مكتبة_موديل_قائمة_ألحق": "proteus.ModelList.append",
    "مكتبة_موديل_قائمة_احذف": "proteus.ModelList.remove",
    "مكتبة_موديل_قائمة_اسحب": "proteus.ModelList.pop",
    "مكتبة_موديل_قائمة_اعكس": "proteus.ModelList.reverse",
    "مكتبة_موديل_قائمة_جد": "proteus.ModelList.find",
    "مكتبة_موديل_قائمة_جديد": "proteus.ModelList.new",
    "مكتبة_موديل_قائمة_رتّب": "proteus.ModelList.sort",
    "مكتبة_موديل_قائمة_ضبط_تسلسل": "proteus.ModelList.set_sequence",
    "مكتبة_موديل_قائمة_مدّد": "proteus.ModelList.extend",
    "مكتبة_موديل_كليك": "proteus.Model.click",
    "مكتبة_موديل_نوتيفيكاتيونس": "proteus.Model.notifications",
    "مكتبة_مولتي_سيليكتيون_ديسكريبتور": "proteus.MultiSelectionDescriptor",
    "مكتبة_ميتا_موديل_فاكتوري": "proteus.MetaModelFactory",
    "مكتبة_نوميريك_ديسكريبتور": "proteus.NumericDescriptor",
    "مكتبة_واحد_2_كثير_ديسكريبتور": "proteus.One2ManyDescriptor",
    "مكتبة_واحد_2_كثير_قيمة_ديسكريبتور": "proteus.One2ManyValueDescriptor",
    "مكتبة_واحد_2_كثير_يفال_ديسكريبتور": "proteus.One2ManyEvalDescriptor",
    "مكتبة_واحد_2_واحد_ديسكريبتور": "proteus.One2OneDescriptor",
    "مكتبة_واحد_2_واحد_قيمة_ديسكريبتور": "proteus.One2OneValueDescriptor",
    "مكتبة_واحد_2_واحد_يفال_ديسكريبتور": "proteus.One2OneEvalDescriptor",
    "مكتبة_وقت_ديسكريبتور": "proteus.TimeDescriptor",
    "مكتبة_وقت_فرق_ديسكريبتور": "proteus.TimeDeltaDescriptor",
    "مكتبة_ويزارد": "proteus.Wizard",
    "مكتبة_ويزارد_يكسيكوت": "proteus.Wizard.execute",
    "مكتبة_يفال_ديسكريبتور": "proteus.EvalDescriptor",
    "مكتبة_ينتيجير_ديسكريبتور": "proteus.IntegerDescriptor",
}

PROTEUS_CONSTS = {
}

IMPORT_MODULES = ['proteus', 'proteus.config', 'proteus.pyson']
IMPORT_CHECK = r"(?<![\w.])(?:proteus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROTEUS_HELP = [
    "# proteus - مكتبة proteus للغة APL",
]

_PROTEUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _proteus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROTEUS_CONSTS:
        return PROTEUS_CONSTS[word]
    if word in PROTEUS_FUNCS:
        return PROTEUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROTEUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROTEUS_TOKEN.sub(_proteus_replace, text)
