"""مولّد تلقائياً — مكتبة rainbow_api لـ APL.

مكتبة rainbow_api — مكتبة rainbow للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rainbow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RAINBOW_API_FUNCS = {
    "رينبو_اجيلينت_اقرأ": "rainbow.agilent.read",
    "رينبو_اجيلينت_اقرأ_تسلسل": "rainbow.agilent.read_sequence",
    "رينبو_اجيلينت_اقرأ_ميتاداتا": "rainbow.agilent.read_metadata",
    "رينبو_اجيلينت_اكامل_اقرأ": "rainbow.agilent.acaml.read",
    "رينبو_اجيلينت_اكامل_تكرار_باراميتيرس": "rainbow.agilent.acaml.iter_parameters",
    "رينبو_اجيلينت_اكامل_دوك_معلومات": "rainbow.agilent.acaml.doc_info",
    "رينبو_اجيلينت_اكامل_سيكتيونس": "rainbow.agilent.acaml.sections",
    "رينبو_اجيلينت_اكامل_فهرس": "rainbow.agilent.acaml.index",
    "رينبو_اجيلينت_تسلسل_بارس_بيكس": "rainbow.agilent.sequence.parse_peaks",
    "رينبو_اجيلينت_تسلسل_بارس_هيدير": "rainbow.agilent.sequence.parse_header",
    "رينبو_اجيلينت_تسلسل_جد": "rainbow.agilent.sequence.find",
    "رينبو_اجيلينت_تسلسل_جد_نتيجة_دوكومينت": "rainbow.agilent.sequence.find_result_document",
    "رينبو_اجيلينت_تشيمستاتيون_اقرأ_عينة_ميتاداتا": "rainbow.agilent.chemstation.read_sample_metadata",
    "رينبو_اجيلينت_تشيمستاتيون_اقرأ_نص": "rainbow.agilent.chemstation.read_string",
    "رينبو_اجيلينت_تشيمستاتيون_اقرأ_هيدير": "rainbow.agilent.chemstation.read_header",
    "رينبو_اجيلينت_تشيمستاتيون_بارس_الفيليس": "rainbow.agilent.chemstation.parse_allfiles",
    "رينبو_اجيلينت_تشيمستاتيون_بارس_تش": "rainbow.agilent.chemstation.parse_ch",
    "رينبو_اجيلينت_تشيمستاتيون_بارس_تش_فيد": "rainbow.agilent.chemstation.parse_ch_fid",
    "رينبو_اجيلينت_تشيمستاتيون_بارس_تش_وثير": "rainbow.agilent.chemstation.parse_ch_other",
    "رينبو_اجيلينت_تشيمستاتيون_بارس_مس": "rainbow.agilent.chemstation.parse_ms",
    "رينبو_اجيلينت_تشيمستاتيون_بارس_مس_بارتيال": "rainbow.agilent.chemstation.parse_ms_partial",
    "رينبو_اجيلينت_تشيمستاتيون_بارس_ملف": "rainbow.agilent.chemstation.parse_file",
    "رينبو_اجيلينت_تشيمستاتيون_بارس_ميتاداتا": "rainbow.agilent.chemstation.parse_metadata",
    "رينبو_اجيلينت_تشيمستاتيون_بارس_وبتيكس": "rainbow.agilent.chemstation.parse_optics",
    "رينبو_اجيلينت_تشيمستاتيون_بارس_وف": "rainbow.agilent.chemstation.parse_uv",
    "رينبو_اجيلينت_تشيمستاتيون_بارس_وف_بارتيال": "rainbow.agilent.chemstation.parse_uv_partial",
    "رينبو_اجيلينت_تشيمستاتيون_جلب_كسمل_فيالنوم": "rainbow.agilent.chemstation.get_xml_vialnum",
    "رينبو_اجيلينت_تشيمستاتيون_جلب_نيكستستر": "rainbow.agilent.chemstation.get_nextstr",
    "رينبو_اجيلينت_تشيمستاتيون_ديكود_داوبل_فرق": "rainbow.agilent.chemstation.decode_double_delta",
    "رينبو_اجيلينت_تشيمستاتيون_ديكود_فرق": "rainbow.agilent.chemstation.decode_delta",
    "رينبو_اجيلينت_تشيمستاتيون_ديكود_وف_اري": "rainbow.agilent.chemstation.decode_uv_array",
    "رينبو_اجيلينت_تشيمستاتيون_ديكود_وف_فرق": "rainbow.agilent.chemstation.decode_uv_delta",
    "رينبو_اجيلينت_ماسشونتير_اقرأ_افتراضي_ماسكال_روس": "rainbow.agilent.masshunter.read_default_masscal_rows",
    "رينبو_اجيلينت_ماسشونتير_اقرأ_داد_سيجنالس": "rainbow.agilent.masshunter.read_dad_signals",
    "رينبو_اجيلينت_ماسشونتير_اقرأ_داد_هيدير": "rainbow.agilent.masshunter.read_dad_header",
    "رينبو_اجيلينت_ماسشونتير_اقرأ_سكان_ريكوردس": "rainbow.agilent.masshunter.read_scan_records",
    "رينبو_اجيلينت_ماسشونتير_اقرأ_كومبليكستيب": "rainbow.agilent.masshunter.read_complextype",
    "رينبو_اجيلينت_ماسشونتير_اقرأ_نوع": "rainbow.agilent.masshunter.read_type",
    "رينبو_اجيلينت_ماسشونتير_بارس_افتراضي_ماسكال": "rainbow.agilent.masshunter.parse_default_masscal",
    "رينبو_اجيلينت_ماسشونتير_بارس_الفيليس": "rainbow.agilent.masshunter.parse_allfiles",
    "رينبو_اجيلينت_ماسشونتير_بارس_دادتشرومس": "rainbow.agilent.masshunter.parse_dadchroms",
    "رينبو_اجيلينت_ماسشونتير_بارس_دادسبيكترا": "rainbow.agilent.masshunter.parse_dadspectra",
    "رينبو_اجيلينت_ماسشونتير_بارس_دادفيليس": "rainbow.agilent.masshunter.parse_dadfiles",
    "رينبو_اجيلينت_ماسشونتير_بارس_سكان_كسد": "rainbow.agilent.masshunter.parse_scan_xsd",
    "رينبو_اجيلينت_ماسشونتير_بارس_مسبيكداتا": "rainbow.agilent.masshunter.parse_mspeakdata",
    "رينبو_اجيلينت_ماسشونتير_بارس_مسداتا": "rainbow.agilent.masshunter.parse_msdata",
    "رينبو_اجيلينت_ماسشونتير_بارس_يكبمسداتا": "rainbow.agilent.masshunter.parse_icpmsdata",
    "رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف": "rainbow.agilent.masshunter.ProfileDataFile",
    "رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_إلى_كسفستر": "rainbow.agilent.masshunter.ProfileDataFile.to_csvstr",
    "رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_بلوت": "rainbow.agilent.masshunter.ProfileDataFile.plot",
    "رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_جلب_معلومات": "rainbow.agilent.masshunter.ProfileDataFile.get_info",
    "رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_سكان": "rainbow.agilent.masshunter.ProfileDataFile.scan",
    "رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_ماس_لابيلس": "rainbow.agilent.masshunter.ProfileDataFile.mass_labels",
    "رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_يكسبورت_كسف": "rainbow.agilent.masshunter.ProfileDataFile.export_csv",
    "رينبو_اجيلينت_ماسشونتير_بروفيل_بيانات_ملف_يكستراكت_تراسيس": "rainbow.agilent.masshunter.ProfileDataFile.extract_traces",
    "رينبو_اجيلينت_ماسشونتير_بين_إلى_جريد": "rainbow.agilent.masshunter.bin_to_grid",
    "رينبو_اجيلينت_ماسشونتير_ديكومبريس_ينتين_قائمة": "rainbow.agilent.masshunter.decompress_inten_list",
    "رينبو_اجيلينت_ماسشونتير_سيجمينت_هل_رل": "rainbow.agilent.masshunter.segment_is_rle",
    "رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف": "rainbow.agilent.masshunter.CentroidDataFile",
    "رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_إلى_كسفستر": "rainbow.agilent.masshunter.CentroidDataFile.to_csvstr",
    "رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_بلوت": "rainbow.agilent.masshunter.CentroidDataFile.plot",
    "رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_جلب_معلومات": "rainbow.agilent.masshunter.CentroidDataFile.get_info",
    "رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_سكان": "rainbow.agilent.masshunter.CentroidDataFile.scan",
    "رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_ماس_لابيلس": "rainbow.agilent.masshunter.CentroidDataFile.mass_labels",
    "رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_يكسبورت_كسف": "rainbow.agilent.masshunter.CentroidDataFile.export_csv",
    "رينبو_اجيلينت_ماسشونتير_سينترويد_بيانات_ملف_يكستراكت_تراسيس": "rainbow.agilent.masshunter.CentroidDataFile.extract_traces",
    "رينبو_اجيلينت_ماسشونتير_عدد_سكانس": "rainbow.agilent.masshunter.count_scans",
    "رينبو_اجيلينت_ماسشونتير_كاليبرات_مز": "rainbow.agilent.masshunter.calibrate_mz",
    "رينبو_اجيلينت_ماسشونتير_نوع_حجم": "rainbow.agilent.masshunter.type_size",
    "رينبو_اجيلينت_ميثود_اكويسيتيون_تيتشنيكوي": "rainbow.agilent.method.acquisition_technique",
    "رينبو_اجيلينت_ميثود_اكويسيتيون_موديس": "rainbow.agilent.method.acquisition_modes",
    "رينبو_اجيلينت_ميثود_بارس_ينجيكتيون_ميتاداتا": "rainbow.agilent.method.parse_injection_metadata",
    "رينبو_اجيلينت_ميثود_تاج_اكويسيتيون_موديس": "rainbow.agilent.method.tag_acquisition_modes",
    "رينبو_اجيلينت_ميثود_ديكود_نص": "rainbow.agilent.method.decode_text",
    "رينبو_اجيلينت_وبينلاب_اقرأ": "rainbow.agilent.openlab.read",
    "رينبو_اجيلينت_وبينلاب_اقرأ_ميتاداتا": "rainbow.agilent.openlab.read_metadata",
    "رينبو_اجيلينت_ينجيكتيون_بيكس": "rainbow.agilent.injection_peaks",
    "رينبو_اجيلينت_ينجيكتيون_ديرس": "rainbow.agilent.injection_dirs",
    "رينبو_اسم_إلى_اسم": "rainbow.asm.to_asm",
    "رينبو_اسم_إلى_اسم_نص": "rainbow.asm.to_asm_str",
    "رينبو_اسم_اسم_تيتشنيكوي": "rainbow.asm.asm_technique",
    "رينبو_اسم_بيكس_فروم_اسم": "rainbow.asm.peaks_from_asm",
    "رينبو_اسم_تسلسل_إلى_اسم": "rainbow.asm.sequence_to_asm",
    "رينبو_اسم_تسلسل_إلى_اسم_نص": "rainbow.asm.sequence_to_asm_str",
    "رينبو_اسم_تسلسل_فروم_اسم": "rainbow.asm.sequence_from_asm",
    "رينبو_اسم_تسلسل_يكسبورت_اسم": "rainbow.asm.sequence_export_asm",
    "رينبو_اسم_تسلسل_يكسبورت_اسم_بير_ينجيكتيون": "rainbow.asm.sequence_export_asm_per_injection",
    "رينبو_اسم_فروم_اسم": "rainbow.asm.from_asm",
    "رينبو_اسم_يسو_تيميستامب": "rainbow.asm.iso_timestamp",
    "رينبو_اسم_يكسبورت_اسم": "rainbow.asm.export_asm",
    "رينبو_اقرأ": "rainbow.read",
    "رينبو_اقرأ_تسلسل": "rainbow.read_sequence",
    "رينبو_اقرأ_ميتاداتا": "rainbow.read_metadata",
    "رينبو_داتاديريكتوري_بيانات_ديريكتوري": "rainbow.datadirectory.DataDirectory",
    "رينبو_داتاديريكتوري_بيانات_ديريكتوري_إلى_اسم": "rainbow.datadirectory.DataDirectory.to_asm",
    "رينبو_داتاديريكتوري_بيانات_ديريكتوري_بلوت": "rainbow.datadirectory.DataDirectory.plot",
    "رينبو_داتاديريكتوري_بيانات_ديريكتوري_جلب_ديتيكتور": "rainbow.datadirectory.DataDirectory.get_detector",
    "رينبو_داتاديريكتوري_بيانات_ديريكتوري_جلب_معلومات": "rainbow.datadirectory.DataDirectory.get_info",
    "رينبو_داتاديريكتوري_بيانات_ديريكتوري_جلب_ملف": "rainbow.datadirectory.DataDirectory.get_file",
    "رينبو_داتاديريكتوري_بيانات_ديريكتوري_قائمة_انالوج": "rainbow.datadirectory.DataDirectory.list_analog",
    "رينبو_داتاديريكتوري_بيانات_ديريكتوري_يكسبورت_اسم": "rainbow.datadirectory.DataDirectory.export_asm",
    "رينبو_داتاديريكتوري_بيانات_ديريكتوري_يكسبورت_كسف": "rainbow.datadirectory.DataDirectory.export_csv",
    "رينبو_داتاديريكتوري_بيانات_ديريكتوري_يكستراكت_تراسيس": "rainbow.datadirectory.DataDirectory.extract_traces",
    "رينبو_داتاسيكوينك_بيانات_تسلسل": "rainbow.datasequence.DataSequence",
    "رينبو_داتاسيكوينك_بيانات_تسلسل_إلى_اسم": "rainbow.datasequence.DataSequence.to_asm",
    "رينبو_داتاسيكوينك_بيانات_تسلسل_جلب_معلومات": "rainbow.datasequence.DataSequence.get_info",
    "رينبو_داتاسيكوينك_بيانات_تسلسل_جلب_ينجيكتيون": "rainbow.datasequence.DataSequence.get_injection",
    "رينبو_داتاسيكوينك_بيانات_تسلسل_يكسبورت_اسم": "rainbow.datasequence.DataSequence.export_asm",
    "رينبو_داتاسيكوينك_ينجيكتيون_نوت_فاوند": "rainbow.datasequence.InjectionNotFound",
    "رينبو_داتافيل_بيانات_ملف": "rainbow.datafile.DataFile",
    "رينبو_داتافيل_بيانات_ملف_إلى_كسفستر": "rainbow.datafile.DataFile.to_csvstr",
    "رينبو_داتافيل_بيانات_ملف_بلوت": "rainbow.datafile.DataFile.plot",
    "رينبو_داتافيل_بيانات_ملف_جلب_معلومات": "rainbow.datafile.DataFile.get_info",
    "رينبو_داتافيل_بيانات_ملف_يكسبورت_كسف": "rainbow.datafile.DataFile.export_csv",
    "رينبو_داتافيل_بيانات_ملف_يكستراكت_تراسيس": "rainbow.datafile.DataFile.extract_traces",
    "رينبو_ديبوج_تشيمستاتيون_نص_بارس": "rainbow.debug.chemstation_text.parse",
    "رينبو_ديبوج_تشيمستاتيون_نص_كانونيكال": "rainbow.debug.chemstation_text.canonical",
    "رينبو_ديبوج_تشيمستاتيون_نص_مطابقات": "rainbow.debug.chemstation_text.matches",
    "رينبو_ديبوج_تشيمستاتيون_هيدير_بارس": "rainbow.debug.chemstation_header.parse",
    "رينبو_ديبوج_تشيمستاتيون_هيدير_كانونيكال": "rainbow.debug.chemstation_header.canonical",
    "رينبو_ديبوج_تشيمستاتيون_هيدير_مطابقات": "rainbow.debug.chemstation_header.matches",
    "رينبو_ديبوج_دوتنيت_بارس": "rainbow.debug.dotnet.parse",
    "رينبو_ديبوج_دوتنيت_كانونيكال": "rainbow.debug.dotnet.canonical",
    "رينبو_ديبوج_دوتنيت_مطابقات": "rainbow.debug.dotnet.matches",
    "رينبو_ديبوج_ريج_بارس": "rainbow.debug.reg.parse",
    "رينبو_ديبوج_ريج_كانونيكال": "rainbow.debug.reg.canonical",
    "رينبو_ديبوج_ريج_مطابقات": "rainbow.debug.reg.matches",
    "رينبو_ديبوج_فيلدس": "rainbow.debug.fields",
    "رينبو_ديبوج_كسمل_بارس": "rainbow.debug.xml.parse",
    "رينبو_ديبوج_كسمل_كانونيكال": "rainbow.debug.xml.canonical",
    "رينبو_ديبوج_كسمل_مطابقات": "rainbow.debug.xml.matches",
    "رينبو_ديبوج_مزكسمل_بارس": "rainbow.debug.mzxml.parse",
    "رينبو_ديبوج_مزكسمل_كانونيكال": "rainbow.debug.mzxml.canonical",
    "رينبو_ديبوج_مزكسمل_مطابقات": "rainbow.debug.mzxml.matches",
    "رينبو_ديبوج_ميثود_بارس": "rainbow.debug.method.parse",
    "رينبو_ديبوج_ميثود_كانونيكال": "rainbow.debug.method.canonical",
    "رينبو_ديبوج_ميثود_مطابقات": "rainbow.debug.method.matches",
    "رينبو_ديبوج_واتيرس_هيدير_بارس": "rainbow.debug.waters_header.parse",
    "رينبو_ديبوج_واتيرس_هيدير_كانونيكال": "rainbow.debug.waters_header.canonical",
    "رينبو_ديبوج_واتيرس_هيدير_مطابقات": "rainbow.debug.waters_header.matches",
    "رينبو_ديبوج_واتيرس_ينف_بارس": "rainbow.debug.waters_inf.parse",
    "رينبو_ديبوج_واتيرس_ينف_كانونيكال": "rainbow.debug.waters_inf.canonical",
    "رينبو_ديبوج_واتيرس_ينف_مطابقات": "rainbow.debug.waters_inf.matches",
    "رينبو_ديبوج_ينسبيكت": "rainbow.debug.inspect",
    "رينبو_ديبوج_يني_بارس": "rainbow.debug.ini.parse",
    "رينبو_ديبوج_يني_كانونيكال": "rainbow.debug.ini.canonical",
    "رينبو_ديبوج_يني_مطابقات": "rainbow.debug.ini.matches",
    "رينبو_سنيف_فيندور": "rainbow.sniff_vendor",
    "رينبو_مز_ريسولوتيون": "rainbow.mz_resolution",
    "رينبو_واتيرس_اقرأ": "rainbow.waters.read",
    "رينبو_واتيرس_اقرأ_ميتاداتا": "rainbow.waters.read_metadata",
    "رينبو_واتيرس_ماسلينكس_بارس_انالوج": "rainbow.waters.masslynx.parse_analog",
    "رينبو_واتيرس_ماسلينكس_بارس_تشرودات": "rainbow.waters.masslynx.parse_chrodat",
    "رينبو_واتيرس_ماسلينكس_بارس_تشروينف": "rainbow.waters.masslynx.parse_chroinf",
    "رينبو_واتيرس_ماسلينكس_بارس_سبيكتروم": "rainbow.waters.masslynx.parse_spectrum",
    "رينبو_واتيرس_ماسلينكس_بارس_فونسيدكس": "rainbow.waters.masslynx.parse_funcidx",
    "رينبو_واتيرس_ماسلينكس_بارس_فونسينف": "rainbow.waters.masslynx.parse_funcinf",
    "رينبو_واتيرس_ماسلينكس_بارس_فونسينف_ق_3": "rainbow.waters.masslynx.parse_funcinf_q3",
    "رينبو_واتيرس_ماسلينكس_بارس_فونكتيون": "rainbow.waters.masslynx.parse_function",
    "رينبو_واتيرس_ماسلينكس_بارس_فونكدات_2": "rainbow.waters.masslynx.parse_funcdat2",
    "رينبو_واتيرس_ماسلينكس_بارس_فونكدات_4": "rainbow.waters.masslynx.parse_funcdat4",
    "رينبو_واتيرس_ماسلينكس_بارس_فونكدات_6": "rainbow.waters.masslynx.parse_funcdat6",
    "رينبو_واتيرس_ماسلينكس_بارس_فونكدات_8": "rainbow.waters.masslynx.parse_funcdat8",
    "رينبو_واتيرس_ماسلينكس_بارس_كومباوند_ناميس": "rainbow.waters.masslynx.parse_compound_names",
    "رينبو_واتيرس_ماسلينكس_بارس_ميتاداتا": "rainbow.waters.masslynx.parse_metadata",
    "رينبو_واتيرس_ماسلينكس_كالك_فراك": "rainbow.waters.masslynx.calc_frac",
    "رينبو_واتيرس_ماسلينكس_كاليبرات": "rainbow.waters.masslynx.calibrate",
}

RAINBOW_API_CONSTS = {
    "رينبو_اجيلينت_ماسشونتير_HRMS_MZ_FLOOR": "rainbow.agilent.masshunter.HRMS_MZ_FLOOR",
    "رينبو_اجيلينت_وبينلاب_UV_FIXED_POINT_SHIFT": "rainbow.agilent.openlab.UV_FIXED_POINT_SHIFT",
    "رينبو_ديبوج_تشيمستاتيون_نص_NAME": "rainbow.debug.chemstation_text.NAME",
    "رينبو_ديبوج_تشيمستاتيون_هيدير_NAME": "rainbow.debug.chemstation_header.NAME",
    "رينبو_ديبوج_دوتنيت_NAME": "rainbow.debug.dotnet.NAME",
    "رينبو_ديبوج_ريج_NAME": "rainbow.debug.reg.NAME",
    "رينبو_ديبوج_كسمل_NAME": "rainbow.debug.xml.NAME",
    "رينبو_ديبوج_مزكسمل_NAME": "rainbow.debug.mzxml.NAME",
    "رينبو_ديبوج_ميثود_NAME": "rainbow.debug.method.NAME",
    "رينبو_ديبوج_واتيرس_هيدير_NAME": "rainbow.debug.waters_header.NAME",
    "رينبو_ديبوج_واتيرس_ينف_NAME": "rainbow.debug.waters_inf.NAME",
    "رينبو_ديبوج_يني_NAME": "rainbow.debug.ini.NAME",
}

IMPORT_MODULES = ['rainbow', 'rainbow.agilent', 'rainbow.agilent.acaml', 'rainbow.agilent.chemstation', 'rainbow.agilent.masshunter', 'rainbow.agilent.method', 'rainbow.agilent.openlab', 'rainbow.agilent.sequence', 'rainbow.asm', 'rainbow.datadirectory', 'rainbow.datafile', 'rainbow.datasequence', 'rainbow.debug', 'rainbow.debug.chemstation_header', 'rainbow.debug.chemstation_text', 'rainbow.debug.dotnet', 'rainbow.debug.ini', 'rainbow.debug.method', 'rainbow.debug.mzxml', 'rainbow.debug.reg', 'rainbow.debug.waters_header', 'rainbow.debug.waters_inf', 'rainbow.debug.xml', 'rainbow.waters', 'rainbow.waters.masslynx']
IMPORT_CHECK = r"(?<![\w.])(?:rainbow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RAINBOW_API_HELP = [
    "# rainbow_api - مكتبة rainbow_api — مكتبة rainbow للغة APL للغة APL",
]

_RAINBOW_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rainbow_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RAINBOW_API_CONSTS:
        return RAINBOW_API_CONSTS[word]
    if word in RAINBOW_API_FUNCS:
        return RAINBOW_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RAINBOW_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RAINBOW_API_TOKEN.sub(_rainbow_api_replace, text)
