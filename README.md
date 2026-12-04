# مكتبة pypac للغة APL

مكتبة pypac للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pypac`.

## التثبيت

```
عمار مكتبة تحميل pypac
```

أو من داخل مشروعك:

```apl
استورد pypac
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pypac`، فلازم تكون متسطبة:

```
pip install PyPAC
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 52، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيباك_ابي_PAC_سيسيون` | `pypac.api.PACSession` | دالة |
| `بيباك_ابي_PAC_سيسيون_جلب_باك` | `pypac.api.PACSession.get_pac` | دالة |
| `بيباك_ابي_PAC_سيسيون_دو_بروكسي_فيلوفير` | `pypac.api.PACSession.do_proxy_failover` | دالة |
| `بيباك_ابي_PAC_سيسيون_ريكويست` | `pypac.api.PACSession.request` | دالة |
| `بيباك_ابي_افتراضي_بروكسي_فيل_استثناء_صفّي` | `pypac.api.default_proxy_fail_exception_filter` | دالة |
| `بيباك_ابي_افتراضي_بروكسي_فيل_ريسبونس_صفّي` | `pypac.api.default_proxy_fail_response_filter` | دالة |
| `بيباك_ابي_باك_كونتيكست_فور_ورل` | `pypac.api.pac_context_for_url` | دالة |
| `بيباك_ابي_جلب_باك` | `pypac.api.get_pac` | دالة |
| `بيباك_ابي_دونلود_باك` | `pypac.api.download_pac` | دالة |
| `بيباك_ابي_كوليكت_باك_ورلس` | `pypac.api.collect_pac_urls` | دالة |
| `بيباك_بارسير_PAC_ملف` | `pypac.parser.PACFile` | دالة |
| `بيباك_بارسير_PAC_ملف_جد_بروكسي_فور_ورل` | `pypac.parser.PACFile.find_proxy_for_url` | دالة |
| `بيباك_بارسير_بارس_باك_قيمة` | `pypac.parser.parse_pac_value` | دالة |
| `بيباك_بارسير_باك_كومبليكسيتي_خطأ` | `pypac.parser.PacComplexityError` | دالة |
| `بيباك_بارسير_بروكسي_ورل` | `pypac.parser.proxy_url` | دالة |
| `بيباك_بارسير_بيمبورت_خطأ` | `pypac.parser.PyimportError` | دالة |
| `بيباك_بارسير_فونكتيونس_اليرت` | `pypac.parser_functions.alert` | دالة |
| `بيباك_بارسير_فونكتيونس_تاريخ_مدى` | `pypac.parser_functions.dateRange` | دالة |
| `بيباك_بارسير_فونكتيونس_دنس_دومين_ليفيلس` | `pypac.parser_functions.dnsDomainLevels` | دالة |
| `بيباك_بارسير_فونكتيونس_دنس_دومين_هل` | `pypac.parser_functions.dnsDomainIs` | دالة |
| `بيباك_بارسير_فونكتيونس_دنس_ريسولف` | `pypac.parser_functions.dnsResolve` | دالة |
| `بيباك_بارسير_فونكتيونس_ش_يكسب_طابق` | `pypac.parser_functions.shExpMatch` | دالة |
| `بيباك_بارسير_فونكتيونس_لوكال_هوست_ور_دومين_هل` | `pypac.parser_functions.localHostOrDomainIs` | دالة |
| `بيباك_بارسير_فونكتيونس_مي_يب_ادريس` | `pypac.parser_functions.myIpAddress` | دالة |
| `بيباك_بارسير_فونكتيونس_هل_بلين_هوست_اسم` | `pypac.parser_functions.isPlainHostName` | دالة |
| `بيباك_بارسير_فونكتيونس_هل_ريسولفابل` | `pypac.parser_functions.isResolvable` | دالة |
| `بيباك_بارسير_فونكتيونس_هل_ين_نيت` | `pypac.parser_functions.isInNet` | دالة |
| `بيباك_بارسير_فونكتيونس_وقت_مدى` | `pypac.parser_functions.timeRange` | دالة |
| `بيباك_بارسير_فونكتيونس_ويكدي_مدى` | `pypac.parser_functions.weekdayRange` | دالة |
| `بيباك_بارسير_فونكتيونس_يكس_جلب_كلينت_فيرسيون` | `pypac.parser_functions_ex.getClientVersion` | دالة |
| `بيباك_بارسير_فونكتيونس_يكس_دنس_ريسولف_يكس` | `pypac.parser_functions_ex.dnsResolveEx` | دالة |
| `بيباك_بارسير_فونكتيونس_يكس_رتّب_يب_ادريس_قائمة` | `pypac.parser_functions_ex.sortIpAddressList` | دالة |
| `بيباك_بارسير_فونكتيونس_يكس_مي_يب_ادريس_يكس` | `pypac.parser_functions_ex.myIpAddressEx` | دالة |
| `بيباك_بارسير_فونكتيونس_يكس_هل_ريسولفابل_يكس` | `pypac.parser_functions_ex.isResolvableEx` | دالة |
| `بيباك_بارسير_فونكتيونس_يكس_هل_ين_نيت_يكس` | `pypac.parser_functions_ex.isInNetEx` | دالة |
| `بيباك_بارسير_مالفورميد_باك_خطأ` | `pypac.parser.MalformedPacError` | دالة |
| `بيباك_ريسولفير_أضف_بروكسي_اوث` | `pypac.resolver.add_proxy_auth` | دالة |
| `بيباك_ريسولفير_بروكسي_إعداد_يكسهاوستيد_خطأ` | `pypac.resolver.ProxyConfigExhaustedError` | دالة |
| `بيباك_ريسولفير_بروكسي_باراميتير_فور_ريكويستس` | `pypac.resolver.proxy_parameter_for_requests` | دالة |
| `بيباك_ريسولفير_بروكسي_ريسولفير` | `pypac.resolver.ProxyResolver` | دالة |
| `بيباك_ريسولفير_بروكسي_ريسولفير_بان_بروكسي` | `pypac.resolver.ProxyResolver.ban_proxy` | دالة |
| `بيباك_ريسولفير_بروكسي_ريسولفير_جلب_بروكسي` | `pypac.resolver.ProxyResolver.get_proxy` | دالة |
| `بيباك_ريسولفير_بروكسي_ريسولفير_جلب_بروكسي_فور_ريكويستس` | `pypac.resolver.ProxyResolver.get_proxy_for_requests` | دالة |
| `بيباك_ريسولفير_بروكسي_ريسولفير_جلب_بروكسيس` | `pypac.resolver.ProxyResolver.get_proxies` | دالة |
| `بيباك_ريسولفير_بروكسي_ريسولفير_ونبان_كل` | `pypac.resolver.ProxyResolver.unban_all` | دالة |
| `بيباك_وباد_بروكسي_ورلس_فروم_دنس` | `pypac.wpad.proxy_urls_from_dns` | دالة |
| `بيباك_وباد_وباد_سيرتش_ورلس` | `pypac.wpad.wpad_search_urls` | دالة |
| `بيباك_وس_سيتينجس_اوتوكونفيج_ورل_فروم_بريفيرينسيس` | `pypac.os_settings.autoconfig_url_from_preferences` | دالة |
| `بيباك_وس_سيتينجس_اوتوكونفيج_ورل_فروم_ريجيستري` | `pypac.os_settings.autoconfig_url_from_registry` | دالة |
| `بيباك_وس_سيتينجس_ملف_ورل_إلى_لوكال_مسار` | `pypac.os_settings.file_url_to_local_path` | دالة |
| `بيباك_وس_سيتينجس_نوت_داروين_خطأ` | `pypac.os_settings.NotDarwinError` | دالة |
| `بيباك_وس_سيتينجس_نوت_نوافذ_خطأ` | `pypac.os_settings.NotWindowsError` | دالة |
| `بيباك_ابي_ON_داروين` | `pypac.api.ON_DARWIN` | ثابت |
| `بيباك_ابي_ON_نوافذ` | `pypac.api.ON_WINDOWS` | ثابت |
| `بيباك_بارسير_فونكتيونس_ON_PY3` | `pypac.parser_functions.ON_PY3` | ثابت |
| `بيباك_بارسير_فونكتيونس_يكس_ON_PY3` | `pypac.parser_functions_ex.ON_PY3` | ثابت |
| `بيباك_ريسولفير_ON_PY3` | `pypac.resolver.ON_PY3` | ثابت |
| `بيباك_وس_سيتينجس_ON_PY3` | `pypac.os_settings.ON_PY3` | ثابت |
| `بيباك_وس_سيتينجس_ON_داروين` | `pypac.os_settings.ON_DARWIN` | ثابت |
| `بيباك_وس_سيتينجس_ON_نوافذ` | `pypac.os_settings.ON_WINDOWS` | ثابت |
