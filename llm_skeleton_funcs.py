"""مولّد تلقائياً — مكتبة llm_skeleton لـ APL.

مكتبة llm_skeleton للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llm_skeleton، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLM_SKELETON_FUNCS = {
    "لم_سكيليتون_بروب_بروب_موديل": "llm_skeleton.probe.probe_model",
    "لم_سكيليتون_بروب_لير_بروفيل": "llm_skeleton.probe.LayerProfile",
    "لم_سكيليتون_بروب_موديل_بروفيل": "llm_skeleton.probe.ModelProfile",
    "لم_سكيليتون_بروب_موديل_بروفيل_سوماري": "llm_skeleton.probe.ModelProfile.summary",
    "لم_سكيليتون_بروب_ناتيف_دتيب": "llm_skeleton.probe.NativeDtype",
    "لم_سكيليتون_بلان_بلان_لودينج": "llm_skeleton.plan.plan_loading",
    "لم_سكيليتون_بلان_كوانتيزاتيون_ميثود": "llm_skeleton.plan.QuantizationMethod",
    "لم_سكيليتون_بلان_لودينج_بلان": "llm_skeleton.plan.LoadingPlan",
    "لم_سكيليتون_بلان_لودينج_بلان_جلب_حمّل_كوارجس": "llm_skeleton.plan.LoadingPlan.get_load_kwargs",
    "لم_سكيليتون_بلان_لودينج_بلان_سوماري": "llm_skeleton.plan.LoadingPlan.summary",
    "لم_سكيليتون_بلان_لودينج_ستراتيجي": "llm_skeleton.plan.LoadingStrategy",
    "لم_سكيليتون_بين_باكينج_GPU_الوكاتيون": "llm_skeleton.bin_packing.GPUAllocation",
    "لم_سكيليتون_بين_باكينج_GPU_الوكاتيون_بلاك": "llm_skeleton.bin_packing.GPUAllocation.place",
    "لم_سكيليتون_بين_باكينج_GPU_الوكاتيون_كان_فيت": "llm_skeleton.bin_packing.GPUAllocation.can_fit",
    "لم_سكيليتون_بين_باكينج_باك_ليرس": "llm_skeleton.bin_packing.pack_layers",
    "لم_سكيليتون_بين_باكينج_باك_ليرس_كوانتيزيد": "llm_skeleton.bin_packing.pack_layers_quantized",
    "لم_سكيليتون_بين_باكينج_بلاسيمينت_نتيجة": "llm_skeleton.bin_packing.PlacementResult",
    "لم_سكيليتون_بين_باكينج_بلاسيمينت_نتيجة_سوماري": "llm_skeleton.bin_packing.PlacementResult.summary",
    "لم_سكيليتون_حمّل_يكسيكوت_بلان": "llm_skeleton.load.execute_plan",
    "لم_سكيليتون_كومباتيبيليتي_تشيك_كومباتيبيليتي": "llm_skeleton.compatibility.check_compatibility",
    "لم_سكيليتون_كومباتيبيليتي_كومباتيبيليتي_ريبورت": "llm_skeleton.compatibility.CompatibilityReport",
    "لم_سكيليتون_كومباتيبيليتي_كومباتيبيليتي_ريبورت_سوماري": "llm_skeleton.compatibility.CompatibilityReport.summary",
    "لم_سكيليتون_كومباتيبيليتي_كومباتيبيليتي_يسوي": "llm_skeleton.compatibility.CompatibilityIssue",
    "لم_سكيليتون_هاردوار_GPU_معلومات": "llm_skeleton.hardware.GPUInfo",
    "لم_سكيليتون_هاردوار_ديتيكت_جبوس": "llm_skeleton.hardware.detect_gpus",
    "لم_سكيليتون_هاردوار_هاردوار_بروفيل": "llm_skeleton.hardware.HardwareProfile",
    "لم_سكيليتون_هاردوار_هاردوار_بروفيل_جبو_سوبسيت": "llm_skeleton.hardware.HardwareProfile.gpu_subset",
    "لم_سكيليتون_هاردوار_هاردوار_بروفيل_سوبسيت_فرام_جب": "llm_skeleton.hardware.HardwareProfile.subset_vram_gb",
    "لم_سكيليتون_ورتشيستراتور_دوال_موديل_بلان": "llm_skeleton.orchestrator.DualModelPlan",
    "لم_سكيليتون_ورتشيستراتور_دوال_موديل_بلان_سوماري": "llm_skeleton.orchestrator.DualModelPlan.summary",
    "لم_سكيليتون_ورتشيستراتور_دوال_موديل_ورتشيستراتور": "llm_skeleton.orchestrator.DualModelOrchestrator",
    "لم_سكيليتون_ورتشيستراتور_دوال_موديل_ورتشيستراتور_بروب": "llm_skeleton.orchestrator.DualModelOrchestrator.probe",
    "لم_سكيليتون_ورتشيستراتور_دوال_موديل_ورتشيستراتور_بلان": "llm_skeleton.orchestrator.DualModelOrchestrator.plan",
    "لم_سكيليتون_ورتشيستراتور_دوال_موديل_ورتشيستراتور_حمّل_بوث": "llm_skeleton.orchestrator.DualModelOrchestrator.load_both",
    "لم_سكيليتون_ورتشيستراتور_دوال_موديل_ورتشيستراتور_حمّل_تارجيت_فقط": "llm_skeleton.orchestrator.DualModelOrchestrator.load_target_only",
}

LLM_SKELETON_CONSTS = {
}

IMPORT_MODULES = ['llm_skeleton', 'llm_skeleton.bin_packing', 'llm_skeleton.compatibility', 'llm_skeleton.hardware', 'llm_skeleton.load', 'llm_skeleton.orchestrator', 'llm_skeleton.plan', 'llm_skeleton.probe']
IMPORT_CHECK = r"(?<![\w.])(?:llm_skeleton)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLM_SKELETON_HELP = [
    "# llm_skeleton - مكتبة llm_skeleton للغة APL",
]

_LLM_SKELETON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llm_skeleton_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLM_SKELETON_CONSTS:
        return LLM_SKELETON_CONSTS[word]
    if word in LLM_SKELETON_FUNCS:
        return LLM_SKELETON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLM_SKELETON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLM_SKELETON_TOKEN.sub(_llm_skeleton_replace, text)
