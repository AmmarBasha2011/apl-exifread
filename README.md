# مكتبة exifread للغة APL

بيانات EXIF. كلمات عربية للغة APL تلف حزمة Python الحقيقية `exifread`.

## التثبيت

```
عمار مكتبة تحميل exifread
```

أو من داخل مشروعك:

```apl
استورد exifread
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `exifread`، فلازم تكون متسطبة:

```
pip install ExifRead
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 73، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إكسيف_ريد_بروسيس_ملف` | `exifread.process_file` | دالة |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع` | `exifread.tags.fields.FieldType` | دالة |
| `إكسيف_ريد_تاجس_ماكيرنوت_كانون_أضف_واحد` | `exifread.tags.makernote.canon.add_one` | دالة |
| `إكسيف_ريد_تاجس_ماكيرنوت_كانون_سوبتراكت_واحد` | `exifread.tags.makernote.canon.subtract_one` | دالة |
| `إكسيف_ريد_تاجس_ماكيرنوت_كانون_كونفيرت_تيمب` | `exifread.tags.makernote.canon.convert_temp` | دالة |
| `إكسيف_ريد_تاجس_ماكيرنوت_نيكون_يف_انحياز` | `exifread.tags.makernote.nikon.ev_bias` | دالة |
| `إكسيف_ريد_تاجس_ماكيرنوت_وليمبوس_سبيسيال_نمط` | `exifread.tags.makernote.olympus.special_mode` | دالة |
| `إكسيف_ريد_تاجس_نص_وتيلس_ماك_نص` | `exifread.tags.str_utils.make_string` | دالة |
| `إكسيف_ريد_تاجس_نص_وتيلس_ماك_نص_وك` | `exifread.tags.str_utils.make_string_uc` | دالة |
| `إكسيف_ريد_سيرياليز_كونفيرت_أنواع` | `exifread.serialize.convert_types` | دالة |
| `إكسيف_ريد_سيرياليز_كونفيرت_اسي` | `exifread.serialize.convert_ascii` | دالة |
| `إكسيف_ريد_سيرياليز_كونفيرت_بايتات` | `exifread.serialize.convert_bytes` | دالة |
| `إكسيف_ريد_سيرياليز_كونفيرت_بروبريتاري` | `exifread.serialize.convert_proprietary` | دالة |
| `إكسيف_ريد_سيرياليز_كونفيرت_راتيو` | `exifread.serialize.convert_ratio` | دالة |
| `إكسيف_ريد_سيرياليز_كونفيرت_نوميريك` | `exifread.serialize.convert_numeric` | دالة |
| `إكسيف_ريد_سيرياليز_كونفيرت_ونديفينيد` | `exifread.serialize.convert_undefined` | دالة |
| `إكسيف_ريد_كلي_جلب_ارجس` | `exifread.cli.get_args` | دالة |
| `إكسيف_ريد_كلي_شغّل_كلي` | `exifread.cli.run_cli` | دالة |
| `إكسيف_ريد_كلي_مين` | `exifread.cli.main` | دالة |
| `إكسيف_ريد_كور_جبيج_جد_جبيج_يكسيف` | `exifread.core.jpeg.find_jpeg_exif` | دالة |
| `إكسيف_ريد_كور_جد_يكسيف_جد_بنج_يكسيف` | `exifread.core.find_exif.find_png_exif` | دالة |
| `إكسيف_ريد_كور_جد_يكسيف_جد_تيف_يكسيف` | `exifread.core.find_exif.find_tiff_exif` | دالة |
| `إكسيف_ريد_كور_جد_يكسيف_جد_جكسل_يكسيف` | `exifread.core.find_exif.find_jxl_exif` | دالة |
| `إكسيف_ريد_كور_جد_يكسيف_جد_ويب_يكسيف` | `exifread.core.find_exif.find_webp_exif` | دالة |
| `إكسيف_ريد_كور_جد_يكسيف_جلب_ينديان_نص` | `exifread.core.find_exif.get_endian_str` | دالة |
| `إكسيف_ريد_كور_جد_يكسيف_ديتيرمين_نوع` | `exifread.core.find_exif.determine_type` | دالة |
| `إكسيف_ريد_كور_جكسل_JXL_يكسيف_فيندير` | `exifread.core.jxl.JXLExifFinder` | دالة |
| `إكسيف_ريد_كور_جكسل_JXL_يكسيف_فيندير_جد_يكسيف` | `exifread.core.jxl.JXLExifFinder.find_exif` | دالة |
| `إكسيف_ريد_كور_كسمب_جد_كسمب_بيانات` | `exifread.core.xmp.find_xmp_data` | دالة |
| `إكسيف_ريد_كور_كسمب_كسمب_بايتات_إلى_نص` | `exifread.core.xmp.xmp_bytes_to_str` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير` | `exifread.core.heic.HEICExifFinder` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_التالي_بوكس` | `exifread.core.heic.HEICExifFinder.next_box` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_بارس_بوكس` | `exifread.core.heic.HEICExifFinder.parse_box` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جد_يكسيف` | `exifread.core.heic.HEICExifFinder.find_exif` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب` | `exifread.core.heic.HEICExifFinder.get` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_16` | `exifread.core.heic.HEICExifFinder.get16` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_32` | `exifread.core.heic.HEICExifFinder.get32` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_64` | `exifread.core.heic.HEICExifFinder.get64` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_بارسير` | `exifread.core.heic.HEICExifFinder.get_parser` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_صحيح` | `exifread.core.heic.HEICExifFinder.get_int` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_صحيح_4_كس_2` | `exifread.core.heic.HEICExifFinder.get_int4x2` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_فول` | `exifread.core.heic.HEICExifFinder.get_full` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_جلب_نص` | `exifread.core.heic.HEICExifFinder.get_string` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_سكيب` | `exifread.core.heic.HEICExifFinder.skip` | دالة |
| `إكسيف_ريد_كور_هيك_HEIC_يكسيف_فيندير_يكسبيكت_بارس` | `exifread.core.heic.HEICExifFinder.expect_parse` | دالة |
| `إكسيف_ريد_كور_هيك_باد_حجم` | `exifread.core.heic.BadSize` | دالة |
| `إكسيف_ريد_كور_هيك_بوكس` | `exifread.core.heic.Box` | دالة |
| `إكسيف_ريد_كور_هيك_بوكس_ضبط_سيزيس` | `exifread.core.heic.Box.set_sizes` | دالة |
| `إكسيف_ريد_كور_هيك_بوكس_ضبط_فول` | `exifread.core.heic.Box.set_full` | دالة |
| `إكسيف_ريد_كور_هيك_بوكس_فيرسيون` | `exifread.core.heic.BoxVersion` | دالة |
| `إكسيف_ريد_كور_هيك_جد_هيك_تيف` | `exifread.core.heic.find_heic_tiff` | دالة |
| `إكسيف_ريد_كور_وتيلس_ورد` | `exifread.core.utils.ord_` | دالة |
| `إكسيف_ريد_كور_يفد_تاج_يفد_تاج` | `exifread.core.ifd_tag.IfdTag` | دالة |
| `إكسيف_ريد_كور_يكسيبتيونس_يكسيف_خطأ` | `exifread.core.exceptions.ExifError` | دالة |
| `إكسيف_ريد_كور_يكسيبتيونس_يكسيف_نوت_فاوند` | `exifread.core.exceptions.ExifNotFound` | دالة |
| `إكسيف_ريد_كور_يكسيبتيونس_ينفاليد_يكسيف` | `exifread.core.exceptions.InvalidExif` | دالة |
| `إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير` | `exifread.core.exif_header.ExifHeader` | دالة |
| `إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_بارس_كسمب` | `exifread.core.exif_header.ExifHeader.parse_xmp` | دالة |
| `إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_ديكود_ماكير_نوت` | `exifread.core.exif_header.ExifHeader.decode_maker_note` | دالة |
| `إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_س_2_ن` | `exifread.core.exif_header.ExifHeader.s2n` | دالة |
| `إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_فرّغ_يفد` | `exifread.core.exif_header.ExifHeader.dump_ifd` | دالة |
| `إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_قائمة_يفد` | `exifread.core.exif_header.ExifHeader.list_ifd` | دالة |
| `إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_ن_2_ب` | `exifread.core.exif_header.ExifHeader.n2b` | دالة |
| `إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_يكستراكت_تيف_ثومبنيل` | `exifread.core.exif_header.ExifHeader.extract_tiff_thumbnail` | دالة |
| `إكسيف_ريد_كور_يكسيف_هيدير_يكسيف_هيدير_يكستراكت_جبيج_ثومبنيل` | `exifread.core.exif_header.ExifHeader.extract_jpeg_thumbnail` | دالة |
| `إكسيف_ريد_وتيلس_جلب_جبس_كوردس` | `exifread.utils.get_gps_coords` | دالة |
| `إكسيف_ريد_وتيلس_راتيو` | `exifread.utils.Ratio` | دالة |
| `إكسيف_ريد_وتيلس_راتيو_ديسيمال` | `exifread.utils.Ratio.decimal` | دالة |
| `إكسيف_ريد_يكسيف_سجل_جلب_لوجير` | `exifread.exif_log.get_logger` | دالة |
| `إكسيف_ريد_يكسيف_سجل_سيتوب_لوجير` | `exifread.exif_log.setup_logger` | دالة |
| `إكسيف_ريد_يكسيف_سجل_فورماتير` | `exifread.exif_log.Formatter` | دالة |
| `إكسيف_ريد_يكسيف_سجل_فورماتير_فورمات` | `exifread.exif_log.Formatter.format` | دالة |
| `إكسيف_ريد_يكسيف_سجل_هاندلير` | `exifread.exif_log.Handler` | دالة |
| `إكسيف_ريد_افتراضي_STOP_TAG` | `exifread.DEFAULT_STOP_TAG` | ثابت |
| `إكسيف_ريد_تاجس_افتراضي_STOP_TAG` | `exifread.tags.DEFAULT_STOP_TAG` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_ASCII` | `exifread.tags.fields.FieldType.ASCII` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_BYTE` | `exifread.tags.fields.FieldType.BYTE` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_FLOAT_32` | `exifread.tags.fields.FieldType.FLOAT_32` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_FLOAT_64` | `exifread.tags.fields.FieldType.FLOAT_64` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_IFD` | `exifread.tags.fields.FieldType.IFD` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_LONG` | `exifread.tags.fields.FieldType.LONG` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_RATIO` | `exifread.tags.fields.FieldType.RATIO` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_SHORT` | `exifread.tags.fields.FieldType.SHORT` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_بروبريتاري` | `exifread.tags.fields.FieldType.PROPRIETARY` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_سيجنيد_BYTE` | `exifread.tags.fields.FieldType.SIGNED_BYTE` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_سيجنيد_LONG` | `exifread.tags.fields.FieldType.SIGNED_LONG` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_سيجنيد_RATIO` | `exifread.tags.fields.FieldType.SIGNED_RATIO` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_سيجنيد_SHORT` | `exifread.tags.fields.FieldType.SIGNED_SHORT` | ثابت |
| `إكسيف_ريد_تاجس_فيلدس_فيلد_نوع_ونديفينيد` | `exifread.tags.fields.FieldType.UNDEFINED` | ثابت |
| `إكسيف_ريد_تاجس_ماكيرنوت_كانون_كاميرا_INFO_TAG_NAME` | `exifread.tags.makernote.canon.CAMERA_INFO_TAG_NAME` | ثابت |
| `إكسيف_ريد_كور_يكسيف_هيدير_افتراضي_STOP_TAG` | `exifread.core.exif_header.DEFAULT_STOP_TAG` | ثابت |
| `إكسيف_ريد_يكسيف_سجل_TEXT_BLUE` | `exifread.exif_log.TEXT_BLUE` | ثابت |
| `إكسيف_ريد_يكسيف_سجل_TEXT_BOLD` | `exifread.exif_log.TEXT_BOLD` | ثابت |
| `إكسيف_ريد_يكسيف_سجل_TEXT_CYAN` | `exifread.exif_log.TEXT_CYAN` | ثابت |
| `إكسيف_ريد_يكسيف_سجل_TEXT_GREEN` | `exifread.exif_log.TEXT_GREEN` | ثابت |
| `إكسيف_ريد_يكسيف_سجل_TEXT_RED` | `exifread.exif_log.TEXT_RED` | ثابت |
| `إكسيف_ريد_يكسيف_سجل_TEXT_ماجينتا` | `exifread.exif_log.TEXT_MAGENTA` | ثابت |
| `إكسيف_ريد_يكسيف_سجل_TEXT_نورمال` | `exifread.exif_log.TEXT_NORMAL` | ثابت |
| `إكسيف_ريد_يكسيف_سجل_TEXT_يلو` | `exifread.exif_log.TEXT_YELLOW` | ثابت |
