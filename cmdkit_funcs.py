"""مولّد تلقائياً — مكتبة cmdkit لـ APL.

مكتبة cmdkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cmdkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CMDKIT_FUNCS = {
    "كمدكيت_إعداد_كونفيجوراتيون": "cmdkit.config.Configuration",
    "كمدكيت_إعداد_كونفيجوراتيون_اسحب": "cmdkit.config.Configuration.pop",
    "كمدكيت_إعداد_كونفيجوراتيون_اسحب_عنصراً": "cmdkit.config.Configuration.popitem",
    "كمدكيت_إعداد_كونفيجوراتيون_حدّث": "cmdkit.config.Configuration.update",
    "كمدكيت_إعداد_كونفيجوراتيون_خطأ": "cmdkit.config.ConfigurationError",
    "كمدكيت_إعداد_كونفيجوراتيون_دوبليكاتيس": "cmdkit.config.Configuration.duplicates",
    "كمدكيت_إعداد_كونفيجوراتيون_فروم_كونتيكست": "cmdkit.config.Configuration.from_context",
    "كمدكيت_إعداد_كونفيجوراتيون_فروم_لوكال": "cmdkit.config.Configuration.from_local",
    "كمدكيت_إعداد_كونفيجوراتيون_مدّد": "cmdkit.config.Configuration.extend",
    "كمدكيت_إعداد_كونفيجوراتيون_وهيتش": "cmdkit.config.Configuration.which",
    "كمدكيت_إعداد_كونفيجوراتيون_وهيريس": "cmdkit.config.Configuration.whereis",
    "كمدكيت_اب_ابليكاتيون": "cmdkit.app.Application",
    "كمدكيت_اب_ابليكاتيون_جمّع": "cmdkit.app.ApplicationGroup",
    "كمدكيت_اب_ابليكاتيون_جمّع_شغّل": "cmdkit.app.ApplicationGroup.run",
    "كمدكيت_اب_ابليكاتيون_جمّع_فروم_كمدلين": "cmdkit.app.ApplicationGroup.from_cmdline",
    "كمدكيت_اب_ابليكاتيون_شغّل": "cmdkit.app.Application.run",
    "كمدكيت_اب_ابليكاتيون_فروم_كمدلين": "cmdkit.app.Application.from_cmdline",
    "كمدكيت_اب_ابليكاتيون_فروم_ناميسباك": "cmdkit.app.Application.from_namespace",
    "كمدكيت_اب_ابليكاتيون_مين": "cmdkit.app.Application.main",
    "كمدكيت_اب_ابليكاتيون_هاندل_فيرسيون": "cmdkit.app.Application.handle_version",
    "كمدكيت_اب_ابليكاتيون_هاندل_هيلب": "cmdkit.app.Application.handle_help",
    "كمدكيت_اب_ابليكاتيون_هاندل_وساج": "cmdkit.app.Application.handle_usage",
    "كمدكيت_اب_كومبليتيد_كوماند": "cmdkit.app.CompletedCommand",
    "كمدكيت_اب_يكسيت_ستاتوس": "cmdkit.app.ExitStatus",
    "كمدكيت_انسي_انسي": "cmdkit.ansi.Ansi",
    "كمدكيت_انسي_فورمات_انسي": "cmdkit.ansi.format_ansi",
    "كمدكيت_انسي_كولوريز_وساج": "cmdkit.ansi.colorize_usage",
    "كمدكيت_بلاتفورم_اب_كونتيكست": "cmdkit.platform.AppContext",
    "كمدكيت_بلاتفورم_اب_كونتيكست_افتراضي": "cmdkit.platform.AppContext.default",
    "كمدكيت_تسجيل_سجل_ريكورد": "cmdkit.logging.LogRecord",
    "كمدكيت_تسجيل_سولف_ريلاتيف_وقت": "cmdkit.logging.solve_relative_time",
    "كمدكيت_تسجيل_لوجير": "cmdkit.logging.Logger",
    "كمدكيت_تسجيل_لوجير_افتراضي": "cmdkit.logging.Logger.default",
    "كمدكيت_تسجيل_لوجير_تراك": "cmdkit.logging.Logger.trace",
    "كمدكيت_تسجيل_لوجير_ديفيل": "cmdkit.logging.Logger.devel",
    "كمدكيت_تسجيل_لوجير_نوتيك": "cmdkit.logging.Logger.notice",
    "كمدكيت_تسجيل_لوجير_ويث_اسم": "cmdkit.logging.Logger.with_name",
    "كمدكيت_كلي_ارجومينت_خطأ": "cmdkit.cli.ArgumentError",
    "كمدكيت_كلي_فيرسيون_خيار": "cmdkit.cli.VersionOption",
    "كمدكيت_كلي_هيلب_خيار": "cmdkit.cli.HelpOption",
    "كمدكيت_كلي_ينتيرفاك": "cmdkit.cli.Interface",
    "كمدكيت_كلي_ينتيرفاك_برينت_هيلب": "cmdkit.cli.Interface.print_help",
    "كمدكيت_كلي_ينتيرفاك_برينت_وساج": "cmdkit.cli.Interface.print_usage",
    "كمدكيت_كلي_ينتيرفاك_خطأ": "cmdkit.cli.Interface.error",
    "كمدكيت_كلي_ينتيرفاك_فورمات_هيلب": "cmdkit.cli.Interface.format_help",
    "كمدكيت_كلي_ينتيرفاك_فورمات_وساج": "cmdkit.cli.Interface.format_usage",
    "كمدكيت_كلي_ينتيرفاك_يكسيت": "cmdkit.cli.Interface.exit",
    "كمدكيت_كونتريب_بويلدير_بويلدير_كونفيجوراتيون": "cmdkit.contrib.builder.BuilderConfiguration",
    "كمدكيت_كونتريب_بويلدير_بويلدير_كونفيجوراتيون_تريم": "cmdkit.contrib.builder.BuilderConfiguration.trim",
    "كمدكيت_كونتريب_بويلدير_بويلدير_كونفيجوراتيون_دوبليكاتيس": "cmdkit.contrib.builder.BuilderConfiguration.duplicates",
    "كمدكيت_كونتريب_بويلدير_بويلدير_ناميسباك": "cmdkit.contrib.builder.BuilderNamespace",
    "كمدكيت_كونتريب_بويلدير_بويلدير_ناميسباك_تريم": "cmdkit.contrib.builder.BuilderNamespace.trim",
    "كمدكيت_كونتريب_بويلدير_بويلدير_ناميسباك_دوبليكاتيس": "cmdkit.contrib.builder.BuilderNamespace.duplicates",
    "كمدكيت_ناميسباك_NS_كور_ميكسين": "cmdkit.namespace.NSCoreMixin",
    "كمدكيت_ناميسباك_NS_كور_ميكسين_حدّث": "cmdkit.namespace.NSCoreMixin.update",
    "كمدكيت_ناميسباك_ناميسباك": "cmdkit.namespace.Namespace",
    "كمدكيت_ناميسباك_ناميسباك_إلى_تمل": "cmdkit.namespace.Namespace.to_tml",
    "كمدكيت_ناميسباك_ناميسباك_إلى_تومل": "cmdkit.namespace.Namespace.to_toml",
    "كمدكيت_ناميسباك_ناميسباك_إلى_جسون": "cmdkit.namespace.Namespace.to_json",
    "كمدكيت_ناميسباك_ناميسباك_إلى_قاموس": "cmdkit.namespace.Namespace.to_dict",
    "كمدكيت_ناميسباك_ناميسباك_إلى_لوكال": "cmdkit.namespace.Namespace.to_local",
    "كمدكيت_ناميسباك_ناميسباك_إلى_يامل": "cmdkit.namespace.Namespace.to_yaml",
    "كمدكيت_ناميسباك_ناميسباك_إلى_يمل": "cmdkit.namespace.Namespace.to_yml",
    "كمدكيت_ناميسباك_ناميسباك_إلى_ينف": "cmdkit.namespace.Namespace.to_env",
    "كمدكيت_ناميسباك_ناميسباك_دوبليكاتيس": "cmdkit.namespace.Namespace.duplicates",
    "كمدكيت_ناميسباك_ناميسباك_فروم_تمل": "cmdkit.namespace.Namespace.from_tml",
    "كمدكيت_ناميسباك_ناميسباك_فروم_تومل": "cmdkit.namespace.Namespace.from_toml",
    "كمدكيت_ناميسباك_ناميسباك_فروم_جسون": "cmdkit.namespace.Namespace.from_json",
    "كمدكيت_ناميسباك_ناميسباك_فروم_قاموس": "cmdkit.namespace.Namespace.from_dict",
    "كمدكيت_ناميسباك_ناميسباك_فروم_لوكال": "cmdkit.namespace.Namespace.from_local",
    "كمدكيت_ناميسباك_ناميسباك_فروم_يامل": "cmdkit.namespace.Namespace.from_yaml",
    "كمدكيت_ناميسباك_ناميسباك_فروم_يمل": "cmdkit.namespace.Namespace.from_yml",
    "كمدكيت_ناميسباك_ناميسباك_فروم_ينف": "cmdkit.namespace.Namespace.from_env",
    "كمدكيت_ناميسباك_ناميسباك_وهيريس": "cmdkit.namespace.Namespace.whereis",
    "كمدكيت_ناميسباك_ينفيرون": "cmdkit.namespace.Environ",
    "كمدكيت_ناميسباك_ينفيرون_ريدوك": "cmdkit.namespace.Environ.reduce",
    "كمدكيت_ناميسباك_ينفيرون_سطّح": "cmdkit.namespace.Environ.flatten",
    "كمدكيت_ناميسباك_ينفيرون_يكسباند": "cmdkit.namespace.Environ.expand",
    "كمدكيت_ناميسباك_ينفيرون_يكسبورت": "cmdkit.namespace.Environ.export",
}

CMDKIT_CONSTS = {
    "كمدكيت_اب_ابليكاتيون_ALLOW_نورجس": "cmdkit.app.Application.ALLOW_NOARGS",
    "كمدكيت_اب_ابليكاتيون_جمّع_ALLOW_PARSE": "cmdkit.app.ApplicationGroup.ALLOW_PARSE",
    "كمدكيت_افتراضي_تسجيل_STYLE": "cmdkit.DEFAULT_LOGGING_STYLE",
    "كمدكيت_انسي_COLOR_ستداوت": "cmdkit.ansi.COLOR_STDOUT",
    "كمدكيت_انسي_COLOR_ستدير": "cmdkit.ansi.COLOR_STDERR",
    "كمدكيت_انسي_FORCE_COLOR": "cmdkit.ansi.FORCE_COLOR",
    "كمدكيت_انسي_NOT_كوتيد": "cmdkit.ansi.NOT_QUOTED",
    "كمدكيت_انسي_NO_COLOR": "cmdkit.ansi.NO_COLOR",
    "كمدكيت_بلاتفورم_CWD": "cmdkit.platform.CWD",
    "كمدكيت_بلاتفورم_HOME": "cmdkit.platform.HOME",
    "كمدكيت_تسجيل_COLOR_ستدير": "cmdkit.logging.COLOR_STDERR",
    "كمدكيت_تسجيل_DEBUG": "cmdkit.logging.DEBUG",
    "كمدكيت_تسجيل_DEVEL": "cmdkit.logging.DEVEL",
    "كمدكيت_تسجيل_ERROR": "cmdkit.logging.ERROR",
    "كمدكيت_تسجيل_INFO": "cmdkit.logging.INFO",
    "كمدكيت_تسجيل_TRACE": "cmdkit.logging.TRACE",
    "كمدكيت_تسجيل_افتراضي_تسجيل_STYLE": "cmdkit.logging.DEFAULT_LOGGING_STYLE",
    "كمدكيت_تسجيل_كريتيكال": "cmdkit.logging.CRITICAL",
    "كمدكيت_تسجيل_نوتسيت": "cmdkit.logging.NOTSET",
    "كمدكيت_تسجيل_نوتيك": "cmdkit.logging.NOTICE",
    "كمدكيت_تسجيل_هوستنام": "cmdkit.logging.HOSTNAME",
    "كمدكيت_تسجيل_هوستنام_SHORT": "cmdkit.logging.HOSTNAME_SHORT",
    "كمدكيت_تسجيل_وارنينج": "cmdkit.logging.WARNING",
    "كمدكيت_تسجيل_ينستانك": "cmdkit.logging.INSTANCE",
}

IMPORT_MODULES = ['cmdkit', 'cmdkit.ansi', 'cmdkit.app', 'cmdkit.cli', 'cmdkit.config', 'cmdkit.contrib.builder', 'cmdkit.logging', 'cmdkit.namespace', 'cmdkit.platform']
IMPORT_CHECK = r"(?<![\w.])(?:cmdkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CMDKIT_HELP = [
    "# cmdkit - مكتبة cmdkit للغة APL",
]

_CMDKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cmdkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CMDKIT_CONSTS:
        return CMDKIT_CONSTS[word]
    if word in CMDKIT_FUNCS:
        return CMDKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CMDKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CMDKIT_TOKEN.sub(_cmdkit_replace, text)
