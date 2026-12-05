"""مولّد تلقائياً — مكتبة html2image لـ APL.

مكتبة html2image للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية html2image، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTML2IMAGE_FUNCS = {
    "هتمل_2_يماج_بروسيرس_بروسير_CDP_بروسير": "html2image.browsers.browser.CDPBrowser",
    "هتمل_2_يماج_بروسيرس_بروسير_بروسير": "html2image.browsers.browser.Browser",
    "هتمل_2_يماج_بروسيرس_بروسير_بروسير_سكرينشوت": "html2image.browsers.browser.Browser.screenshot",
    "هتمل_2_يماج_بروسيرس_تشروم_تشروم_هيدليس": "html2image.browsers.chrome.ChromeHeadless",
    "هتمل_2_يماج_بروسيرس_تشروم_كدب_تشروم_CDP": "html2image.browsers.chrome_cdp.ChromeCDP",
    "هتمل_2_يماج_بروسيرس_تشروم_كدب_تشروم_CDP_برينت_بدف": "html2image.browsers.chrome_cdp.ChromeCDP.print_pdf",
    "هتمل_2_يماج_بروسيرس_تشروم_كدب_تشروم_CDP_جلب_باج_ينفوس": "html2image.browsers.chrome_cdp.ChromeCDP.get_page_infos",
    "هتمل_2_يماج_بروسيرس_تشروم_كدب_تشروم_CDP_سكرينشوت": "html2image.browsers.chrome_cdp.ChromeCDP.screenshot",
    "هتمل_2_يماج_بروسيرس_تشروم_كدب_تشروم_CDP_كدب_سيند": "html2image.browsers.chrome_cdp.ChromeCDP.cdp_send",
    "هتمل_2_يماج_بروسيرس_تشروميوم_تشروميوم_هيدليس": "html2image.browsers.chromium.ChromiumHeadless",
    "هتمل_2_يماج_بروسيرس_تشروميوم_تشروميوم_هيدليس_سكرينشوت": "html2image.browsers.chromium.ChromiumHeadless.screenshot",
    "هتمل_2_يماج_بروسيرس_سيرتش_وتيلس_جد_أول_ديفينيد_ينف_فار": "html2image.browsers.search_utils.find_first_defined_env_var",
    "هتمل_2_يماج_بروسيرس_سيرتش_وتيلس_جد_تشروم": "html2image.browsers.search_utils.find_chrome",
    "هتمل_2_يماج_بروسيرس_سيرتش_وتيلس_جد_فيريفوكس": "html2image.browsers.search_utils.find_firefox",
    "هتمل_2_يماج_بروسيرس_سيرتش_وتيلس_جلب_كوماند_وريجين": "html2image.browsers.search_utils.get_command_origin",
    "هتمل_2_يماج_بروسيرس_فيريفوكس_فيريفوكس_هيدليس": "html2image.browsers.firefox.FirefoxHeadless",
    "هتمل_2_يماج_بروسيرس_فيريفوكس_فيريفوكس_هيدليس_ريندير": "html2image.browsers.firefox.FirefoxHeadless.render",
    "هتمل_2_يماج_بروسيرس_فيريفوكس_كدب_فيريفوكس_CDP": "html2image.browsers.firefox_cdp.FirefoxCDP",
    "هتمل_2_يماج_بروسيرس_فيريفوكس_كدب_فيريفوكس_CDP_سكرينشوت": "html2image.browsers.firefox_cdp.FirefoxCDP.screenshot",
    "هتمل_2_يماج_بروسيرس_فيريفوكس_كدب_فيريفوكس_CDP_كدب_سيند": "html2image.browsers.firefox_cdp.FirefoxCDP.cdp_send",
    "هتمل_2_يماج_بروسيرس_يدج_يدج_هيدليس": "html2image.browsers.edge.EdgeHeadless",
    "هتمل_2_يماج_كلي_حجم_نوع": "html2image.cli.size_type",
    "هتمل_2_يماج_كلي_مين": "html2image.cli.main",
    "هتمل_2_يماج_هتمل_2_يماج_هتمل_2_يماج": "html2image.html2image.Html2Image",
    "هتمل_2_يماج_هتمل_2_يماج_هتمل_2_يماج_حمّل_ملف": "html2image.html2image.Html2Image.load_file",
    "هتمل_2_يماج_هتمل_2_يماج_هتمل_2_يماج_حمّل_نص": "html2image.html2image.Html2Image.load_str",
    "هتمل_2_يماج_هتمل_2_يماج_هتمل_2_يماج_سكرينشوت": "html2image.html2image.Html2Image.screenshot",
    "هتمل_2_يماج_هتمل_2_يماج_هتمل_2_يماج_سكرينشوت_لوديد_ملف": "html2image.html2image.Html2Image.screenshot_loaded_file",
    "هتمل_2_يماج_هتمل_2_يماج_هتمل_2_يماج_سكرينشوت_ورل": "html2image.html2image.Html2Image.screenshot_url",
}

HTML2IMAGE_CONSTS = {
    "هتمل_2_يماج_بروسيرس_تشروم_ENV_VAR_لوكوب_توجل": "html2image.browsers.chrome.ENV_VAR_LOOKUP_TOGGLE",
    "هتمل_2_يماج_بروسيرس_سيرتش_وتيلس_ENV_VAR_لوكوب_توجل": "html2image.browsers.search_utils.ENV_VAR_LOOKUP_TOGGLE",
    "هتمل_2_يماج_بروسيرس_يدج_ENV_VAR_لوكوب_توجل": "html2image.browsers.edge.ENV_VAR_LOOKUP_TOGGLE",
}

IMPORT_MODULES = ['html2image', 'html2image.browsers.browser', 'html2image.browsers.chrome', 'html2image.browsers.chrome_cdp', 'html2image.browsers.chromium', 'html2image.browsers.edge', 'html2image.browsers.firefox', 'html2image.browsers.firefox_cdp', 'html2image.browsers.search_utils', 'html2image.cli', 'html2image.html2image']
IMPORT_CHECK = r"(?<![\w.])(?:html2image)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTML2IMAGE_HELP = [
    "# html2image - مكتبة html2image للغة APL",
]

_HTML2IMAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _html2image_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTML2IMAGE_CONSTS:
        return HTML2IMAGE_CONSTS[word]
    if word in HTML2IMAGE_FUNCS:
        return HTML2IMAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTML2IMAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTML2IMAGE_TOKEN.sub(_html2image_replace, text)
