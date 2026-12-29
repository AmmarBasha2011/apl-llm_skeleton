Last updated: 2026-12-08

# مكتبة llm_skeleton للغة APL

مكتبة llm_skeleton للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `llm_skeleton`.

## التثبيت

```
عمار مكتبة تحميل llm_skeleton
```

أو من داخل مشروعك:

```apl
استورد llm_skeleton
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `llm_skeleton`، فلازم تكون متسطبة:

```
pip install llm-skeleton
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 35، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لم_سكيليتون_بروب_بروب_موديل` | `llm_skeleton.probe.probe_model` | دالة |
| `لم_سكيليتون_بروب_لير_بروفيل` | `llm_skeleton.probe.LayerProfile` | دالة |
| `لم_سكيليتون_بروب_موديل_بروفيل` | `llm_skeleton.probe.ModelProfile` | دالة |
| `لم_سكيليتون_بروب_موديل_بروفيل_سوماري` | `llm_skeleton.probe.ModelProfile.summary` | دالة |
| `لم_سكيليتون_بروب_ناتيف_دتيب` | `llm_skeleton.probe.NativeDtype` | دالة |
| `لم_سكيليتون_بلان_بلان_لودينج` | `llm_skeleton.plan.plan_loading` | دالة |
| `لم_سكيليتون_بلان_كوانتيزاتيون_ميثود` | `llm_skeleton.plan.QuantizationMethod` | دالة |
| `لم_سكيليتون_بلان_لودينج_بلان` | `llm_skeleton.plan.LoadingPlan` | دالة |
| `لم_سكيليتون_بلان_لودينج_بلان_جلب_حمّل_كوارجس` | `llm_skeleton.plan.LoadingPlan.get_load_kwargs` | دالة |
| `لم_سكيليتون_بلان_لودينج_بلان_سوماري` | `llm_skeleton.plan.LoadingPlan.summary` | دالة |
| `لم_سكيليتون_بلان_لودينج_ستراتيجي` | `llm_skeleton.plan.LoadingStrategy` | دالة |
| `لم_سكيليتون_بين_باكينج_GPU_الوكاتيون` | `llm_skeleton.bin_packing.GPUAllocation` | دالة |
| `لم_سكيليتون_بين_باكينج_GPU_الوكاتيون_بلاك` | `llm_skeleton.bin_packing.GPUAllocation.place` | دالة |
| `لم_سكيليتون_بين_باكينج_GPU_الوكاتيون_كان_فيت` | `llm_skeleton.bin_packing.GPUAllocation.can_fit` | دالة |
| `لم_سكيليتون_بين_باكينج_باك_ليرس` | `llm_skeleton.bin_packing.pack_layers` | دالة |
| `لم_سكيليتون_بين_باكينج_باك_ليرس_كوانتيزيد` | `llm_skeleton.bin_packing.pack_layers_quantized` | دالة |
| `لم_سكيليتون_بين_باكينج_بلاسيمينت_نتيجة` | `llm_skeleton.bin_packing.PlacementResult` | دالة |
| `لم_سكيليتون_بين_باكينج_بلاسيمينت_نتيجة_سوماري` | `llm_skeleton.bin_packing.PlacementResult.summary` | دالة |
| `لم_سكيليتون_حمّل_يكسيكوت_بلان` | `llm_skeleton.load.execute_plan` | دالة |
| `لم_سكيليتون_كومباتيبيليتي_تشيك_كومباتيبيليتي` | `llm_skeleton.compatibility.check_compatibility` | دالة |
| `لم_سكيليتون_كومباتيبيليتي_كومباتيبيليتي_ريبورت` | `llm_skeleton.compatibility.CompatibilityReport` | دالة |
| `لم_سكيليتون_كومباتيبيليتي_كومباتيبيليتي_ريبورت_سوماري` | `llm_skeleton.compatibility.CompatibilityReport.summary` | دالة |
| `لم_سكيليتون_كومباتيبيليتي_كومباتيبيليتي_يسوي` | `llm_skeleton.compatibility.CompatibilityIssue` | دالة |
| `لم_سكيليتون_هاردوار_GPU_معلومات` | `llm_skeleton.hardware.GPUInfo` | دالة |
| `لم_سكيليتون_هاردوار_ديتيكت_جبوس` | `llm_skeleton.hardware.detect_gpus` | دالة |
| `لم_سكيليتون_هاردوار_هاردوار_بروفيل` | `llm_skeleton.hardware.HardwareProfile` | دالة |
| `لم_سكيليتون_هاردوار_هاردوار_بروفيل_جبو_سوبسيت` | `llm_skeleton.hardware.HardwareProfile.gpu_subset` | دالة |
| `لم_سكيليتون_هاردوار_هاردوار_بروفيل_سوبسيت_فرام_جب` | `llm_skeleton.hardware.HardwareProfile.subset_vram_gb` | دالة |
| `لم_سكيليتون_ورتشيستراتور_دوال_موديل_بلان` | `llm_skeleton.orchestrator.DualModelPlan` | دالة |
| `لم_سكيليتون_ورتشيستراتور_دوال_موديل_بلان_سوماري` | `llm_skeleton.orchestrator.DualModelPlan.summary` | دالة |
| `لم_سكيليتون_ورتشيستراتور_دوال_موديل_ورتشيستراتور` | `llm_skeleton.orchestrator.DualModelOrchestrator` | دالة |
| `لم_سكيليتون_ورتشيستراتور_دوال_موديل_ورتشيستراتور_بروب` | `llm_skeleton.orchestrator.DualModelOrchestrator.probe` | دالة |
| `لم_سكيليتون_ورتشيستراتور_دوال_موديل_ورتشيستراتور_بلان` | `llm_skeleton.orchestrator.DualModelOrchestrator.plan` | دالة |
| `لم_سكيليتون_ورتشيستراتور_دوال_موديل_ورتشيستراتور_حمّل_بوث` | `llm_skeleton.orchestrator.DualModelOrchestrator.load_both` | دالة |
| `لم_سكيليتون_ورتشيستراتور_دوال_موديل_ورتشيستراتور_حمّل_تارجيت_فقط` | `llm_skeleton.orchestrator.DualModelOrchestrator.load_target_only` | دالة |
