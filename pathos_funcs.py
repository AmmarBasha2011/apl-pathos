"""مولّد تلقائياً — مكتبة pathos لـ APL.

مكتبة pathos للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pathos، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATHOS_FUNCS = {
    "باثوس_ب_طبّق_ب_طبّق": "pathos.pp_map.pp_map",
    "باثوس_ب_طبّق_بماب": "pathos.pp_map.ppmap",
    "باثوس_باراليل_إحصاءات": "pathos.parallel.stats",
    "باثوس_باراليل_باراليل_بول": "pathos.parallel.ParallelPool",
    "باثوس_باراليل_باراليل_بول_أغلق": "pathos.parallel.ParallelPool.close",
    "باثوس_باراليل_باراليل_بول_ابيب": "pathos.parallel.ParallelPool.apipe",
    "باثوس_باراليل_باراليل_بول_اربط": "pathos.parallel.ParallelPool.join",
    "باثوس_باراليل_باراليل_بول_اماب": "pathos.parallel.ParallelPool.amap",
    "باثوس_باراليل_باراليل_بول_امسح": "pathos.parallel.ParallelPool.clear",
    "باثوس_باراليل_باراليل_بول_بيب": "pathos.parallel.ParallelPool.pipe",
    "باثوس_باراليل_باراليل_بول_تيرمينات": "pathos.parallel.ParallelPool.terminate",
    "باثوس_باراليل_باراليل_بول_ريستارت": "pathos.parallel.ParallelPool.restart",
    "باثوس_باراليل_باراليل_بول_طبّق": "pathos.parallel.ParallelPool.map",
    "باثوس_باراليل_باراليل_بول_ويماب": "pathos.parallel.ParallelPool.uimap",
    "باثوس_باراليل_باراليل_بول_يماب": "pathos.parallel.ParallelPool.imap",
    "باثوس_بروفيل_إيقاف_بروفيلينج": "pathos.profile.stop_profiling",
    "باثوس_بروفيل_امسح_إحصاءات": "pathos.profile.clear_stats",
    "باثوس_بروفيل_بدء_بروفيلينج": "pathos.profile.start_profiling",
    "باثوس_بروفيل_بروسيس_يد": "pathos.profile.process_id",
    "باثوس_بروفيل_بروفيل": "pathos.profile.profile",
    "باثوس_بروفيل_بروفيليد": "pathos.profile.profiled",
    "باثوس_بروفيل_برينت_إحصاءات": "pathos.profile.print_stats",
    "باثوس_بروفيل_ثريد_يد": "pathos.profile.thread_id",
    "باثوس_بروفيل_جلب_إحصاءات": "pathos.profile.get_stats",
    "باثوس_بروفيل_ديسابل_بروفيلينج": "pathos.profile.disable_profiling",
    "باثوس_بروفيل_فرّغ_إحصاءات": "pathos.profile.dump_stats",
    "باثوس_بروفيل_نوت_بروفيليد": "pathos.profile.not_profiled",
    "باثوس_بروفيل_ينابل_بروفيلينج": "pathos.profile.enable_profiling",
    "باثوس_بورتبيكير_بورتنومبير": "pathos.portpicker.portnumber",
    "باثوس_بورتبيكير_راندومبورت": "pathos.portpicker.randomport",
    "باثوس_ثريدينج_ثريد_بول": "pathos.threading.ThreadPool",
    "باثوس_ثريدينج_ثريد_بول_أغلق": "pathos.threading.ThreadPool.close",
    "باثوس_ثريدينج_ثريد_بول_ابيب": "pathos.threading.ThreadPool.apipe",
    "باثوس_ثريدينج_ثريد_بول_اربط": "pathos.threading.ThreadPool.join",
    "باثوس_ثريدينج_ثريد_بول_اماب": "pathos.threading.ThreadPool.amap",
    "باثوس_ثريدينج_ثريد_بول_امسح": "pathos.threading.ThreadPool.clear",
    "باثوس_ثريدينج_ثريد_بول_بيب": "pathos.threading.ThreadPool.pipe",
    "باثوس_ثريدينج_ثريد_بول_تيرمينات": "pathos.threading.ThreadPool.terminate",
    "باثوس_ثريدينج_ثريد_بول_ريستارت": "pathos.threading.ThreadPool.restart",
    "باثوس_ثريدينج_ثريد_بول_طبّق": "pathos.threading.ThreadPool.map",
    "باثوس_ثريدينج_ثريد_بول_ويماب": "pathos.threading.ThreadPool.uimap",
    "باثوس_ثريدينج_ثريد_بول_يماب": "pathos.threading.ThreadPool.imap",
    "باثوس_سيتاتيون": "pathos.citation",
    "باثوس_سيرفير_سيرفير": "pathos.server.Server",
    "باثوس_سيرفير_سيرفير_سيرف": "pathos.server.Server.serve",
    "باثوس_سيرفير_سيرفير_سيليكتور": "pathos.server.Server.selector",
    "باثوس_سيرفير_سيرفير_عطّل": "pathos.server.Server.deactivate",
    "باثوس_سيرفير_سيرفير_فعّل": "pathos.server.Server.activate",
    "باثوس_سيريال_سيريال_بول": "pathos.serial.SerialPool",
    "باثوس_سيريال_سيريال_بول_أغلق": "pathos.serial.SerialPool.close",
    "باثوس_سيريال_سيريال_بول_اربط": "pathos.serial.SerialPool.join",
    "باثوس_سيريال_سيريال_بول_امسح": "pathos.serial.SerialPool.clear",
    "باثوس_سيريال_سيريال_بول_بيب": "pathos.serial.SerialPool.pipe",
    "باثوس_سيريال_سيريال_بول_تيرمينات": "pathos.serial.SerialPool.terminate",
    "باثوس_سيريال_سيريال_بول_ريستارت": "pathos.serial.SerialPool.restart",
    "باثوس_سيريال_سيريال_بول_طبّق": "pathos.serial.SerialPool.map",
    "باثوس_سيريال_سيريال_بول_يماب": "pathos.serial.SerialPool.imap",
    "باثوس_سيكور_تونيل_تونيل": "pathos.secure.tunnel.Tunnel",
    "باثوس_سيكور_تونيل_تونيل_استثناء": "pathos.secure.tunnel.TunnelException",
    "باثوس_سيكور_تونيل_تونيل_ديسكونيكت": "pathos.secure.tunnel.Tunnel.disconnect",
    "باثوس_سيكور_تونيل_تونيل_كونيكت": "pathos.secure.tunnel.Tunnel.connect",
    "باثوس_سيكور_كوبير_كوبير": "pathos.secure.copier.Copier",
    "باثوس_سيكور_كوبير_كوبير_إعداد": "pathos.secure.copier.Copier.config",
    "باثوس_سيكور_كوبير_ملف_نوت_فاوند": "pathos.secure.copier.FileNotFound",
    "باثوس_سيكور_كونيكتيون_بيب": "pathos.secure.connection.Pipe",
    "باثوس_سيكور_كونيكتيون_بيب_إعداد": "pathos.secure.connection.Pipe.config",
    "باثوس_سيليكتور_سيليكتور": "pathos.selector.Selector",
    "باثوس_سيليكتور_سيليكتور_نوتيفي_عند_استثناء": "pathos.selector.Selector.notifyOnException",
    "باثوس_سيليكتور_سيليكتور_نوتيفي_عند_اقرأ_ريدي": "pathos.selector.Selector.notifyOnReadReady",
    "باثوس_سيليكتور_سيليكتور_نوتيفي_عند_اكتب_ريدي": "pathos.selector.Selector.notifyOnWriteReady",
    "باثوس_سيليكتور_سيليكتور_نوتيفي_عند_ينتيروبت": "pathos.selector.Selector.notifyOnInterrupt",
    "باثوس_سيليكتور_سيليكتور_نوتيفي_وهين_يدل": "pathos.selector.Selector.notifyWhenIdle",
    "باثوس_سيليكتور_سيليكتور_واتش": "pathos.selector.Selector.watch",
    "باثوس_كسملربك_سيرفير_كسملربك_ريكويست_هاندلير": "pathos.xmlrpc.server.XMLRPCRequestHandler",
    "باثوس_كسملربك_سيرفير_كسملربك_ريكويست_هاندلير_دو_POST": "pathos.xmlrpc.server.XMLRPCRequestHandler.do_POST",
    "باثوس_كسملربك_سيرفير_كسملربك_ريكويست_هاندلير_سجل_ميساج": "pathos.xmlrpc.server.XMLRPCRequestHandler.log_message",
    "باثوس_كسملربك_سيرفير_كسملربك_سيرفير": "pathos.xmlrpc.server.XMLRPCServer",
    "باثوس_كسملربك_سيرفير_كسملربك_سيرفير_سيرف": "pathos.xmlrpc.server.XMLRPCServer.serve",
    "باثوس_كسملربك_سيرفير_كسملربك_سيرفير_فعّل": "pathos.xmlrpc.server.XMLRPCServer.activate",
    "باثوس_كور_انسخ": "pathos.core.copy",
    "باثوس_كور_جيتبيد": "pathos.core.getpid",
    "باثوس_كور_جيتبيد_2": "pathos.core.getppid",
    "باثوس_كور_جيتشيلد": "pathos.core.getchild",
    "باثوس_كور_راندومبورت": "pathos.core.randomport",
    "باثوس_كور_سيرف": "pathos.core.serve",
    "باثوس_كور_كونيكت": "pathos.core.connect",
    "باثوس_كور_كيل": "pathos.core.kill",
    "باثوس_كور_يكسيكوت": "pathos.core.execute",
    "باثوس_كونيكتيون_بيب": "pathos.connection.Pipe",
    "باثوس_كونيكتيون_بيب_إعداد": "pathos.connection.Pipe.config",
    "باثوس_كونيكتيون_بيب_استثناء": "pathos.connection.PipeException",
    "باثوس_كونيكتيون_بيب_بيد": "pathos.connection.Pipe.pid",
    "باثوس_كونيكتيون_بيب_ريسبونس": "pathos.connection.Pipe.response",
    "باثوس_كونيكتيون_بيب_كيل": "pathos.connection.Pipe.kill",
    "باثوس_كونيكتيون_بيب_لاونتش": "pathos.connection.Pipe.launch",
    "باثوس_لوجير": "pathos.logger",
    "باثوس_ليسينس": "pathos.license",
    "باثوس_مابس_اسماب": "pathos.maps.Asmap",
    "باثوس_مابس_اماب": "pathos.maps.Amap",
    "باثوس_مابس_سماب": "pathos.maps.Smap",
    "باثوس_مابس_طبّق": "pathos.maps.Map",
    "باثوس_مابس_طبّق_أغلق": "pathos.maps.Map.close",
    "باثوس_مابس_طبّق_اربط": "pathos.maps.Map.join",
    "باثوس_مابس_طبّق_امسح": "pathos.maps.Map.clear",
    "باثوس_مابس_ويماب": "pathos.maps.Uimap",
    "باثوس_مابس_يسماب": "pathos.maps.Ismap",
    "باثوس_مابس_يماب": "pathos.maps.Imap",
    "باثوس_مب_طبّق_مب_طبّق": "pathos.mp_map.mp_map",
    "باثوس_مجرد_لاونتشير_مجرد_بيب_كونيكتيون": "pathos.abstract_launcher.AbstractPipeConnection",
    "باثوس_مجرد_لاونتشير_مجرد_وركير_بول": "pathos.abstract_launcher.AbstractWorkerPool",
    "باثوس_مجرد_لاونتشير_مجرد_وركير_بول_ابيب": "pathos.abstract_launcher.AbstractWorkerPool.apipe",
    "باثوس_مجرد_لاونتشير_مجرد_وركير_بول_اماب": "pathos.abstract_launcher.AbstractWorkerPool.amap",
    "باثوس_مجرد_لاونتشير_مجرد_وركير_بول_امسح": "pathos.abstract_launcher.AbstractWorkerPool.clear",
    "باثوس_مجرد_لاونتشير_مجرد_وركير_بول_بيب": "pathos.abstract_launcher.AbstractWorkerPool.pipe",
    "باثوس_مجرد_لاونتشير_مجرد_وركير_بول_طبّق": "pathos.abstract_launcher.AbstractWorkerPool.map",
    "باثوس_مجرد_لاونتشير_مجرد_وركير_بول_ويماب": "pathos.abstract_launcher.AbstractWorkerPool.uimap",
    "باثوس_مجرد_لاونتشير_مجرد_وركير_بول_يماب": "pathos.abstract_launcher.AbstractWorkerPool.imap",
    "باثوس_مولتيبروسيسينج_بروسيس_بول": "pathos.multiprocessing.ProcessPool",
    "باثوس_مولتيبروسيسينج_بروسيس_بول_أغلق": "pathos.multiprocessing.ProcessPool.close",
    "باثوس_مولتيبروسيسينج_بروسيس_بول_ابيب": "pathos.multiprocessing.ProcessPool.apipe",
    "باثوس_مولتيبروسيسينج_بروسيس_بول_اربط": "pathos.multiprocessing.ProcessPool.join",
    "باثوس_مولتيبروسيسينج_بروسيس_بول_اماب": "pathos.multiprocessing.ProcessPool.amap",
    "باثوس_مولتيبروسيسينج_بروسيس_بول_امسح": "pathos.multiprocessing.ProcessPool.clear",
    "باثوس_مولتيبروسيسينج_بروسيس_بول_بيب": "pathos.multiprocessing.ProcessPool.pipe",
    "باثوس_مولتيبروسيسينج_بروسيس_بول_تيرمينات": "pathos.multiprocessing.ProcessPool.terminate",
    "باثوس_مولتيبروسيسينج_بروسيس_بول_ريستارت": "pathos.multiprocessing.ProcessPool.restart",
    "باثوس_مولتيبروسيسينج_بروسيس_بول_طبّق": "pathos.multiprocessing.ProcessPool.map",
    "باثوس_مولتيبروسيسينج_بروسيس_بول_ويماب": "pathos.multiprocessing.ProcessPool.uimap",
    "باثوس_مولتيبروسيسينج_بروسيس_بول_يماب": "pathos.multiprocessing.ProcessPool.imap",
    "باثوس_هوستس_جلب_بروفيل": "pathos.hosts.get_profile",
    "باثوس_هوستس_جلب_بروفيليس": "pathos.hosts.get_profiles",
    "باثوس_هوستس_ريجيستير": "pathos.hosts.register",
    "باثوس_هوستس_ريجيستير_بروفيليس": "pathos.hosts.register_profiles",
    "باثوس_هيلبيرس_ب_هيلبير_ابلي_نتيجة": "pathos.helpers.pp_helper.ApplyResult",
    "باثوس_هيلبيرس_ب_هيلبير_ابلي_نتيجة_انتظار": "pathos.helpers.pp_helper.ApplyResult.wait",
    "باثوس_هيلبيرس_ب_هيلبير_ابلي_نتيجة_جلب": "pathos.helpers.pp_helper.ApplyResult.get",
    "باثوس_هيلبيرس_ب_هيلبير_ابلي_نتيجة_ريدي": "pathos.helpers.pp_helper.ApplyResult.ready",
    "باثوس_هيلبيرس_ب_هيلبير_ابلي_نتيجة_سوكسيسفول": "pathos.helpers.pp_helper.ApplyResult.successful",
    "باثوس_هيلبيرس_ب_هيلبير_ابلي_نتيجة_فيناليز": "pathos.helpers.pp_helper.ApplyResult.finalize",
    "باثوس_هيلبيرس_ب_هيلبير_طبّق_نتيجة": "pathos.helpers.pp_helper.MapResult",
    "باثوس_هيلبيرس_ب_هيلبير_طبّق_نتيجة_انتظار": "pathos.helpers.pp_helper.MapResult.wait",
    "باثوس_هيلبيرس_ب_هيلبير_طبّق_نتيجة_جلب": "pathos.helpers.pp_helper.MapResult.get",
    "باثوس_هيلبيرس_ب_هيلبير_طبّق_نتيجة_ريدي": "pathos.helpers.pp_helper.MapResult.ready",
    "باثوس_هيلبيرس_ب_هيلبير_طبّق_نتيجة_سوكسيسفول": "pathos.helpers.pp_helper.MapResult.successful",
    "باثوس_هيلبيرس_ب_هيلبير_طبّق_نتيجة_فيناليز": "pathos.helpers.pp_helper.MapResult.finalize",
    "باثوس_هيلبيرس_ب_هيلبير_طبّق_نتيجة_كويوي": "pathos.helpers.pp_helper.MapResult.queue",
    "باثوس_هيلبيرس_مب_هيلبير_ستارارجس": "pathos.helpers.mp_helper.starargs",
    "باثوس_هيلبيرس_مب_هيلبير_عشوائي_حالة": "pathos.helpers.mp_helper.random_state",
    "باثوس_هيلبيرس_مب_هيلبير_عشوائي_سيد": "pathos.helpers.mp_helper.random_seed",
    "باثوس_وتيل_برينت_يكسك_معلومات": "pathos.util.print_exc_info",
    "باثوس_وتيل_سباون": "pathos.util.spawn",
    "باثوس_وتيل_سباون_2": "pathos.util.spawn2",
}

PATHOS_CONSTS = {
    "باثوس_سيكور_تونيل_تونيل_ماكسبورت": "pathos.secure.tunnel.Tunnel.MAXPORT",
    "باثوس_سيكور_تونيل_تونيل_مينبورت": "pathos.secure.tunnel.Tunnel.MINPORT",
}

IMPORT_MODULES = ['pathos', 'pathos.abstract_launcher', 'pathos.connection', 'pathos.core', 'pathos.helpers.mp_helper', 'pathos.helpers.pp_helper', 'pathos.hosts', 'pathos.maps', 'pathos.mp_map', 'pathos.multiprocessing', 'pathos.parallel', 'pathos.portpicker', 'pathos.pp_map', 'pathos.profile', 'pathos.secure.connection', 'pathos.secure.copier', 'pathos.secure.tunnel', 'pathos.selector', 'pathos.serial', 'pathos.server', 'pathos.threading', 'pathos.util', 'pathos.xmlrpc.server']
IMPORT_CHECK = r"(?<![\w.])(?:pathos)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATHOS_HELP = [
    "# pathos - مكتبة pathos للغة APL",
]

_PATHOS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pathos_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATHOS_CONSTS:
        return PATHOS_CONSTS[word]
    if word in PATHOS_FUNCS:
        return PATHOS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATHOS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATHOS_TOKEN.sub(_pathos_replace, text)
