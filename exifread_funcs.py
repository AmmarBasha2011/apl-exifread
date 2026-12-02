"""مولّد تلقائياً — مكتبة exifread لـ APL.

بيانات EXIF.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية exifread، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXIFREAD_FUNCS = {
    "إكسيف_ريد_بروسيس_ملف": "exifread.process_file",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع": "exifread.tags.fields.FieldType",
    "إكسيف_ريد_تاجس_ماكيرنوت_كانون_أضف_واحد": "exifread.tags.makernote.canon.add_one",
    "إكسيف_ريد_تاجس_ماكيرنوت_كانون_سوبتراكت_واحد": "exifread.tags.makernote.canon.subtract_one",
    "إكسيف_ريد_تاجس_ماكيرنوت_كانون_كونفيرت_تيمب": "exifread.tags.makernote.canon.convert_temp",
    "إكسيف_ريد_تاجس_ماكيرنوت_نيكون_يف_انحياز": "exifread.tags.makernote.nikon.ev_bias",
    "إكسيف_ريد_تاجس_ماكيرنوت_وليمبوس_سبيسيال_نمط": "exifread.tags.makernote.olympus.special_mode",
    "إكسيف_ريد_تاجس_نص_وتيلس_ماك_نص": "exifread.tags.str_utils.make_string",
    "إكسيف_ريد_تاجس_نص_وتيلس_ماك_نص_وك": "exifread.tags.str_utils.make_string_uc",
    "إكسيف_ريد_سيرياليز_كونفيرت_أنواع": "exifread.serialize.convert_types",
    "إكسيف_ريد_سيرياليز_كونفيرت_اسي": "exifread.serialize.convert_ascii",
    "إكسيف_ريد_سيرياليز_كونفيرت_بايتات": "exifread.serialize.convert_bytes",
    "إكسيف_ريد_سيرياليز_كونفيرت_بروبريتاري": "exifread.serialize.convert_proprietary",
    "إكسيف_ريد_سيرياليز_كونفيرت_راتيو": "exifread.serialize.convert_ratio",
    "إكسيف_ريد_سيرياليز_كونفيرت_نوميريك": "exifread.serialize.convert_numeric",
    "إكسيف_ريد_سيرياليز_كونفيرت_ونديفينيد": "exifread.serialize.convert_undefined",
    "إكسيف_ريد_كلي_جلب_ارجس": "exifread.cli.get_args",
    "إكسيف_ريد_كلي_شغّل_كلي": "exifread.cli.run_cli",
    "إكسيف_ريد_كلي_مين": "exifread.cli.main",
    "إكسيف_ريد_كور_جبيج_جد_جبيج_يكسيف": "exifread.core.jpeg.find_jpeg_exif",
    "إكسيف_ريد_كور_جد_يكسيف_جد_بنج_يكسيف": "exifread.core.find_exif.find_png_exif",
    "إكسيف_ريد_كور_جد_يكسيف_جد_تيف_يكسيف": "exifread.core.find_exif.find_tiff_exif",
    "إكسيف_ريد_كور_جد_يكسيف_جد_جكسل_يكسيف": "exifread.core.find_exif.find_jxl_exif",
    "إكسيف_ريد_كور_جد_يكسيف_جد_ويب_يكسيف": "exifread.core.find_exif.find_webp_exif",
    "إكسيف_ريد_كور_جد_يكسيف_جلب_ينديان_نص": "exifread.core.find_exif.get_endian_str",
    "إكسيف_ريد_كور_جد_يكسيف_ديتيرمين_نوع": "exifread.core.find_exif.determine_type",
    "إكسيف_ريد_كور_جكسل_JXL_يكسيف_فيندير": "exifread.core.jxl.JXLExifFinder",
    "إكسيف_ريد_كور_جكسل_JXL_يكسيف_فيندير_جد_يكسيف": "exifread.core.jxl.JXLExifFinder.find_exif",
    "إكسيف_ريد_كور_كسمب_جد_كسمب_بيانات": "exifread.core.xmp.find_xmp_data",
    "إكسيف_ريد_كور_كسمب_كسمب_بايتات_إلى_نص": "exifread.core.xmp.xmp_bytes_to_str",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير": "exifread.core.heic.HEICExifFinder",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_التالي_بوكس": "exifread.core.heic.HEICExifFinder.next_box",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_بارس_بوكس": "exifread.core.heic.HEICExifFinder.parse_box",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جد_يكسيف": "exifread.core.heic.HEICExifFinder.find_exif",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب": "exifread.core.heic.HEICExifFinder.get",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_16": "exifread.core.heic.HEICExifFinder.get16",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_32": "exifread.core.heic.HEICExifFinder.get32",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_64": "exifread.core.heic.HEICExifFinder.get64",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_بارسير": "exifread.core.heic.HEICExifFinder.get_parser",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_صحيح": "exifread.core.heic.HEICExifFinder.get_int",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_صحيح_4_كس_2": "exifread.core.heic.HEICExifFinder.get_int4x2",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_فول": "exifread.core.heic.HEICExifFinder.get_full",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_نص": "exifread.core.heic.HEICExifFinder.get_string",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_سكيب": "exifread.core.heic.HEICExifFinder.skip",
    "إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_يكسبيكت_بارس": "exifread.core.heic.HEICExifFinder.expect_parse",
    "إكسيف_ريد_كور_هيك_باد_حجم": "exifread.core.heic.BadSize",
    "إكسيف_ريد_كور_هيك_بوكس": "exifread.core.heic.Box",
    "إكسيف_ريد_كور_هيك_بوكس_ضبط_سيزيس": "exifread.core.heic.Box.set_sizes",
    "إكسيف_ريد_كور_هيك_بوكس_ضبط_فول": "exifread.core.heic.Box.set_full",
    "إكسيف_ريد_كور_هيك_بوكس_فيرسيون": "exifread.core.heic.BoxVersion",
    "إكسيف_ريد_كور_هيك_جد_هيك_تيف": "exifread.core.heic.find_heic_tiff",
    "إكسيف_ريد_كور_وتيلس_ورد": "exifread.core.utils.ord_",
    "إكسيف_ريد_كور_يفد_تاج_يفد_تاج": "exifread.core.ifd_tag.IfdTag",
    "إكسيف_ريد_كور_يكسيبتيونس_يكسيف_خطأ": "exifread.core.exceptions.ExifError",
    "إكسيف_ريد_كور_يكسيبتيونس_يكسيف_نوت_فاوند": "exifread.core.exceptions.ExifNotFound",
    "إكسيف_ريد_كور_يكسيبتيونس_ينفاليد_يكسيف": "exifread.core.exceptions.InvalidExif",
    "إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير": "exifread.core.exif_header.ExifHeader",
    "إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_بارس_كسمب": "exifread.core.exif_header.ExifHeader.parse_xmp",
    "إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_ديكود_ماكير_نوت": "exifread.core.exif_header.ExifHeader.decode_maker_note",
    "إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_س_2_ن": "exifread.core.exif_header.ExifHeader.s2n",
    "إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_فرّغ_يفد": "exifread.core.exif_header.ExifHeader.dump_ifd",
    "إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_قائمة_يفد": "exifread.core.exif_header.ExifHeader.list_ifd",
    "إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_ن_2_ب": "exifread.core.exif_header.ExifHeader.n2b",
    "إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_يكستراكت_تيف_ثومبنيل": "exifread.core.exif_header.ExifHeader.extract_tiff_thumbnail",
    "إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_يكستراكت_جبيج_ثومبنيل": "exifread.core.exif_header.ExifHeader.extract_jpeg_thumbnail",
    "إكسيف_ريد_وتيلس_جلب_جبس_كوردس": "exifread.utils.get_gps_coords",
    "إكسيف_ريد_وتيلس_راتيو": "exifread.utils.Ratio",
    "إكسيف_ريد_وتيلس_راتيو_ديسيمال": "exifread.utils.Ratio.decimal",
    "إكسيف_ريد_يكسيف_سجل_جلب_لوجير": "exifread.exif_log.get_logger",
    "إكسيف_ريد_يكسيف_سجل_سيتوب_لوجير": "exifread.exif_log.setup_logger",
    "إكسيف_ريد_يكسيف_سجل_فورماتير": "exifread.exif_log.Formatter",
    "إكسيف_ريد_يكسيف_سجل_فورماتير_فورمات": "exifread.exif_log.Formatter.format",
    "إكسيف_ريد_يكسيف_سجل_هاندلير": "exifread.exif_log.Handler",
}

EXIFREAD_CONSTS = {
    "إكسيف_ريد_افتراضي_STOP_TAG": "exifread.DEFAULT_STOP_TAG",
    "إكسيف_ريد_تاجس_افتراضي_STOP_TAG": "exifread.tags.DEFAULT_STOP_TAG",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_ASCII": "exifread.tags.fields.FieldType.ASCII",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_BYTE": "exifread.tags.fields.FieldType.BYTE",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_FLOAT_32": "exifread.tags.fields.FieldType.FLOAT_32",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_FLOAT_64": "exifread.tags.fields.FieldType.FLOAT_64",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_IFD": "exifread.tags.fields.FieldType.IFD",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_LONG": "exifread.tags.fields.FieldType.LONG",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_RATIO": "exifread.tags.fields.FieldType.RATIO",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_SHORT": "exifread.tags.fields.FieldType.SHORT",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_بروبريتاري": "exifread.tags.fields.FieldType.PROPRIETARY",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_سيجنيد_BYTE": "exifread.tags.fields.FieldType.SIGNED_BYTE",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_سيجنيد_LONG": "exifread.tags.fields.FieldType.SIGNED_LONG",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_سيجنيد_RATIO": "exifread.tags.fields.FieldType.SIGNED_RATIO",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_سيجنيد_SHORT": "exifread.tags.fields.FieldType.SIGNED_SHORT",
    "إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_ونديفينيد": "exifread.tags.fields.FieldType.UNDEFINED",
    "إكسيف_ريد_تاجس_ماكيرنوت_كانون_كاميرا_INFO_TAG_NAME": "exifread.tags.makernote.canon.CAMERA_INFO_TAG_NAME",
    "إكسيف_ريد_كور_يكسيف_هيدير_افتراضي_STOP_TAG": "exifread.core.exif_header.DEFAULT_STOP_TAG",
    "إكسيف_ريد_يكسيف_سجل_TEXT_BLUE": "exifread.exif_log.TEXT_BLUE",
    "إكسيف_ريد_يكسيف_سجل_TEXT_BOLD": "exifread.exif_log.TEXT_BOLD",
    "إكسيف_ريد_يكسيف_سجل_TEXT_CYAN": "exifread.exif_log.TEXT_CYAN",
    "إكسيف_ريد_يكسيف_سجل_TEXT_GREEN": "exifread.exif_log.TEXT_GREEN",
    "إكسيف_ريد_يكسيف_سجل_TEXT_RED": "exifread.exif_log.TEXT_RED",
    "إكسيف_ريد_يكسيف_سجل_TEXT_ماجينتا": "exifread.exif_log.TEXT_MAGENTA",
    "إكسيف_ريد_يكسيف_سجل_TEXT_نورمال": "exifread.exif_log.TEXT_NORMAL",
    "إكسيف_ريد_يكسيف_سجل_TEXT_يلو": "exifread.exif_log.TEXT_YELLOW",
}

IMPORT_MODULES = ['exifread', 'exifread.cli', 'exifread.core.exceptions', 'exifread.core.exif_header', 'exifread.core.find_exif', 'exifread.core.heic', 'exifread.core.ifd_tag', 'exifread.core.jpeg', 'exifread.core.jxl', 'exifread.core.utils', 'exifread.core.xmp', 'exifread.exif_log', 'exifread.serialize', 'exifread.tags', 'exifread.tags.fields', 'exifread.tags.makernote.canon', 'exifread.tags.makernote.nikon', 'exifread.tags.makernote.olympus', 'exifread.tags.str_utils', 'exifread.utils']
IMPORT_CHECK = r"(?<![\w.])(?:exifread)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXIFREAD_HELP = [
    "# exifread - بيانات EXIF",
]

_EXIFREAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _exifread_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXIFREAD_CONSTS:
        return EXIFREAD_CONSTS[word]
    if word in EXIFREAD_FUNCS:
        return EXIFREAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXIFREAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXIFREAD_TOKEN.sub(_exifread_replace, text)
