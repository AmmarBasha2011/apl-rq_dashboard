"""مولّد تلقائياً — مكتبة rq_dashboard لـ APL.

مكتبة rq_dashboard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rq_dashboard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RQ_DASHBOARD_FUNCS = {
    "رق_داشبورد_اب_إنشاء_اب": "rq_dashboard.app.create_app",
    "رق_داشبورد_كلي_أضف_باسيك_اوث": "rq_dashboard.cli.add_basic_auth",
    "رق_داشبورد_كلي_ماك_فلاسك_اب": "rq_dashboard.cli.make_flask_app",
    "رق_داشبورد_كلي_مين": "rq_dashboard.cli.main",
    "رق_داشبورد_ليجاسي_إعداد_وبجراد_إعداد": "rq_dashboard.legacy_config.upgrade_config",
    "رق_داشبورد_ويب_إعداد": "rq_dashboard.web.Config",
    "رق_داشبورد_ويب_احذف_جوب_عرض": "rq_dashboard.web.delete_job_view",
    "رق_داشبورد_ويب_احذف_لاشيء_قيم": "rq_dashboard.web.remove_none_values",
    "رق_داشبورد_ويب_باجيناتيون_نافذة": "rq_dashboard.web.pagination_window",
    "رق_داشبورد_ويب_بوش_رق_كونيكتيون": "rq_dashboard.web.push_rq_connection",
    "رق_داشبورد_ويب_تشيك_احذف_ينابل": "rq_dashboard.web.check_delete_enable",
    "رق_داشبورد_ويب_جسونيفي": "rq_dashboard.web.jsonify",
    "رق_داشبورد_ويب_جلب_كويوي_ريجيستري_جوبس_عدد": "rq_dashboard.web.get_queue_registry_jobs_count",
    "رق_داشبورد_ويب_جوب_عرض": "rq_dashboard.web.job_view",
    "رق_داشبورد_ويب_جوب_معلومات": "rq_dashboard.web.job_info",
    "رق_داشبورد_ويب_جوبس_وفيرفيو": "rq_dashboard.web.jobs_overview",
    "رق_داشبورد_ويب_ريكويوي_جوب_عرض": "rq_dashboard.web.requeue_job_view",
    "رق_داشبورد_ويب_ريكويوي_كل": "rq_dashboard.web.requeue_all",
    "رق_داشبورد_ويب_سيتوب_رق_كونيكتيون": "rq_dashboard.web.setup_rq_connection",
    "رق_داشبورد_ويب_سيرياليز_تاريخ": "rq_dashboard.web.serialize_date",
    "رق_داشبورد_ويب_سيرياليز_جوب": "rq_dashboard.web.serialize_job",
    "رق_داشبورد_ويب_سيرياليز_كورينت_جوب": "rq_dashboard.web.serialize_current_job",
    "رق_داشبورد_ويب_سيرياليز_كويويس": "rq_dashboard.web.serialize_queues",
    "رق_داشبورد_ويب_فافيكون": "rq_dashboard.web.favicon",
    "رق_داشبورد_ويب_فورمات_جوب_ديسكريبتيون": "rq_dashboard.web.format_job_description",
    "رق_داشبورد_ويب_قائمة_جوبس": "rq_dashboard.web.list_jobs",
    "رق_داشبورد_ويب_قائمة_كويويس": "rq_dashboard.web.list_queues",
    "رق_داشبورد_ويب_قائمة_وركيرس": "rq_dashboard.web.list_workers",
    "رق_داشبورد_ويب_كومباكت_كويوي": "rq_dashboard.web.compact_queue",
    "رق_داشبورد_ويب_كويويس_وفيرفيو": "rq_dashboard.web.queues_overview",
    "رق_داشبورد_ويب_وركيرس_وفيرفيو": "rq_dashboard.web.workers_overview",
    "رق_داشبورد_ويب_يسكاب_فورمات_ينستانك_قائمة": "rq_dashboard.web.escape_format_instance_list",
    "رق_داشبورد_ويب_يمبتي_كويوي": "rq_dashboard.web.empty_queue",
    "رق_داشبورد_ويب_ينجيكت_ينتيرفال": "rq_dashboard.web.inject_interval",
}

RQ_DASHBOARD_CONSTS = {
    "رق_داشبورد_افتراضي_سيتينجس_DEBUG": "rq_dashboard.default_settings.DEBUG",
    "رق_داشبورد_فيرسيون_فيرسيون": "rq_dashboard.version.VERSION",
    "رق_داشبورد_كلي_فيرسيون": "rq_dashboard.cli.VERSION",
}

IMPORT_MODULES = ['rq_dashboard', 'rq_dashboard.app', 'rq_dashboard.cli', 'rq_dashboard.default_settings', 'rq_dashboard.legacy_config', 'rq_dashboard.version', 'rq_dashboard.web']
IMPORT_CHECK = r"(?<![\w.])(?:rq_dashboard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RQ_DASHBOARD_HELP = [
    "# rq_dashboard - مكتبة rq_dashboard للغة APL",
]

_RQ_DASHBOARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rq_dashboard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RQ_DASHBOARD_CONSTS:
        return RQ_DASHBOARD_CONSTS[word]
    if word in RQ_DASHBOARD_FUNCS:
        return RQ_DASHBOARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RQ_DASHBOARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RQ_DASHBOARD_TOKEN.sub(_rq_dashboard_replace, text)
