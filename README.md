# مكتبة gpustat للغة APL

مكتبة gpustat للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gpustat`.

## التثبيت

```
عمار مكتبة تحميل gpustat
```

أو من داخل مشروعك:

```apl
استورد gpustat
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gpustat`، فلازم تكون متسطبة:

```
pip install gpustat
```

## الكلمات اللي بتضيفها

**59 عنصراً عربياً** (الدوال: 49، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جبوستات_تيست_جبوستات_احذف_انسي_كوديس` | `gpustat.test_gpustat.remove_ansi_codes` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة` | `gpustat.test_gpustat.TestGPUStat` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيردون_ميثود` | `gpustat.test_gpustat.TestGPUStat.teardown_method` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_اتريبوتيس_اند_عناصر` | `gpustat.test_gpustat.TestGPUStat.test_attributes_and_items` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_ارجس_كوماندلين` | `gpustat.test_gpustat.TestGPUStat.test_args_commandline` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_ارجس_كوماندلين_شوبتيونس` | `gpustat.test_gpustat.TestGPUStat.test_args_commandline_showoptions` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_ارجس_كوماندلين_ويدث` | `gpustat.test_gpustat.TestGPUStat.test_args_commandline_width` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_جديد_كويري_موكيد_باسيك` | `gpustat.test_gpustat.TestGPUStat.test_new_query_mocked_basic` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_جديد_كويري_موكيد_فيلينج_واحد_جبو` | `gpustat.test_gpustat.TestGPUStat.test_new_query_mocked_failing_one_gpu` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_جديد_كويري_موكيد_نونيكسيستينت_بيد` | `gpustat.test_gpustat.TestGPUStat.test_new_query_mocked_nonexistent_pid` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_جسون_موكيد` | `gpustat.test_gpustat.TestGPUStat.test_json_mocked` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_مين` | `gpustat.test_gpustat.TestGPUStat.test_main` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_تيست_نو_TERM` | `gpustat.test_gpustat.TestGPUStat.test_no_TERM` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_سيتوب_ميثود` | `gpustat.test_gpustat.TestGPUStat.setup_method` | دالة |
| `جبوستات_تيست_جبوستات_تيست_GPU_حالة_كابتور_اوتبوت` | `gpustat.test_gpustat.TestGPUStat.capture_output` | دالة |
| `جبوستات_تيست_جبوستات_نفيديا_دريفير_موك` | `gpustat.test_gpustat.NvidiaDriverMock` | دالة |
| `جبوستات_تيست_جبوستات_نفيديا_دريفير_موك_موك_بروسيسيس` | `gpustat.test_gpustat.NvidiaDriverMock.mock_processes` | دالة |
| `جبوستات_تيست_جبوستات_نفيديا_دريفير_موك_موك_ميمورينفو` | `gpustat.test_gpustat.NvidiaDriverMock.mock_memoryinfo` | دالة |
| `جبوستات_كلي_برينت_جبوستات` | `gpustat.cli.print_gpustat` | دالة |
| `جبوستات_كلي_جلب_كومبليت_فور_واحد_ور_زيرو` | `gpustat.cli.get_complete_for_one_or_zero` | دالة |
| `جبوستات_كلي_زش_تشويسيس_إلى_كومبليت` | `gpustat.cli.zsh_choices_to_complete` | دالة |
| `جبوستات_كلي_لوب_جبوستات` | `gpustat.cli.loop_gpustat` | دالة |
| `جبوستات_كلي_مين` | `gpustat.cli.main` | دالة |
| `جبوستات_كور_GPU_حالة` | `gpustat.core.GPUStat` | دالة |
| `جبوستات_كور_GPU_حالة_برينت_إلى` | `gpustat.core.GPUStat.print_to` | دالة |
| `جبوستات_كور_GPU_حالة_جسونيفي` | `gpustat.core.GPUStat.jsonify` | دالة |
| `جبوستات_كور_GPU_حالة_كوليكتيون` | `gpustat.core.GPUStatCollection` | دالة |
| `جبوستات_كور_GPU_حالة_كوليكتيون_برينت_جسون` | `gpustat.core.GPUStatCollection.print_json` | دالة |
| `جبوستات_كور_GPU_حالة_كوليكتيون_برينت_فورماتيد` | `gpustat.core.GPUStatCollection.print_formatted` | دالة |
| `جبوستات_كور_GPU_حالة_كوليكتيون_جديد_كويري` | `gpustat.core.GPUStatCollection.new_query` | دالة |
| `جبوستات_كور_GPU_حالة_كوليكتيون_جسونيفي` | `gpustat.core.GPUStatCollection.jsonify` | دالة |
| `جبوستات_كور_GPU_حالة_كوليكتيون_كلين_بروسيسيس` | `gpustat.core.GPUStatCollection.clean_processes` | دالة |
| `جبوستات_كور_GPU_حالة_مفاتيح` | `gpustat.core.GPUStat.keys` | دالة |
| `جبوستات_كور_جبو_عدد` | `gpustat.core.gpu_count` | دالة |
| `جبوستات_كور_جديد_كويري` | `gpustat.core.new_query` | دالة |
| `جبوستات_كور_هل_افيلابل` | `gpustat.core.is_available` | دالة |
| `جبوستات_كور_ينفاليد_GPU` | `gpustat.core.InvalidGPU` | دالة |
| `جبوستات_نفمل_بينفمل_مونكيباتش` | `gpustat.nvml.pynvml_monkeypatch` | دالة |
| `جبوستات_نفمل_بينفمل_مونكيباتش_نفمل_ديفيك_جلب_ميموري_معلومات` | `gpustat.nvml.pynvml_monkeypatch.nvmlDeviceGetMemoryInfo` | دالة |
| `جبوستات_نفمل_بينفمل_مونكيباتش_وريجينال_نفمل_جلب_فونكتيون_بوينتير` | `gpustat.nvml.pynvml_monkeypatch.original_nvmlGetFunctionPointer` | دالة |
| `جبوستات_نفمل_بينفمل_مونكيباتش_وريجينال_نفمل_ديفيك_جلب_ميموري_معلومات` | `gpustat.nvml.pynvml_monkeypatch.original_nvmlDeviceGetMemoryInfo` | دالة |
| `جبوستات_وتيل_بايتات_2_هومان` | `gpustat.util.bytes2human` | دالة |
| `جبوستات_وتيل_بريتيفي_كوماندلين` | `gpustat.util.prettify_commandline` | دالة |
| `جبوستات_وتيل_تيست_تيست_سافيكال` | `gpustat.util_test.test_safecall` | دالة |
| `جبوستات_وتيل_ديبوج_هيلبير` | `gpustat.util.DebugHelper` | دالة |
| `جبوستات_وتيل_ديبوج_هيلبير_أضف_استثناء` | `gpustat.util.DebugHelper.add_exception` | دالة |
| `جبوستات_وتيل_ديبوج_هيلبير_ريبورت_سوماري` | `gpustat.util.DebugHelper.report_summary` | دالة |
| `جبوستات_وتيل_سافيكال` | `gpustat.util.safecall` | دالة |
| `جبوستات_وتيل_شورتين_يسار` | `gpustat.util.shorten_left` | دالة |
| `جبوستات_تيست_جبوستات_MB` | `gpustat.test_gpustat.MB` | ثابت |
| `جبوستات_تيست_جبوستات_MOCK_يكسبيكتيد_اوتبوت_FULL` | `gpustat.test_gpustat.MOCK_EXPECTED_OUTPUT_FULL` | ثابت |
| `جبوستات_تيست_جبوستات_MOCK_يكسبيكتيد_اوتبوت_FULL_بروسيس` | `gpustat.test_gpustat.MOCK_EXPECTED_OUTPUT_FULL_PROCESS` | ثابت |
| `جبوستات_تيست_جبوستات_MOCK_يكسبيكتيد_اوتبوت_NO_بروسيسيس` | `gpustat.test_gpustat.MOCK_EXPECTED_OUTPUT_NO_PROCESSES` | ثابت |
| `جبوستات_تيست_جبوستات_MOCK_يكسبيكتيد_اوتبوت_افتراضي` | `gpustat.test_gpustat.MOCK_EXPECTED_OUTPUT_DEFAULT` | ثابت |
| `جبوستات_كور_IS_نوافذ` | `gpustat.core.IS_WINDOWS` | ثابت |
| `جبوستات_كور_MB` | `gpustat.core.MB` | ثابت |
| `جبوستات_كور_NOT_سوبورتيد` | `gpustat.core.NOT_SUPPORTED` | ثابت |
| `جبوستات_كور_افتراضي_جبونام_WIDTH` | `gpustat.core.DEFAULT_GPUNAME_WIDTH` | ثابت |
| `جبوستات_نفمل_ALLOW_ليجاسي_بينفمل` | `gpustat.nvml.ALLOW_LEGACY_PYNVML` | ثابت |
