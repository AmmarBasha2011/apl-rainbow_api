# مكتبة rainbow_api للغة APL

مكتبة rainbow للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rainbow`.

## التثبيت

```
عمار مكتبة تحميل rainbow_api
```

أو من داخل مشروعك:

```apl
استورد rainbow
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rainbow`، فلازم تكون متسطبة:

```
pip install rainbow-api
```

## الكلمات اللي بتضيفها

**226 عنصراً عربياً** (الدوال: 208، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رينبو_اجيلينت_اقرأ` | `rainbow.agilent.read` | دالة |
| `رينبو_اجيلينت_اقرأ_تسلسل` | `rainbow.agilent.read_sequence` | دالة |
| `رينبو_اجيلينت_اقرأ_ميتاداتا` | `rainbow.agilent.read_metadata` | دالة |
| `رينبو_اجيلينت_اكامل_اقرأ` | `rainbow.agilent.acaml.read` | دالة |
| `رينبو_اجيلينت_اكامل_تكرار_باراميتيرس` | `rainbow.agilent.acaml.iter_parameters` | دالة |
| `رينبو_اجيلينت_اكامل_دوك_معلومات` | `rainbow.agilent.acaml.doc_info` | دالة |
| `رينبو_اجيلينت_اكامل_سيكتيونس` | `rainbow.agilent.acaml.sections` | دالة |
| `رينبو_اجيلينت_اكامل_فهرس` | `rainbow.agilent.acaml.index` | دالة |
| `رينبو_اجيلينت_امكس_اقرأ` | `rainbow.agilent.amx.read` | دالة |
| `رينبو_اجيلينت_امكس_اقرأ_شغّل` | `rainbow.agilent.amx.read_run` | دالة |
| `رينبو_اجيلينت_امكس_جد` | `rainbow.agilent.amx.find` | دالة |
| `رينبو_اجيلينت_تسلسل_بارس_بيكس` | `rainbow.agilent.sequence.parse_peaks` | دالة |
| `رينبو_اجيلينت_تسلسل_بارس_هيدير` | `rainbow.agilent.sequence.parse_header` | دالة |
| `رينبو_اجيلينت_تسلسل_جد` | `rainbow.agilent.sequence.find` | دالة |
| `رينبو_اجيلينت_تسلسل_جد_نتيجة_دوكومينت` | `rainbow.agilent.sequence.find_result_document` | دالة |
| `رينبو_اجيلينت_تسلسل_ينجيكتيون_جراوبس` | `rainbow.agilent.sequence.injection_groups` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_اقرأ_عينة_ميتاداتا` | `rainbow.agilent.chemstation.read_sample_metadata` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_اقرأ_نص` | `rainbow.agilent.chemstation.read_string` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_اقرأ_هيدير` | `rainbow.agilent.chemstation.read_header` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_الفيليس` | `rainbow.agilent.chemstation.parse_allfiles` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_تش` | `rainbow.agilent.chemstation.parse_ch` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_تش_فيد` | `rainbow.agilent.chemstation.parse_ch_fid` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_تش_وثير` | `rainbow.agilent.chemstation.parse_ch_other` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_مس` | `rainbow.agilent.chemstation.parse_ms` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_مس_بارتيال` | `rainbow.agilent.chemstation.parse_ms_partial` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_ملف` | `rainbow.agilent.chemstation.parse_file` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_ميتاداتا` | `rainbow.agilent.chemstation.parse_metadata` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_هيدير` | `rainbow.agilent.chemstation.parse_header` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_هيدير_ميتاداتا` | `rainbow.agilent.chemstation.parse_header_metadata` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_وبتيكس` | `rainbow.agilent.chemstation.parse_optics` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_وف` | `rainbow.agilent.chemstation.parse_uv` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_بارس_وف_بارتيال` | `rainbow.agilent.chemstation.parse_uv_partial` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_جلب_كسمل_فيالنوم` | `rainbow.agilent.chemstation.get_xml_vialnum` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_جلب_نيكستستر` | `rainbow.agilent.chemstation.get_nextstr` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_داتافيل_ناميس` | `rainbow.agilent.chemstation.datafile_names` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_ديكود_داوبل_فرق` | `rainbow.agilent.chemstation.decode_double_delta` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_ديكود_فرق` | `rainbow.agilent.chemstation.decode_delta` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_ديكود_وف_اري` | `rainbow.agilent.chemstation.decode_uv_array` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_ديكود_وف_فرق` | `rainbow.agilent.chemstation.decode_uv_delta` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_مس_سكان_تيميس` | `rainbow.agilent.chemstation.ms_scan_times` | دالة |
| `رينبو_اجيلينت_سيرسلت_اقرأ` | `rainbow.agilent.sirslt.read` | دالة |
| `رينبو_اجيلينت_سيرسلت_اقرأ_ميتاداتا` | `rainbow.agilent.sirslt.read_metadata` | دالة |
| `رينبو_اجيلينت_سيرسلت_تيتشنيكوي` | `rainbow.agilent.sirslt.technique` | دالة |
| `رينبو_اجيلينت_سيرسلت_جد_فيليس` | `rainbow.agilent.sirslt.find_files` | دالة |
| `رينبو_اجيلينت_سيرسلت_هل_سيرسلت` | `rainbow.agilent.sirslt.is_sirslt` | دالة |
| `رينبو_اجيلينت_ماسشونتير_اقرأ_افتراضي_ماسكال_روس` | `rainbow.agilent.masshunter.read_default_masscal_rows` | دالة |
| `رينبو_اجيلينت_ماسشونتير_اقرأ_داد_سيجنالس` | `rainbow.agilent.masshunter.read_dad_signals` | دالة |
| `رينبو_اجيلينت_ماسشونتير_اقرأ_داد_هيدير` | `rainbow.agilent.masshunter.read_dad_header` | دالة |
| `رينبو_اجيلينت_ماسشونتير_اقرأ_سكان_تابل` | `rainbow.agilent.masshunter.read_scan_table` | دالة |
| `رينبو_اجيلينت_ماسشونتير_اقرأ_سكان_ريكوردس` | `rainbow.agilent.masshunter.read_scan_records` | دالة |
| `رينبو_اجيلينت_ماسشونتير_اقرأ_كومبليكستيب` | `rainbow.agilent.masshunter.read_complextype` | دالة |
| `رينبو_اجيلينت_ماسشونتير_اقرأ_نوع` | `rainbow.agilent.masshunter.read_type` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بارس_افتراضي_ماسكال` | `rainbow.agilent.masshunter.parse_default_masscal` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بارس_الفيليس` | `rainbow.agilent.masshunter.parse_allfiles` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بارس_دادتشرومس` | `rainbow.agilent.masshunter.parse_dadchroms` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بارس_دادسبيكترا` | `rainbow.agilent.masshunter.parse_dadspectra` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بارس_دادفيليس` | `rainbow.agilent.masshunter.parse_dadfiles` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بارس_سكان_كسد` | `rainbow.agilent.masshunter.parse_scan_xsd` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بارس_مسبيكداتا` | `rainbow.agilent.masshunter.parse_mspeakdata` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بارس_مسداتا` | `rainbow.agilent.masshunter.parse_msdata` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بارس_يكبمسداتا` | `rainbow.agilent.masshunter.parse_icpmsdata` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف` | `rainbow.agilent.masshunter.ProfileDataFile` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_إلى_كسفستر` | `rainbow.agilent.masshunter.ProfileDataFile.to_csvstr` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_بلوت` | `rainbow.agilent.masshunter.ProfileDataFile.plot` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_جلب_معلومات` | `rainbow.agilent.masshunter.ProfileDataFile.get_info` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_سكان` | `rainbow.agilent.masshunter.ProfileDataFile.scan` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_ماس_لابيلس` | `rainbow.agilent.masshunter.ProfileDataFile.mass_labels` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_يكسبورت_كسف` | `rainbow.agilent.masshunter.ProfileDataFile.export_csv` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_يكستراكت_تراسيس` | `rainbow.agilent.masshunter.ProfileDataFile.extract_traces` | دالة |
| `رينبو_اجيلينت_ماسشونتير_بين_إلى_جريد` | `rainbow.agilent.masshunter.bin_to_grid` | دالة |
| `رينبو_اجيلينت_ماسشونتير_ديكومبريس_ينتين_قائمة` | `rainbow.agilent.masshunter.decompress_inten_list` | دالة |
| `رينبو_اجيلينت_ماسشونتير_ريكورد_دتيب` | `rainbow.agilent.masshunter.record_dtype` | دالة |
| `رينبو_اجيلينت_ماسشونتير_سكان_تيميس` | `rainbow.agilent.masshunter.scan_times` | دالة |
| `رينبو_اجيلينت_ماسشونتير_سكان_ميتاداتا` | `rainbow.agilent.masshunter.scan_metadata` | دالة |
| `رينبو_اجيلينت_ماسشونتير_سيجمينت_هل_رل` | `rainbow.agilent.masshunter.segment_is_rle` | دالة |
| `رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف` | `rainbow.agilent.masshunter.CentroidDataFile` | دالة |
| `رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_إلى_كسفستر` | `rainbow.agilent.masshunter.CentroidDataFile.to_csvstr` | دالة |
| `رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_بلوت` | `rainbow.agilent.masshunter.CentroidDataFile.plot` | دالة |
| `رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_جلب_معلومات` | `rainbow.agilent.masshunter.CentroidDataFile.get_info` | دالة |
| `رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_سكان` | `rainbow.agilent.masshunter.CentroidDataFile.scan` | دالة |
| `رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_ماس_لابيلس` | `rainbow.agilent.masshunter.CentroidDataFile.mass_labels` | دالة |
| `رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_يكسبورت_كسف` | `rainbow.agilent.masshunter.CentroidDataFile.export_csv` | دالة |
| `رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_يكستراكت_تراسيس` | `rainbow.agilent.masshunter.CentroidDataFile.extract_traces` | دالة |
| `رينبو_اجيلينت_ماسشونتير_عدد_سكانس` | `rainbow.agilent.masshunter.count_scans` | دالة |
| `رينبو_اجيلينت_ماسشونتير_كاليبرات_مز` | `rainbow.agilent.masshunter.calibrate_mz` | دالة |
| `رينبو_اجيلينت_ماسشونتير_نوع_حجم` | `rainbow.agilent.masshunter.type_size` | دالة |
| `رينبو_اجيلينت_ميثود_اقرأ_اكق_ميثود` | `rainbow.agilent.method.read_acq_method` | دالة |
| `رينبو_اجيلينت_ميثود_اكويسيتيون_تيتشنيكوي` | `rainbow.agilent.method.acquisition_technique` | دالة |
| `رينبو_اجيلينت_ميثود_اكويسيتيون_موديس` | `rainbow.agilent.method.acquisition_modes` | دالة |
| `رينبو_اجيلينت_ميثود_بارس_ينجيكتيون_ميتاداتا` | `rainbow.agilent.method.parse_injection_metadata` | دالة |
| `رينبو_اجيلينت_ميثود_تاج_اكويسيتيون_موديس` | `rainbow.agilent.method.tag_acquisition_modes` | دالة |
| `رينبو_اجيلينت_ميثود_تاج_مس_سيجمينتس` | `rainbow.agilent.method.tag_ms_segments` | دالة |
| `رينبو_اجيلينت_ميثود_تاج_مس_سيجنالس` | `rainbow.agilent.method.tag_ms_signals` | دالة |
| `رينبو_اجيلينت_ميثود_حالة_شغّل` | `rainbow.agilent.method.state_run` | دالة |
| `رينبو_اجيلينت_ميثود_ديكود_نص` | `rainbow.agilent.method.decode_text` | دالة |
| `رينبو_اجيلينت_ميثود_مس_ديتيكتورس` | `rainbow.agilent.method.ms_detectors` | دالة |
| `رينبو_اجيلينت_ميثود_مس_سيجنالس` | `rainbow.agilent.method.ms_signals` | دالة |
| `رينبو_اجيلينت_وبينلاب_اقرأ` | `rainbow.agilent.openlab.read` | دالة |
| `رينبو_اجيلينت_وبينلاب_اقرأ_ارتشيف` | `rainbow.agilent.openlab.read_archive` | دالة |
| `رينبو_اجيلينت_وبينلاب_اقرأ_ميتاداتا` | `rainbow.agilent.openlab.read_metadata` | دالة |
| `رينبو_اجيلينت_وبينلاب_بارس_مانيفيست_روت` | `rainbow.agilent.openlab.parse_manifest_root` | دالة |
| `رينبو_اجيلينت_وبينلاب_بيلود_ناميس` | `rainbow.agilent.openlab.payload_names` | دالة |
| `رينبو_اجيلينت_وبينلاب_ديكود_ارتشيف` | `rainbow.agilent.openlab.decode_archive` | دالة |
| `رينبو_اجيلينت_وبينلاب_مانيفيست_روت` | `rainbow.agilent.openlab.manifest_root` | دالة |
| `رينبو_اجيلينت_ينجيكتيون_بيكس` | `rainbow.agilent.injection_peaks` | دالة |
| `رينبو_اجيلينت_ينجيكتيون_ديرس` | `rainbow.agilent.injection_dirs` | دالة |
| `رينبو_اسم_إلى_اسم` | `rainbow.asm.to_asm` | دالة |
| `رينبو_اسم_إلى_اسم_نص` | `rainbow.asm.to_asm_str` | دالة |
| `رينبو_اسم_اسم_تيتشنيكوي` | `rainbow.asm.asm_technique` | دالة |
| `رينبو_اسم_بيكس_فروم_اسم` | `rainbow.asm.peaks_from_asm` | دالة |
| `رينبو_اسم_تسلسل_إلى_اسم` | `rainbow.asm.sequence_to_asm` | دالة |
| `رينبو_اسم_تسلسل_إلى_اسم_نص` | `rainbow.asm.sequence_to_asm_str` | دالة |
| `رينبو_اسم_تسلسل_فروم_اسم` | `rainbow.asm.sequence_from_asm` | دالة |
| `رينبو_اسم_تسلسل_يكسبورت_اسم` | `rainbow.asm.sequence_export_asm` | دالة |
| `رينبو_اسم_تسلسل_يكسبورت_اسم_بير_ينجيكتيون` | `rainbow.asm.sequence_export_asm_per_injection` | دالة |
| `رينبو_اسم_ديفيك_من` | `rainbow.asm.device_of` | دالة |
| `رينبو_اسم_فروم_اسم` | `rainbow.asm.from_asm` | دالة |
| `رينبو_اسم_ميسوريمينتس` | `rainbow.asm.measurements` | دالة |
| `رينبو_اسم_يسو_تيميستامب` | `rainbow.asm.iso_timestamp` | دالة |
| `رينبو_اسم_يكسبورت_اسم` | `rainbow.asm.export_asm` | دالة |
| `رينبو_اقرأ` | `rainbow.read` | دالة |
| `رينبو_اقرأ_تسلسل` | `rainbow.read_sequence` | دالة |
| `رينبو_اقرأ_ميتاداتا` | `rainbow.read_metadata` | دالة |
| `رينبو_داتاديريكتوري_بيانات_ديريكتوري` | `rainbow.datadirectory.DataDirectory` | دالة |
| `رينبو_داتاديريكتوري_بيانات_ديريكتوري_إلى_اسم` | `rainbow.datadirectory.DataDirectory.to_asm` | دالة |
| `رينبو_داتاديريكتوري_بيانات_ديريكتوري_بلوت` | `rainbow.datadirectory.DataDirectory.plot` | دالة |
| `رينبو_داتاديريكتوري_بيانات_ديريكتوري_جلب_ديتيكتور` | `rainbow.datadirectory.DataDirectory.get_detector` | دالة |
| `رينبو_داتاديريكتوري_بيانات_ديريكتوري_جلب_معلومات` | `rainbow.datadirectory.DataDirectory.get_info` | دالة |
| `رينبو_داتاديريكتوري_بيانات_ديريكتوري_جلب_ملف` | `rainbow.datadirectory.DataDirectory.get_file` | دالة |
| `رينبو_داتاديريكتوري_بيانات_ديريكتوري_قائمة_انالوج` | `rainbow.datadirectory.DataDirectory.list_analog` | دالة |
| `رينبو_داتاديريكتوري_بيانات_ديريكتوري_ميسوريمينتس` | `rainbow.datadirectory.DataDirectory.measurements` | دالة |
| `رينبو_داتاديريكتوري_بيانات_ديريكتوري_يكسبورت_اسم` | `rainbow.datadirectory.DataDirectory.export_asm` | دالة |
| `رينبو_داتاديريكتوري_بيانات_ديريكتوري_يكسبورت_كسف` | `rainbow.datadirectory.DataDirectory.export_csv` | دالة |
| `رينبو_داتاديريكتوري_بيانات_ديريكتوري_يكستراكت_تراسيس` | `rainbow.datadirectory.DataDirectory.extract_traces` | دالة |
| `رينبو_داتاسيكوينك_بيانات_تسلسل` | `rainbow.datasequence.DataSequence` | دالة |
| `رينبو_داتاسيكوينك_بيانات_تسلسل_إلى_اسم` | `rainbow.datasequence.DataSequence.to_asm` | دالة |
| `رينبو_داتاسيكوينك_بيانات_تسلسل_جلب_معلومات` | `rainbow.datasequence.DataSequence.get_info` | دالة |
| `رينبو_داتاسيكوينك_بيانات_تسلسل_جلب_ينجيكتيون` | `rainbow.datasequence.DataSequence.get_injection` | دالة |
| `رينبو_داتاسيكوينك_بيانات_تسلسل_يكسبورت_اسم` | `rainbow.datasequence.DataSequence.export_asm` | دالة |
| `رينبو_داتاسيكوينك_ينجيكتيون_نوت_فاوند` | `rainbow.datasequence.InjectionNotFound` | دالة |
| `رينبو_داتافيل_بيانات_ملف` | `rainbow.datafile.DataFile` | دالة |
| `رينبو_داتافيل_بيانات_ملف_إلى_كسفستر` | `rainbow.datafile.DataFile.to_csvstr` | دالة |
| `رينبو_داتافيل_بيانات_ملف_بلوت` | `rainbow.datafile.DataFile.plot` | دالة |
| `رينبو_داتافيل_بيانات_ملف_جلب_معلومات` | `rainbow.datafile.DataFile.get_info` | دالة |
| `رينبو_داتافيل_بيانات_ملف_يكسبورت_كسف` | `rainbow.datafile.DataFile.export_csv` | دالة |
| `رينبو_داتافيل_بيانات_ملف_يكستراكت_تراسيس` | `rainbow.datafile.DataFile.extract_traces` | دالة |
| `رينبو_ديبوج_تشيمستاتيون_نص_بارس` | `rainbow.debug.chemstation_text.parse` | دالة |
| `رينبو_ديبوج_تشيمستاتيون_نص_كانونيكال` | `rainbow.debug.chemstation_text.canonical` | دالة |
| `رينبو_ديبوج_تشيمستاتيون_نص_مطابقات` | `rainbow.debug.chemstation_text.matches` | دالة |
| `رينبو_ديبوج_تشيمستاتيون_هيدير_بارس` | `rainbow.debug.chemstation_header.parse` | دالة |
| `رينبو_ديبوج_تشيمستاتيون_هيدير_كانونيكال` | `rainbow.debug.chemstation_header.canonical` | دالة |
| `رينبو_ديبوج_تشيمستاتيون_هيدير_مطابقات` | `rainbow.debug.chemstation_header.matches` | دالة |
| `رينبو_ديبوج_دوتنيت_بارس` | `rainbow.debug.dotnet.parse` | دالة |
| `رينبو_ديبوج_دوتنيت_كانونيكال` | `rainbow.debug.dotnet.canonical` | دالة |
| `رينبو_ديبوج_دوتنيت_مطابقات` | `rainbow.debug.dotnet.matches` | دالة |
| `رينبو_ديبوج_ريج_بارس` | `rainbow.debug.reg.parse` | دالة |
| `رينبو_ديبوج_ريج_كانونيكال` | `rainbow.debug.reg.canonical` | دالة |
| `رينبو_ديبوج_ريج_مطابقات` | `rainbow.debug.reg.matches` | دالة |
| `رينبو_ديبوج_فيلدس` | `rainbow.debug.fields` | دالة |
| `رينبو_ديبوج_كسمل_بارس` | `rainbow.debug.xml.parse` | دالة |
| `رينبو_ديبوج_كسمل_كانونيكال` | `rainbow.debug.xml.canonical` | دالة |
| `رينبو_ديبوج_كسمل_مطابقات` | `rainbow.debug.xml.matches` | دالة |
| `رينبو_ديبوج_مزكسمل_بارس` | `rainbow.debug.mzxml.parse` | دالة |
| `رينبو_ديبوج_مزكسمل_كانونيكال` | `rainbow.debug.mzxml.canonical` | دالة |
| `رينبو_ديبوج_مزكسمل_مطابقات` | `rainbow.debug.mzxml.matches` | دالة |
| `رينبو_ديبوج_ميثود_بارس` | `rainbow.debug.method.parse` | دالة |
| `رينبو_ديبوج_ميثود_كانونيكال` | `rainbow.debug.method.canonical` | دالة |
| `رينبو_ديبوج_ميثود_مطابقات` | `rainbow.debug.method.matches` | دالة |
| `رينبو_ديبوج_واتيرس_هيدير_بارس` | `rainbow.debug.waters_header.parse` | دالة |
| `رينبو_ديبوج_واتيرس_هيدير_كانونيكال` | `rainbow.debug.waters_header.canonical` | دالة |
| `رينبو_ديبوج_واتيرس_هيدير_مطابقات` | `rainbow.debug.waters_header.matches` | دالة |
| `رينبو_ديبوج_واتيرس_ينف_بارس` | `rainbow.debug.waters_inf.parse` | دالة |
| `رينبو_ديبوج_واتيرس_ينف_كانونيكال` | `rainbow.debug.waters_inf.canonical` | دالة |
| `رينبو_ديبوج_واتيرس_ينف_مطابقات` | `rainbow.debug.waters_inf.matches` | دالة |
| `رينبو_ديبوج_ينسبيكت` | `rainbow.debug.inspect` | دالة |
| `رينبو_ديبوج_يني_بارس` | `rainbow.debug.ini.parse` | دالة |
| `رينبو_ديبوج_يني_كانونيكال` | `rainbow.debug.ini.canonical` | دالة |
| `رينبو_ديبوج_يني_مطابقات` | `rainbow.debug.ini.matches` | دالة |
| `رينبو_سنيف_فيندور` | `rainbow.sniff_vendor` | دالة |
| `رينبو_مز_ريسولوتيون` | `rainbow.mz_resolution` | دالة |
| `رينبو_واتيرس_اقرأ` | `rainbow.waters.read` | دالة |
| `رينبو_واتيرس_اقرأ_ميتاداتا` | `rainbow.waters.read_metadata` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_انالوج` | `rainbow.waters.masslynx.parse_analog` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_تشرودات` | `rainbow.waters.masslynx.parse_chrodat` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_تشروينف` | `rainbow.waters.masslynx.parse_chroinf` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_سبيكتروم` | `rainbow.waters.masslynx.parse_spectrum` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_فونسيدكس` | `rainbow.waters.masslynx.parse_funcidx` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_فونسينف` | `rainbow.waters.masslynx.parse_funcinf` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_فونسينف_ق_3` | `rainbow.waters.masslynx.parse_funcinf_q3` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_فونكتيون` | `rainbow.waters.masslynx.parse_function` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_فونكدات_2` | `rainbow.waters.masslynx.parse_funcdat2` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_فونكدات_4` | `rainbow.waters.masslynx.parse_funcdat4` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_فونكدات_6` | `rainbow.waters.masslynx.parse_funcdat6` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_فونكدات_8` | `rainbow.waters.masslynx.parse_funcdat8` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_كومباوند_ناميس` | `rainbow.waters.masslynx.parse_compound_names` | دالة |
| `رينبو_واتيرس_ماسلينكس_بارس_ميتاداتا` | `rainbow.waters.masslynx.parse_metadata` | دالة |
| `رينبو_واتيرس_ماسلينكس_بير_سكان_بيانات_ملف` | `rainbow.waters.masslynx.PerScanDataFile` | دالة |
| `رينبو_واتيرس_ماسلينكس_بير_سكان_بيانات_ملف_إلى_كسفستر` | `rainbow.waters.masslynx.PerScanDataFile.to_csvstr` | دالة |
| `رينبو_واتيرس_ماسلينكس_بير_سكان_بيانات_ملف_بلوت` | `rainbow.waters.masslynx.PerScanDataFile.plot` | دالة |
| `رينبو_واتيرس_ماسلينكس_بير_سكان_بيانات_ملف_جلب_معلومات` | `rainbow.waters.masslynx.PerScanDataFile.get_info` | دالة |
| `رينبو_واتيرس_ماسلينكس_بير_سكان_بيانات_ملف_سكان` | `rainbow.waters.masslynx.PerScanDataFile.scan` | دالة |
| `رينبو_واتيرس_ماسلينكس_بير_سكان_بيانات_ملف_ماس_لابيلس` | `rainbow.waters.masslynx.PerScanDataFile.mass_labels` | دالة |
| `رينبو_واتيرس_ماسلينكس_بير_سكان_بيانات_ملف_يكسبورت_كسف` | `rainbow.waters.masslynx.PerScanDataFile.export_csv` | دالة |
| `رينبو_واتيرس_ماسلينكس_بير_سكان_بيانات_ملف_يكستراكت_تراسيس` | `rainbow.waters.masslynx.PerScanDataFile.extract_traces` | دالة |
| `رينبو_واتيرس_ماسلينكس_ديكود_فونكدات_6` | `rainbow.waters.masslynx.decode_funcdat6` | دالة |
| `رينبو_واتيرس_ماسلينكس_ديكود_فونكدات_8` | `rainbow.waters.masslynx.decode_funcdat8` | دالة |
| `رينبو_واتيرس_ماسلينكس_كالك_فراك` | `rainbow.waters.masslynx.calc_frac` | دالة |
| `رينبو_واتيرس_ماسلينكس_كاليبرات` | `rainbow.waters.masslynx.calibrate` | دالة |
| `رينبو_اجيلينت_تشيمستاتيون_MS_MZ_PER_دالتون` | `rainbow.agilent.chemstation.MS_MZ_PER_DALTON` | ثابت |
| `رينبو_اجيلينت_تشيمستاتيون_MS_MZ_STEP` | `rainbow.agilent.chemstation.MS_MZ_STEP` | ثابت |
| `رينبو_اجيلينت_ماسشونتير_HRMS_MZ_FLOOR` | `rainbow.agilent.masshunter.HRMS_MZ_FLOOR` | ثابت |
| `رينبو_اجيلينت_ماسشونتير_MORE_بلوكس` | `rainbow.agilent.masshunter.MORE_BLOCKS` | ثابت |
| `رينبو_اجيلينت_ميثود_MS_MZ_STEP` | `rainbow.agilent.method.MS_MZ_STEP` | ثابت |
| `رينبو_اجيلينت_وبينلاب_UV_FIXED_POINT_SHIFT` | `rainbow.agilent.openlab.UV_FIXED_POINT_SHIFT` | ثابت |
| `رينبو_ديبوج_تشيمستاتيون_نص_NAME` | `rainbow.debug.chemstation_text.NAME` | ثابت |
| `رينبو_ديبوج_تشيمستاتيون_هيدير_NAME` | `rainbow.debug.chemstation_header.NAME` | ثابت |
| `رينبو_ديبوج_دوتنيت_NAME` | `rainbow.debug.dotnet.NAME` | ثابت |
| `رينبو_ديبوج_ريج_NAME` | `rainbow.debug.reg.NAME` | ثابت |
| `رينبو_ديبوج_كسمل_NAME` | `rainbow.debug.xml.NAME` | ثابت |
| `رينبو_ديبوج_مزكسمل_NAME` | `rainbow.debug.mzxml.NAME` | ثابت |
| `رينبو_ديبوج_ميثود_NAME` | `rainbow.debug.method.NAME` | ثابت |
| `رينبو_ديبوج_واتيرس_هيدير_NAME` | `rainbow.debug.waters_header.NAME` | ثابت |
| `رينبو_ديبوج_واتيرس_ينف_NAME` | `rainbow.debug.waters_inf.NAME` | ثابت |
| `رينبو_ديبوج_يني_NAME` | `rainbow.debug.ini.NAME` | ثابت |
| `رينبو_ريكورديد` | `rainbow.RECORDED` | ثابت |
| `رينبو_واتيرس_ماسلينكس_ريكورديد` | `rainbow.waters.masslynx.RECORDED` | ثابت |
