"""مولّد تلقائياً — مكتبة gpustat لـ APL.

مكتبة gpustat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gpustat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GPUSTAT_FUNCS = {
    "جبوستات_تيست_جبوستات_احذف_انسي_كوديس": "gpustat.test_gpustat.remove_ansi_codes",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة": "gpustat.test_gpustat.TestGPUStat",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيردون_ميثود": "gpustat.test_gpustat.TestGPUStat.teardown_method",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_اتريبوتيس_اند_عناصر": "gpustat.test_gpustat.TestGPUStat.test_attributes_and_items",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_ارجس_كوماندلين": "gpustat.test_gpustat.TestGPUStat.test_args_commandline",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_ارجس_كوماندلين_شوبتيونس": "gpustat.test_gpustat.TestGPUStat.test_args_commandline_showoptions",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_ارجس_كوماندلين_ويدث": "gpustat.test_gpustat.TestGPUStat.test_args_commandline_width",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_جديد_كويري_موكيد_باسيك": "gpustat.test_gpustat.TestGPUStat.test_new_query_mocked_basic",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_جديد_كويري_موكيد_فيلينج_واحد_جبو": "gpustat.test_gpustat.TestGPUStat.test_new_query_mocked_failing_one_gpu",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_جديد_كويري_موكيد_نونيكسيستينت_بيد": "gpustat.test_gpustat.TestGPUStat.test_new_query_mocked_nonexistent_pid",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_جسون_موكيد": "gpustat.test_gpustat.TestGPUStat.test_json_mocked",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_مين": "gpustat.test_gpustat.TestGPUStat.test_main",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_نو_TERM": "gpustat.test_gpustat.TestGPUStat.test_no_TERM",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_سيتوب_ميثود": "gpustat.test_gpustat.TestGPUStat.setup_method",
    "جبوستات_تيست_جبوستات_تيست_GPU_حالة_كابتور_اوتبوت": "gpustat.test_gpustat.TestGPUStat.capture_output",
    "جبوستات_تيست_جبوستات_نفيديا_دريفير_موك": "gpustat.test_gpustat.NvidiaDriverMock",
    "جبوستات_تيست_جبوستات_نفيديا_دريفير_موك_موك_بروسيسيس": "gpustat.test_gpustat.NvidiaDriverMock.mock_processes",
    "جبوستات_تيست_جبوستات_نفيديا_دريفير_موك_موك_ميمورينفو": "gpustat.test_gpustat.NvidiaDriverMock.mock_memoryinfo",
    "جبوستات_كلي_برينت_جبوستات": "gpustat.cli.print_gpustat",
    "جبوستات_كلي_جلب_كومبليت_فور_واحد_ور_زيرو": "gpustat.cli.get_complete_for_one_or_zero",
    "جبوستات_كلي_زش_تشويسيس_إلى_كومبليت": "gpustat.cli.zsh_choices_to_complete",
    "جبوستات_كلي_لوب_جبوستات": "gpustat.cli.loop_gpustat",
    "جبوستات_كلي_مين": "gpustat.cli.main",
    "جبوستات_كور_GPU_حالة": "gpustat.core.GPUStat",
    "جبوستات_كور_GPU_حالة_برينت_إلى": "gpustat.core.GPUStat.print_to",
    "جبوستات_كور_GPU_حالة_جسونيفي": "gpustat.core.GPUStat.jsonify",
    "جبوستات_كور_GPU_حالة_كوليكتيون": "gpustat.core.GPUStatCollection",
    "جبوستات_كور_GPU_حالة_كوليكتيون_برينت_جسون": "gpustat.core.GPUStatCollection.print_json",
    "جبوستات_كور_GPU_حالة_كوليكتيون_برينت_فورماتيد": "gpustat.core.GPUStatCollection.print_formatted",
    "جبوستات_كور_GPU_حالة_كوليكتيون_جديد_كويري": "gpustat.core.GPUStatCollection.new_query",
    "جبوستات_كور_GPU_حالة_كوليكتيون_جسونيفي": "gpustat.core.GPUStatCollection.jsonify",
    "جبوستات_كور_GPU_حالة_كوليكتيون_كلين_بروسيسيس": "gpustat.core.GPUStatCollection.clean_processes",
    "جبوستات_كور_GPU_حالة_مفاتيح": "gpustat.core.GPUStat.keys",
    "جبوستات_كور_جبو_عدد": "gpustat.core.gpu_count",
    "جبوستات_كور_جديد_كويري": "gpustat.core.new_query",
    "جبوستات_كور_هل_افيلابل": "gpustat.core.is_available",
    "جبوستات_كور_ينفاليد_GPU": "gpustat.core.InvalidGPU",
    "جبوستات_نفمل_بينفمل_مونكيباتش": "gpustat.nvml.pynvml_monkeypatch",
    "جبوستات_نفمل_بينفمل_مونكيباتش_نفمل_ديفيك_جلب_ميموري_معلومات": "gpustat.nvml.pynvml_monkeypatch.nvmlDeviceGetMemoryInfo",
    "جبوستات_نفمل_بينفمل_مونكيباتش_وريجينال_نفمل_جلب_فونكتيون_بوينتير": "gpustat.nvml.pynvml_monkeypatch.original_nvmlGetFunctionPointer",
    "جبوستات_نفمل_بينفمل_مونكيباتش_وريجينال_نفمل_ديفيك_جلب_ميموري_معلومات": "gpustat.nvml.pynvml_monkeypatch.original_nvmlDeviceGetMemoryInfo",
    "جبوستات_وتيل_بايتات_2_هومان": "gpustat.util.bytes2human",
    "جبوستات_وتيل_بريتيفي_كوماندلين": "gpustat.util.prettify_commandline",
    "جبوستات_وتيل_تيست_تيست_سافيكال": "gpustat.util_test.test_safecall",
    "جبوستات_وتيل_ديبوج_هيلبير": "gpustat.util.DebugHelper",
    "جبوستات_وتيل_ديبوج_هيلبير_أضف_استثناء": "gpustat.util.DebugHelper.add_exception",
    "جبوستات_وتيل_ديبوج_هيلبير_ريبورت_سوماري": "gpustat.util.DebugHelper.report_summary",
    "جبوستات_وتيل_سافيكال": "gpustat.util.safecall",
    "جبوستات_وتيل_شورتين_يسار": "gpustat.util.shorten_left",
}

GPUSTAT_CONSTS = {
    "جبوستات_تيست_جبوستات_MB": "gpustat.test_gpustat.MB",
    "جبوستات_تيست_جبوستات_MOCK_يكسبيكتيد_اوتبوت_FULL": "gpustat.test_gpustat.MOCK_EXPECTED_OUTPUT_FULL",
    "جبوستات_تيست_جبوستات_MOCK_يكسبيكتيد_اوتبوت_FULL_بروسيس": "gpustat.test_gpustat.MOCK_EXPECTED_OUTPUT_FULL_PROCESS",
    "جبوستات_تيست_جبوستات_MOCK_يكسبيكتيد_اوتبوت_NO_بروسيسيس": "gpustat.test_gpustat.MOCK_EXPECTED_OUTPUT_NO_PROCESSES",
    "جبوستات_تيست_جبوستات_MOCK_يكسبيكتيد_اوتبوت_افتراضي": "gpustat.test_gpustat.MOCK_EXPECTED_OUTPUT_DEFAULT",
    "جبوستات_كور_IS_نوافذ": "gpustat.core.IS_WINDOWS",
    "جبوستات_كور_MB": "gpustat.core.MB",
    "جبوستات_كور_NOT_سوبورتيد": "gpustat.core.NOT_SUPPORTED",
    "جبوستات_كور_افتراضي_جبونام_WIDTH": "gpustat.core.DEFAULT_GPUNAME_WIDTH",
    "جبوستات_نفمل_ALLOW_ليجاسي_بينفمل": "gpustat.nvml.ALLOW_LEGACY_PYNVML",
}

IMPORT_MODULES = ['gpustat', 'gpustat.cli', 'gpustat.core', 'gpustat.nvml', 'gpustat.test_gpustat', 'gpustat.util', 'gpustat.util_test']
IMPORT_CHECK = r"(?<![\w.])(?:gpustat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GPUSTAT_HELP = [
    "# gpustat - مكتبة gpustat للغة APL",
]

_GPUSTAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gpustat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GPUSTAT_CONSTS:
        return GPUSTAT_CONSTS[word]
    if word in GPUSTAT_FUNCS:
        return GPUSTAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GPUSTAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GPUSTAT_TOKEN.sub(_gpustat_replace, text)
