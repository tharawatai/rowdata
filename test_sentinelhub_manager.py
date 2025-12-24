"""
اختبارات Sentinel Hub Manager
"""

import os
import sys
from datetime import datetime, timedelta, UTC

# إصلاح مشكلة الترميز في Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from sentinelhub_manager import SentinelHubManager
from sentinelhub import BBox, CRS, DataCollection


def test_config_setup():
    """اختبار إعداد التكوين"""
    print("=" * 50)
    print("اختبار 1: إعداد التكوين")
    print("=" * 50)
    
    try:
        # استخدام المفاتيح من متغيرات البيئة أو القيم الافتراضية
        client_id = os.environ.get("SH_CLIENT_ID", "62a7c66a-609f-4c23-9d18-f30aed8b0b3a")
        client_secret = os.environ.get("SH_CLIENT_SECRET", "crlaMXUVfelTwoqoq7EZafx05A8tqnV9")
        
        manager = SentinelHubManager(client_id=client_id, client_secret=client_secret)
        print("✓ تم إعداد التكوين بنجاح")
        print(f"  Client ID: {manager.config.sh_client_id[:10]}...")
        return True, manager
    except Exception as e:
        print(f"✗ فشل إعداد التكوين: {e}")
        return False, None


def test_bbox_creation(manager: SentinelHubManager):
    """اختبار إنشاء BBox"""
    print("\n" + "=" * 50)
    print("اختبار 2: إنشاء BBox")
    print("=" * 50)
    
    try:
        # اختبار إنشاء من نقطة مركزية
        center_lat, center_lon = 16.096262640123683, 44.945392487064346
        bbox1 = manager.create_bbox_from_center(center_lat, center_lon, delta=0.02)
        print("✓ تم إنشاء BBox من نقطة مركزية")
        print(f"  BBox: {bbox1}")
        
        # اختبار إنشاء من إحداثيات مباشرة
        bbox2 = manager.create_bbox_from_coords(44.0, 15.0, 44.2, 15.2)
        print("✓ تم إنشاء BBox من إحداثيات مباشرة")
        print(f"  BBox: {bbox2}")
        
        return True, bbox1
    except Exception as e:
        print(f"✗ فشل إنشاء BBox: {e}")
        return False, None


def test_time_window(manager: SentinelHubManager):
    """اختبار الحصول على نافذة زمنية"""
    print("\n" + "=" * 50)
    print("اختبار 3: نافذة زمنية")
    print("=" * 50)
    
    try:
        # اختبار نافذة افتراضية (30 يوم)
        start, end = manager.get_time_window()
        print("✓ تم الحصول على نافذة زمنية افتراضية")
        print(f"  من: {start}")
        print(f"  إلى: {end}")
        
        # اختبار نافذة مخصصة
        start2, end2 = manager.get_time_window(days=7)
        print("✓ تم الحصول على نافذة زمنية مخصصة (7 أيام)")
        print(f"  من: {start2}")
        print(f"  إلى: {end2}")
        
        return True, (start, end)
    except Exception as e:
        print(f"✗ فشل الحصول على نافذة زمنية: {e}")
        return False, None


def test_search_images(manager: SentinelHubManager, bbox: BBox, time_interval: tuple):
    """اختبار البحث عن الصور"""
    print("\n" + "=" * 50)
    print("اختبار 4: البحث عن الصور (Catalog API)")
    print("=" * 50)
    
    try:
        images = manager.search_images(
            bbox=bbox,
            time_interval=time_interval,
            max_cloud_cover=40.0,
            limit=10
        )
        
        if images:
            print(f"✓ تم العثور على {len(images)} صورة")
            manager.print_image_info(images, limit=3)
            return True, images
        else:
            print("⚠ لم يتم العثور على صور في هذه المنطقة والفترة الزمنية")
            return True, []
    except Exception as e:
        print(f"✗ فشل البحث عن الصور: {e}")
        import traceback
        traceback.print_exc()
        return False, None


def test_get_best_image(manager: SentinelHubManager, bbox: BBox, time_interval: tuple):
    """اختبار الحصول على أفضل صورة"""
    print("\n" + "=" * 50)
    print("اختبار 5: الحصول على أفضل صورة")
    print("=" * 50)
    
    try:
        best_image = manager.get_best_image(
            bbox=bbox,
            time_interval=time_interval,
            max_cloud_cover=40.0
        )
        
        if best_image:
            print("✓ تم العثور على أفضل صورة")
            props = best_image.get("properties", {})
            print(f"  ID: {best_image.get('id')}")
            print(f"  التاريخ: {props.get('datetime')}")
            print(f"  نسبة السحب: {props.get('eo:cloud_cover')}%")
            return True, best_image
        else:
            print("⚠ لم يتم العثور على صور")
            return True, None
    except Exception as e:
        print(f"✗ فشل الحصول على أفضل صورة: {e}")
        return False, None


def test_evalscripts(manager: SentinelHubManager):
    """اختبار evalscripts"""
    print("\n" + "=" * 50)
    print("اختبار 6: Evalscripts")
    print("=" * 50)
    
    try:
        # اختبار True Color
        true_color = manager.get_true_color_evalscript()
        print("✓ تم الحصول على True Color evalscript")
        assert "B02" in true_color and "B03" in true_color and "B04" in true_color
        
        # اختبار NDVI
        ndvi = manager.get_ndvi_evalscript()
        print("✓ تم الحصول على NDVI evalscript")
        assert "B04" in ndvi and "B08" in ndvi
        
        # اختبار False Color
        false_color = manager.get_false_color_evalscript()
        print("✓ تم الحصول على False Color evalscript")
        assert "B03" in false_color and "B04" in false_color and "B08" in false_color
        
        return True
    except Exception as e:
        print(f"✗ فشل اختبار evalscripts: {e}")
        return False


def test_request_image(manager: SentinelHubManager, bbox: BBox, time_interval: tuple):
    """اختبار طلب صورة (Process API)"""
    print("\n" + "=" * 50)
    print("اختبار 7: طلب صورة (Process API)")
    print("=" * 50)
    print("ملاحظة: هذا الاختبار قد يستغرق وقتاً ويتطلب اتصال بالإنترنت")
    
    try:
        # اختبار True Color
        print("جاري طلب صورة True Color...")
        true_color_img = manager.get_true_color_image(
            bbox=bbox,
            time_interval=time_interval,
            size=(512, 512),  # حجم صغير للاختبار
            max_cloud_cover=0.4
        )
        
        if true_color_img is not None:
            print("✓ تم الحصول على صورة True Color")
            print(f"  الشكل: {true_color_img.shape}")
            print(f"  نوع البيانات: {true_color_img.dtype}")
            return True
        else:
            print("⚠ لم يتم الحصول على صورة (قد تكون المنطقة خارج التغطية أو لا توجد صور)")
            return True  # لا نعتبره فشل
    except Exception as e:
        print(f"✗ فشل طلب الصورة: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_new_features(manager: SentinelHubManager, bbox: BBox, time_interval: tuple, images: list):
    """اختبار الوظائف الجديدة"""
    print("\n" + "=" * 50)
    print("اختبار 8: الوظائف الجديدة")
    print("=" * 50)
    
    try:
        # اختبار get_image_metadata
        if images:
            print("اختبار استخراج معلومات الصورة...")
            metadata = manager.get_image_metadata(images[0])
            print("✓ تم استخراج معلومات الصورة")
            print(f"  ID: {metadata.get('id')}")
            print(f"  التاريخ: {metadata.get('datetime')}")
            print(f"  نسبة السحب: {metadata.get('cloud_cover')}%")
            print(f"  القمر الصناعي: {metadata.get('platform')}")
        else:
            print("⚠ لا توجد صور لاختبار استخراج المعلومات")
        
        # اختبار extract_image_properties
        if images:
            print("\nاختبار استخراج خصائص محددة...")
            props = manager.extract_image_properties(
                images[:3],
                ['id', 'datetime', 'cloud_cover', 'platform']
            )
            print(f"✓ تم استخراج خصائص {len(props)} صورة")
            for i, prop in enumerate(props[:2]):
                print(f"  صورة {i+1}: ID={prop.get('id')}, السحب={prop.get('cloud_cover')}%")
        
        # اختبار get_images_summary
        if images:
            print("\nاختبار الحصول على ملخص إحصائي...")
            summary = manager.get_images_summary(images)
            print("✓ تم الحصول على الملخص الإحصائي")
            print(f"  إجمالي الصور: {summary.get('total')}")
            if summary.get('cloud_cover', {}).get('avg') is not None:
                print(f"  متوسط السحب: {summary['cloud_cover']['avg']:.2f}%")
            if summary.get('date_range', {}).get('earliest'):
                print(f"  أقدم صورة: {summary['date_range']['earliest']}")
                print(f"  أحدث صورة: {summary['date_range']['latest']}")
        
        # اختبار search_images_advanced
        print("\nاختبار البحث المتقدم...")
        advanced_results = manager.search_images_advanced(
            bbox=bbox,
            time_interval=time_interval,
            max_cloud_cover=30.0,
            limit=5,
            sort_by='cloud_cover'
        )
        print(f"✓ تم البحث المتقدم، تم العثور على {len(advanced_results)} صورة")
        
        # اختبار get_collection_info
        print("\nاختبار معلومات المجموعة...")
        collection_info = manager.get_collection_info(DataCollection.SENTINEL2_L2A)
        if collection_info:
            print("✓ تم الحصول على معلومات المجموعة")
            print(f"  Collection ID: {collection_info.get('collection_id')}")
        
        return True
    except Exception as e:
        print(f"✗ فشل اختبار الوظائف الجديدة: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_all_tests():
    """تشغيل جميع الاختبارات"""
    print("\n" + "=" * 50)
    print("بدء تشغيل جميع الاختبارات")
    print("=" * 50 + "\n")
    
    results = []
    
    # اختبار 1: إعداد التكوين
    success, manager = test_config_setup()
    results.append(("إعداد التكوين", success))
    if not success:
        print("\n❌ فشل إعداد التكوين. لا يمكن متابعة الاختبارات الأخرى.")
        return
    
    # اختبار 2: إنشاء BBox
    success, bbox = test_bbox_creation(manager)
    results.append(("إنشاء BBox", success))
    if not success:
        bbox = manager.create_bbox_from_center(16.096262640123683, 44.945392487064346)
    
    # اختبار 3: نافذة زمنية
    success, time_interval = test_time_window(manager)
    results.append(("نافذة زمنية", success))
    if not success:
        time_interval = manager.get_time_window()
    
    # اختبار 4: البحث عن الصور
    success, images = test_search_images(manager, bbox, time_interval)
    results.append(("البحث عن الصور", success))
    if not images:
        images = []
    
    # اختبار 5: أفضل صورة
    success, best_image = test_get_best_image(manager, bbox, time_interval)
    results.append(("أفضل صورة", success))
    
    # اختبار 6: Evalscripts
    success = test_evalscripts(manager)
    results.append(("Evalscripts", success))
    
    # اختبار 7: طلب صورة (اختياري - قد يستغرق وقتاً)
    print("\nهل تريد تشغيل اختبار طلب الصورة؟ (قد يستغرق وقتاً)")
    print("للاختبار التلقائي، سيتم تخطي هذا الاختبار")
    # success = test_request_image(manager, bbox, time_interval)
    # results.append(("طلب صورة", success))
    
    # اختبار 8: الوظائف الجديدة
    success = test_new_features(manager, bbox, time_interval, images)
    results.append(("الوظائف الجديدة", success))
    
    # ملخص النتائج
    print("\n" + "=" * 50)
    print("ملخص النتائج")
    print("=" * 50)
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for test_name, success in results:
        status = "✓ نجح" if success else "✗ فشل"
        print(f"{status}: {test_name}")
    
    print(f"\nالنتيجة النهائية: {passed}/{total} اختبار نجح")
    
    if passed == total:
        print("🎉 جميع الاختبارات نجحت!")
    else:
        print("⚠ بعض الاختبارات فشلت")


if __name__ == "__main__":
    run_all_tests()

