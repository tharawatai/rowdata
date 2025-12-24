# Sentinel Hub Manager

مدير متكامل لاستخدام Sentinel Hub API لاسترجاع ومعالجة صور الأقمار الصناعية Sentinel-2.

## المميزات

- ✅ كلاس منظم يحتوي على جميع الوظائف
- ✅ دوال منفصلة لكل عملية
- ✅ دعم البحث عن الصور (Catalog API)
- ✅ دعم طلب الصور (Process API)
- ✅ دعم True Color, NDVI, False Color
- ✅ معالجة الأخطاء
- ✅ اختبارات شاملة

## التثبيت

1. تثبيت المكتبات المطلوبة:
```bash
pip install -r requirements.txt
```

2. إعداد المفاتيح:
   - انسخ `env_example.txt` إلى `.env` (أو استخدم متغيرات البيئة)
   - أدخل مفاتيح Sentinel Hub الخاصة بك

## الاستخدام

### مثال أساسي

```python
from sentinelhub_manager import SentinelHubManager

# إنشاء المدير
manager = SentinelHubManager(
    client_id="your_client_id",
    client_secret="your_client_secret"
)

# إنشاء BBox من نقطة مركزية
bbox = manager.create_bbox_from_center(
    center_lat=16.096,
    center_lon=44.945,
    delta=0.02  # حوالي 2.2 كم
)

# الحصول على نافذة زمنية
time_interval = manager.get_time_window(days=30)

# البحث عن الصور
images = manager.search_images(
    bbox=bbox,
    time_interval=time_interval,
    max_cloud_cover=40.0
)

# عرض معلومات الصور
manager.print_image_info(images)

# الحصول على صورة True Color
true_color_img = manager.get_true_color_image(
    bbox=bbox,
    time_interval=time_interval
)

# عرض الصورة
manager.show_image(true_color_img, title="True Color")
```

## الدوال المتاحة

### إعداد وإعدادات
- `__init__()` - تهيئة المدير
- `_setup_config()` - إعداد التكوين

### إدارة BBox
- `create_bbox_from_center()` - إنشاء BBox من نقطة مركزية
- `create_bbox_from_coords()` - إنشاء BBox من إحداثيات مباشرة

### إدارة الوقت
- `get_time_window()` - الحصول على نافذة زمنية

### Catalog API
- `search_images()` - البحث عن الصور المتاحة
- `get_best_image()` - الحصول على أفضل صورة (أقل سحب)
- `print_image_info()` - طباعة معلومات الصور

### Process API
- `request_image()` - طلب صورة من Process API
- `get_true_color_image()` - الحصول على صورة True Color
- `get_ndvi_image()` - الحصول على صورة NDVI
- `get_false_color_image()` - الحصول على صورة False Color

### Evalscripts
- `get_true_color_evalscript()` - سكريبت True Color
- `get_ndvi_evalscript()` - سكريبت NDVI
- `get_false_color_evalscript()` - سكريبت False Color

### عرض الصور
- `show_image()` - عرض صورة باستخدام matplotlib

## الاختبارات

تشغيل جميع الاختبارات:

```bash
python test_sentinelhub_manager.py
```

## الملفات

- `sentinelhub_manager.py` - الكلاس الرئيسي
- `test_sentinelhub_manager.py` - ملف الاختبارات
- `example_usage.py` - أمثلة على الاستخدام
- `requirements.txt` - المكتبات المطلوبة
- `env_example.txt` - مثال على ملف المفاتيح

## ملاحظات

- تأكد من تثبيت `matplotlib` لعرض الصور
- قد يستغرق طلب الصور بعض الوقت حسب حجم المنطقة
- تأكد من صحة المفاتيح قبل الاستخدام

## الترخيص

هذا المشروع مفتوح المصدر.






