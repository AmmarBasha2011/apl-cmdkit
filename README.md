# مكتبة cmdkit للغة APL

مكتبة cmdkit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cmdkit`.

## التثبيت

```
عمار مكتبة تحميل cmdkit
```

أو من داخل مشروعك:

```apl
استورد cmdkit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cmdkit`، فلازم تكون متسطبة:

```
pip install cmdkit
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 79، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كمدكيت_إعداد_كونفيجوراتيون` | `cmdkit.config.Configuration` | دالة |
| `كمدكيت_إعداد_كونفيجوراتيون_اسحب` | `cmdkit.config.Configuration.pop` | دالة |
| `كمدكيت_إعداد_كونفيجوراتيون_اسحب_عنصراً` | `cmdkit.config.Configuration.popitem` | دالة |
| `كمدكيت_إعداد_كونفيجوراتيون_حدّث` | `cmdkit.config.Configuration.update` | دالة |
| `كمدكيت_إعداد_كونفيجوراتيون_خطأ` | `cmdkit.config.ConfigurationError` | دالة |
| `كمدكيت_إعداد_كونفيجوراتيون_دوبليكاتيس` | `cmdkit.config.Configuration.duplicates` | دالة |
| `كمدكيت_إعداد_كونفيجوراتيون_فروم_كونتيكست` | `cmdkit.config.Configuration.from_context` | دالة |
| `كمدكيت_إعداد_كونفيجوراتيون_فروم_لوكال` | `cmdkit.config.Configuration.from_local` | دالة |
| `كمدكيت_إعداد_كونفيجوراتيون_مدّد` | `cmdkit.config.Configuration.extend` | دالة |
| `كمدكيت_إعداد_كونفيجوراتيون_وهيتش` | `cmdkit.config.Configuration.which` | دالة |
| `كمدكيت_إعداد_كونفيجوراتيون_وهيريس` | `cmdkit.config.Configuration.whereis` | دالة |
| `كمدكيت_اب_ابليكاتيون` | `cmdkit.app.Application` | دالة |
| `كمدكيت_اب_ابليكاتيون_جمّع` | `cmdkit.app.ApplicationGroup` | دالة |
| `كمدكيت_اب_ابليكاتيون_جمّع_شغّل` | `cmdkit.app.ApplicationGroup.run` | دالة |
| `كمدكيت_اب_ابليكاتيون_جمّع_فروم_كمدلين` | `cmdkit.app.ApplicationGroup.from_cmdline` | دالة |
| `كمدكيت_اب_ابليكاتيون_شغّل` | `cmdkit.app.Application.run` | دالة |
| `كمدكيت_اب_ابليكاتيون_فروم_كمدلين` | `cmdkit.app.Application.from_cmdline` | دالة |
| `كمدكيت_اب_ابليكاتيون_فروم_ناميسباك` | `cmdkit.app.Application.from_namespace` | دالة |
| `كمدكيت_اب_ابليكاتيون_مين` | `cmdkit.app.Application.main` | دالة |
| `كمدكيت_اب_ابليكاتيون_هاندل_فيرسيون` | `cmdkit.app.Application.handle_version` | دالة |
| `كمدكيت_اب_ابليكاتيون_هاندل_هيلب` | `cmdkit.app.Application.handle_help` | دالة |
| `كمدكيت_اب_ابليكاتيون_هاندل_وساج` | `cmdkit.app.Application.handle_usage` | دالة |
| `كمدكيت_اب_كومبليتيد_كوماند` | `cmdkit.app.CompletedCommand` | دالة |
| `كمدكيت_اب_يكسيت_ستاتوس` | `cmdkit.app.ExitStatus` | دالة |
| `كمدكيت_انسي_انسي` | `cmdkit.ansi.Ansi` | دالة |
| `كمدكيت_انسي_فورمات_انسي` | `cmdkit.ansi.format_ansi` | دالة |
| `كمدكيت_انسي_كولوريز_وساج` | `cmdkit.ansi.colorize_usage` | دالة |
| `كمدكيت_بلاتفورم_اب_كونتيكست` | `cmdkit.platform.AppContext` | دالة |
| `كمدكيت_بلاتفورم_اب_كونتيكست_افتراضي` | `cmdkit.platform.AppContext.default` | دالة |
| `كمدكيت_تسجيل_سجل_ريكورد` | `cmdkit.logging.LogRecord` | دالة |
| `كمدكيت_تسجيل_سولف_ريلاتيف_وقت` | `cmdkit.logging.solve_relative_time` | دالة |
| `كمدكيت_تسجيل_لوجير` | `cmdkit.logging.Logger` | دالة |
| `كمدكيت_تسجيل_لوجير_افتراضي` | `cmdkit.logging.Logger.default` | دالة |
| `كمدكيت_تسجيل_لوجير_تراك` | `cmdkit.logging.Logger.trace` | دالة |
| `كمدكيت_تسجيل_لوجير_ديفيل` | `cmdkit.logging.Logger.devel` | دالة |
| `كمدكيت_تسجيل_لوجير_نوتيك` | `cmdkit.logging.Logger.notice` | دالة |
| `كمدكيت_تسجيل_لوجير_ويث_اسم` | `cmdkit.logging.Logger.with_name` | دالة |
| `كمدكيت_كلي_ارجومينت_خطأ` | `cmdkit.cli.ArgumentError` | دالة |
| `كمدكيت_كلي_فيرسيون_خيار` | `cmdkit.cli.VersionOption` | دالة |
| `كمدكيت_كلي_هيلب_خيار` | `cmdkit.cli.HelpOption` | دالة |
| `كمدكيت_كلي_ينتيرفاك` | `cmdkit.cli.Interface` | دالة |
| `كمدكيت_كلي_ينتيرفاك_برينت_هيلب` | `cmdkit.cli.Interface.print_help` | دالة |
| `كمدكيت_كلي_ينتيرفاك_برينت_وساج` | `cmdkit.cli.Interface.print_usage` | دالة |
| `كمدكيت_كلي_ينتيرفاك_خطأ` | `cmdkit.cli.Interface.error` | دالة |
| `كمدكيت_كلي_ينتيرفاك_فورمات_هيلب` | `cmdkit.cli.Interface.format_help` | دالة |
| `كمدكيت_كلي_ينتيرفاك_فورمات_وساج` | `cmdkit.cli.Interface.format_usage` | دالة |
| `كمدكيت_كلي_ينتيرفاك_يكسيت` | `cmdkit.cli.Interface.exit` | دالة |
| `كمدكيت_كونتريب_بويلدير_بويلدير_كونفيجوراتيون` | `cmdkit.contrib.builder.BuilderConfiguration` | دالة |
| `كمدكيت_كونتريب_بويلدير_بويلدير_كونفيجوراتيون_تريم` | `cmdkit.contrib.builder.BuilderConfiguration.trim` | دالة |
| `كمدكيت_كونتريب_بويلدير_بويلدير_كونفيجوراتيون_دوبليكاتيس` | `cmdkit.contrib.builder.BuilderConfiguration.duplicates` | دالة |
| `كمدكيت_كونتريب_بويلدير_بويلدير_ناميسباك` | `cmdkit.contrib.builder.BuilderNamespace` | دالة |
| `كمدكيت_كونتريب_بويلدير_بويلدير_ناميسباك_تريم` | `cmdkit.contrib.builder.BuilderNamespace.trim` | دالة |
| `كمدكيت_كونتريب_بويلدير_بويلدير_ناميسباك_دوبليكاتيس` | `cmdkit.contrib.builder.BuilderNamespace.duplicates` | دالة |
| `كمدكيت_ناميسباك_NS_كور_ميكسين` | `cmdkit.namespace.NSCoreMixin` | دالة |
| `كمدكيت_ناميسباك_NS_كور_ميكسين_حدّث` | `cmdkit.namespace.NSCoreMixin.update` | دالة |
| `كمدكيت_ناميسباك_ناميسباك` | `cmdkit.namespace.Namespace` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_إلى_تمل` | `cmdkit.namespace.Namespace.to_tml` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_إلى_تومل` | `cmdkit.namespace.Namespace.to_toml` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_إلى_جسون` | `cmdkit.namespace.Namespace.to_json` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_إلى_قاموس` | `cmdkit.namespace.Namespace.to_dict` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_إلى_لوكال` | `cmdkit.namespace.Namespace.to_local` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_إلى_يامل` | `cmdkit.namespace.Namespace.to_yaml` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_إلى_يمل` | `cmdkit.namespace.Namespace.to_yml` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_إلى_ينف` | `cmdkit.namespace.Namespace.to_env` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_دوبليكاتيس` | `cmdkit.namespace.Namespace.duplicates` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_فروم_تمل` | `cmdkit.namespace.Namespace.from_tml` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_فروم_تومل` | `cmdkit.namespace.Namespace.from_toml` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_فروم_جسون` | `cmdkit.namespace.Namespace.from_json` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_فروم_قاموس` | `cmdkit.namespace.Namespace.from_dict` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_فروم_لوكال` | `cmdkit.namespace.Namespace.from_local` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_فروم_يامل` | `cmdkit.namespace.Namespace.from_yaml` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_فروم_يمل` | `cmdkit.namespace.Namespace.from_yml` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_فروم_ينف` | `cmdkit.namespace.Namespace.from_env` | دالة |
| `كمدكيت_ناميسباك_ناميسباك_وهيريس` | `cmdkit.namespace.Namespace.whereis` | دالة |
| `كمدكيت_ناميسباك_ينفيرون` | `cmdkit.namespace.Environ` | دالة |
| `كمدكيت_ناميسباك_ينفيرون_ريدوك` | `cmdkit.namespace.Environ.reduce` | دالة |
| `كمدكيت_ناميسباك_ينفيرون_سطّح` | `cmdkit.namespace.Environ.flatten` | دالة |
| `كمدكيت_ناميسباك_ينفيرون_يكسباند` | `cmdkit.namespace.Environ.expand` | دالة |
| `كمدكيت_ناميسباك_ينفيرون_يكسبورت` | `cmdkit.namespace.Environ.export` | دالة |
| `كمدكيت_اب_ابليكاتيون_ALLOW_نورجس` | `cmdkit.app.Application.ALLOW_NOARGS` | ثابت |
| `كمدكيت_اب_ابليكاتيون_جمّع_ALLOW_PARSE` | `cmdkit.app.ApplicationGroup.ALLOW_PARSE` | ثابت |
| `كمدكيت_افتراضي_تسجيل_STYLE` | `cmdkit.DEFAULT_LOGGING_STYLE` | ثابت |
| `كمدكيت_انسي_COLOR_ستداوت` | `cmdkit.ansi.COLOR_STDOUT` | ثابت |
| `كمدكيت_انسي_COLOR_ستدير` | `cmdkit.ansi.COLOR_STDERR` | ثابت |
| `كمدكيت_انسي_FORCE_COLOR` | `cmdkit.ansi.FORCE_COLOR` | ثابت |
| `كمدكيت_انسي_NOT_كوتيد` | `cmdkit.ansi.NOT_QUOTED` | ثابت |
| `كمدكيت_انسي_NO_COLOR` | `cmdkit.ansi.NO_COLOR` | ثابت |
| `كمدكيت_بلاتفورم_CWD` | `cmdkit.platform.CWD` | ثابت |
| `كمدكيت_بلاتفورم_HOME` | `cmdkit.platform.HOME` | ثابت |
| `كمدكيت_تسجيل_COLOR_ستدير` | `cmdkit.logging.COLOR_STDERR` | ثابت |
| `كمدكيت_تسجيل_DEBUG` | `cmdkit.logging.DEBUG` | ثابت |
| `كمدكيت_تسجيل_DEVEL` | `cmdkit.logging.DEVEL` | ثابت |
| `كمدكيت_تسجيل_ERROR` | `cmdkit.logging.ERROR` | ثابت |
| `كمدكيت_تسجيل_INFO` | `cmdkit.logging.INFO` | ثابت |
| `كمدكيت_تسجيل_TRACE` | `cmdkit.logging.TRACE` | ثابت |
| `كمدكيت_تسجيل_افتراضي_تسجيل_STYLE` | `cmdkit.logging.DEFAULT_LOGGING_STYLE` | ثابت |
| `كمدكيت_تسجيل_كريتيكال` | `cmdkit.logging.CRITICAL` | ثابت |
| `كمدكيت_تسجيل_نوتسيت` | `cmdkit.logging.NOTSET` | ثابت |
| `كمدكيت_تسجيل_نوتيك` | `cmdkit.logging.NOTICE` | ثابت |
| `كمدكيت_تسجيل_هوستنام` | `cmdkit.logging.HOSTNAME` | ثابت |
| `كمدكيت_تسجيل_هوستنام_SHORT` | `cmdkit.logging.HOSTNAME_SHORT` | ثابت |
| `كمدكيت_تسجيل_وارنينج` | `cmdkit.logging.WARNING` | ثابت |
| `كمدكيت_تسجيل_ينستانك` | `cmdkit.logging.INSTANCE` | ثابت |
