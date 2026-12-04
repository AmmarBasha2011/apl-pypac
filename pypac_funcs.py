"""مولّد تلقائياً — مكتبة pypac لـ APL.

مكتبة pypac للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pypac، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPAC_FUNCS = {
    "بيباك_ابي_PAC_سيسيون": "pypac.api.PACSession",
    "بيباك_ابي_PAC_سيسيون_جلب_باك": "pypac.api.PACSession.get_pac",
    "بيباك_ابي_PAC_سيسيون_دو_بروكسي_فيلوفير": "pypac.api.PACSession.do_proxy_failover",
    "بيباك_ابي_PAC_سيسيون_ريكويست": "pypac.api.PACSession.request",
    "بيباك_ابي_افتراضي_بروكسي_فيل_استثناء_صفّي": "pypac.api.default_proxy_fail_exception_filter",
    "بيباك_ابي_افتراضي_بروكسي_فيل_ريسبونس_صفّي": "pypac.api.default_proxy_fail_response_filter",
    "بيباك_ابي_باك_كونتيكست_فور_ورل": "pypac.api.pac_context_for_url",
    "بيباك_ابي_جلب_باك": "pypac.api.get_pac",
    "بيباك_ابي_دونلود_باك": "pypac.api.download_pac",
    "بيباك_ابي_كوليكت_باك_ورلس": "pypac.api.collect_pac_urls",
    "بيباك_بارسير_PAC_ملف": "pypac.parser.PACFile",
    "بيباك_بارسير_PAC_ملف_جد_بروكسي_فور_ورل": "pypac.parser.PACFile.find_proxy_for_url",
    "بيباك_بارسير_بارس_باك_قيمة": "pypac.parser.parse_pac_value",
    "بيباك_بارسير_باك_كومبليكسيتي_خطأ": "pypac.parser.PacComplexityError",
    "بيباك_بارسير_بروكسي_ورل": "pypac.parser.proxy_url",
    "بيباك_بارسير_بيمبورت_خطأ": "pypac.parser.PyimportError",
    "بيباك_بارسير_فونكتيونس_اليرت": "pypac.parser_functions.alert",
    "بيباك_بارسير_فونكتيونس_تاريخ_مدى": "pypac.parser_functions.dateRange",
    "بيباك_بارسير_فونكتيونس_دنس_دومين_ليفيلس": "pypac.parser_functions.dnsDomainLevels",
    "بيباك_بارسير_فونكتيونس_دنس_دومين_هل": "pypac.parser_functions.dnsDomainIs",
    "بيباك_بارسير_فونكتيونس_دنس_ريسولف": "pypac.parser_functions.dnsResolve",
    "بيباك_بارسير_فونكتيونس_ش_يكسب_طابق": "pypac.parser_functions.shExpMatch",
    "بيباك_بارسير_فونكتيونس_لوكال_هوست_ور_دومين_هل": "pypac.parser_functions.localHostOrDomainIs",
    "بيباك_بارسير_فونكتيونس_مي_يب_ادريس": "pypac.parser_functions.myIpAddress",
    "بيباك_بارسير_فونكتيونس_هل_بلين_هوست_اسم": "pypac.parser_functions.isPlainHostName",
    "بيباك_بارسير_فونكتيونس_هل_ريسولفابل": "pypac.parser_functions.isResolvable",
    "بيباك_بارسير_فونكتيونس_هل_ين_نيت": "pypac.parser_functions.isInNet",
    "بيباك_بارسير_فونكتيونس_وقت_مدى": "pypac.parser_functions.timeRange",
    "بيباك_بارسير_فونكتيونس_ويكدي_مدى": "pypac.parser_functions.weekdayRange",
    "بيباك_بارسير_فونكتيونس_يكس_جلب_كلينت_فيرسيون": "pypac.parser_functions_ex.getClientVersion",
    "بيباك_بارسير_فونكتيونس_يكس_دنس_ريسولف_يكس": "pypac.parser_functions_ex.dnsResolveEx",
    "بيباك_بارسير_فونكتيونس_يكس_رتّب_يب_ادريس_قائمة": "pypac.parser_functions_ex.sortIpAddressList",
    "بيباك_بارسير_فونكتيونس_يكس_مي_يب_ادريس_يكس": "pypac.parser_functions_ex.myIpAddressEx",
    "بيباك_بارسير_فونكتيونس_يكس_هل_ريسولفابل_يكس": "pypac.parser_functions_ex.isResolvableEx",
    "بيباك_بارسير_فونكتيونس_يكس_هل_ين_نيت_يكس": "pypac.parser_functions_ex.isInNetEx",
    "بيباك_بارسير_مالفورميد_باك_خطأ": "pypac.parser.MalformedPacError",
    "بيباك_ريسولفير_أضف_بروكسي_اوث": "pypac.resolver.add_proxy_auth",
    "بيباك_ريسولفير_بروكسي_إعداد_يكسهاوستيد_خطأ": "pypac.resolver.ProxyConfigExhaustedError",
    "بيباك_ريسولفير_بروكسي_باراميتير_فور_ريكويستس": "pypac.resolver.proxy_parameter_for_requests",
    "بيباك_ريسولفير_بروكسي_ريسولفير": "pypac.resolver.ProxyResolver",
    "بيباك_ريسولفير_بروكسي_ريسولفير_بان_بروكسي": "pypac.resolver.ProxyResolver.ban_proxy",
    "بيباك_ريسولفير_بروكسي_ريسولفير_جلب_بروكسي": "pypac.resolver.ProxyResolver.get_proxy",
    "بيباك_ريسولفير_بروكسي_ريسولفير_جلب_بروكسي_فور_ريكويستس": "pypac.resolver.ProxyResolver.get_proxy_for_requests",
    "بيباك_ريسولفير_بروكسي_ريسولفير_جلب_بروكسيس": "pypac.resolver.ProxyResolver.get_proxies",
    "بيباك_ريسولفير_بروكسي_ريسولفير_ونبان_كل": "pypac.resolver.ProxyResolver.unban_all",
    "بيباك_وباد_بروكسي_ورلس_فروم_دنس": "pypac.wpad.proxy_urls_from_dns",
    "بيباك_وباد_وباد_سيرتش_ورلس": "pypac.wpad.wpad_search_urls",
    "بيباك_وس_سيتينجس_اوتوكونفيج_ورل_فروم_بريفيرينسيس": "pypac.os_settings.autoconfig_url_from_preferences",
    "بيباك_وس_سيتينجس_اوتوكونفيج_ورل_فروم_ريجيستري": "pypac.os_settings.autoconfig_url_from_registry",
    "بيباك_وس_سيتينجس_ملف_ورل_إلى_لوكال_مسار": "pypac.os_settings.file_url_to_local_path",
    "بيباك_وس_سيتينجس_نوت_داروين_خطأ": "pypac.os_settings.NotDarwinError",
    "بيباك_وس_سيتينجس_نوت_نوافذ_خطأ": "pypac.os_settings.NotWindowsError",
}

PYPAC_CONSTS = {
    "بيباك_ابي_ON_داروين": "pypac.api.ON_DARWIN",
    "بيباك_ابي_ON_نوافذ": "pypac.api.ON_WINDOWS",
    "بيباك_بارسير_فونكتيونس_ON_PY3": "pypac.parser_functions.ON_PY3",
    "بيباك_بارسير_فونكتيونس_يكس_ON_PY3": "pypac.parser_functions_ex.ON_PY3",
    "بيباك_ريسولفير_ON_PY3": "pypac.resolver.ON_PY3",
    "بيباك_وس_سيتينجس_ON_PY3": "pypac.os_settings.ON_PY3",
    "بيباك_وس_سيتينجس_ON_داروين": "pypac.os_settings.ON_DARWIN",
    "بيباك_وس_سيتينجس_ON_نوافذ": "pypac.os_settings.ON_WINDOWS",
}

IMPORT_MODULES = ['pypac', 'pypac.api', 'pypac.os_settings', 'pypac.parser', 'pypac.parser_functions', 'pypac.parser_functions_ex', 'pypac.resolver', 'pypac.wpad']
IMPORT_CHECK = r"(?<![\w.])(?:pypac)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPAC_HELP = [
    "# pypac - مكتبة pypac للغة APL",
]

_PYPAC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pypac_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPAC_CONSTS:
        return PYPAC_CONSTS[word]
    if word in PYPAC_FUNCS:
        return PYPAC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPAC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPAC_TOKEN.sub(_pypac_replace, text)
