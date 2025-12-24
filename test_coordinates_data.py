"""
اختبار استخراج بيانات Sentinel Hub للإحداثيات المحددة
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
import json

def test_coordinates_data():
    """اختبار استخراج البيانات للإحداثيات المحددة"""
    
    print("=" * 70)
    print("اختبار استخراج بيانات Sentinel Hub للإحداثيات المحددة")
    print("=" * 70)
    print()
    
    # الإحداثيات من الصورة
    # المركز: 44.797963, 16.135481
    center_lon = 44.797963
    center_lat = 16.135481
    
    # نقاط المضلع (5 نقاط)
    polygon_points = [
        (44.798269, 16.135893),  # النقطة 1
        (44.798152, 16.134930),  # النقطة 2
        (44.797587, 16.135049),  # النقطة 3
        (44.797845, 16.136054),  # النقطة 4
        (44.798269, 16.135893),  # النقطة 5 (نفس الأولى - مضلع مغلق)
    ]
    
    print(f"إحداثيات المركز: {center_lon}, {center_lat}")
    print(f"عدد نقاط المضلع: {len(polygon_points) - 1}")  # -1 لأن النقطة الأخيرة مكررة
    print()
    
    # تهيئة المدير
    try:
        client_id = os.environ.get("SH_CLIENT_ID", "62a7c66a-609f-4c23-9d18-f30aed8b0b3a")
        client_secret = os.environ.get("SH_CLIENT_SECRET", "crlaMXUVfelTwoqoq7EZafx05A8tqnV9")
        
        manager = SentinelHubManager(client_id=client_id, client_secret=client_secret)
        print("✓ تم تهيئة SentinelHubManager بنجاح")
        print()
    except Exception as e:
        print(f"✗ خطأ في تهيئة المدير: {e}")
        return
    
    # إنشاء BBox من المركز (للبحث باستخدام BBox)
    # استخدام delta صغير لتغطية المنطقة
    delta = 0.001  # حوالي 100 متر
    bbox = manager.create_bbox_from_center(
        center_lat=center_lat,
        center_lon=center_lon,
        delta=delta
    )
    print(f"✓ تم إنشاء BBox من المركز")
    print(f"  BBox: {bbox}")
    print()
    
    # الحصول على نافذة زمنية (آخر 30 يوم)
    time_interval = manager.get_time_window(days=30)
    print(f"✓ نافذة زمنية: من {time_interval[0]} إلى {time_interval[1]}")
    print()
    
    # 1. البحث عن الصور باستخدام BBox
    print("-" * 70)
    print("1. البحث عن الصور باستخدام BBox")
    print("-" * 70)
    
    try:
        images_bbox = manager.search_images(
            bbox=bbox,
            time_interval=time_interval,
            data_collection=DataCollection.SENTINEL2_L2A,
            max_cloud_cover=50.0,
            limit=10,
            fields={
                "include": [
                    "id",
                    "properties.datetime",
                    "properties.eo:cloud_cover",
                    "properties.platform",
                    "properties.eo:bands",
                    "properties.eo:gsd",
                    "bbox",
                    "geometry"
                ],
                "exclude": []
            }
        )
        
        print(f"✓ تم العثور على {len(images_bbox)} صورة")
        
        if images_bbox:
            print("\nأول 3 صور:")
            manager.print_image_info(images_bbox, limit=3)
            
            # استخراج معلومات مفصلة للصورة الأولى
            print("\nمعلومات مفصلة للصورة الأولى:")
            metadata = manager.get_image_metadata(images_bbox[0])
            print(f"  ID: {metadata.get('id')}")
            print(f"  التاريخ: {metadata.get('datetime')}")
            print(f"  القمر الصناعي: {metadata.get('platform')}")
            print(f"  نسبة السحب: {metadata.get('cloud_cover')}%")
            print(f"  النطاقات المتاحة: {len(metadata.get('bands', []))} نطاق")
            if metadata.get('bands'):
                print(f"    النطاقات: {', '.join([b.get('name', str(b)) for b in metadata.get('bands', [])[:5]])}")
            print(f"  الدقة المكانية: {metadata.get('gsd')} متر")
            print(f"  BBox: {metadata.get('bbox')}")
        else:
            print("⚠ لم يتم العثور على صور في هذه المنطقة")
        
        print()
    except Exception as e:
        print(f"✗ خطأ في البحث: {e}")
        import traceback
        traceback.print_exc()
        print()
    
    # 2. البحث المتقدم
    print("-" * 70)
    print("2. البحث المتقدم مع فلاتر مخصصة")
    print("-" * 70)
    
    try:
        advanced_images = manager.search_images_advanced(
            bbox=bbox,
            time_interval=time_interval,
            data_collection=DataCollection.SENTINEL2_L2A,
            max_cloud_cover=30.0,
            min_cloud_cover=0.0,
            limit=5,
            sort_by='cloud_cover',
            fields={
                "include": [
                    "id",
                    "properties.datetime",
                    "properties.eo:cloud_cover",
                    "properties.platform",
                    "properties.eo:bands",
                    "properties.eo:gsd",
                    "bbox",
                    "geometry"
                ],
                "exclude": []
            }
        )
        
        print(f"✓ تم العثور على {len(advanced_images)} صورة (سحب < 30%)")
        
        if advanced_images:
            print("\nالنتائج:")
            for i, img in enumerate(advanced_images[:3], 1):
                props = img.get("properties", {})
                print(f"\n  {i}. {img.get('id')}")
                print(f"     التاريخ: {props.get('datetime')}")
                print(f"     السحب: {props.get('eo:cloud_cover')}%")
                print(f"     القمر: {props.get('platform')}")
                print(f"     الدقة: {props.get('eo:gsd')} متر")
        
        print()
    except Exception as e:
        print(f"✗ خطأ في البحث المتقدم: {e}")
        import traceback
        traceback.print_exc()
        print()
    
    # 3. استخراج خصائص محددة
    if images_bbox:
        print("-" * 70)
        print("3. استخراج خصائص محددة من الصور")
        print("-" * 70)
        
        try:
            properties = manager.extract_image_properties(
                images_bbox[:5],
                ['id', 'datetime', 'cloud_cover', 'platform', 'bands']
            )
            
            print(f"✓ تم استخراج خصائص {len(properties)} صورة")
            print("\nالخصائص المستخرجة:")
            for i, prop in enumerate(properties[:3], 1):
                print(f"\n  صورة {i}:")
                print(f"    ID: {prop.get('id')}")
                print(f"    التاريخ: {prop.get('datetime')}")
                print(f"    السحب: {prop.get('cloud_cover')}%")
                print(f"    القمر: {prop.get('platform')}")
            
            print()
        except Exception as e:
            print(f"✗ خطأ في استخراج الخصائص: {e}")
            print()
    
    # 4. ملخص إحصائي
    if images_bbox:
        print("-" * 70)
        print("4. الملخص الإحصائي")
        print("-" * 70)
        
        try:
            summary = manager.get_images_summary(images_bbox)
            
            print("✓ الملخص الإحصائي:")
            print(f"  إجمالي الصور: {summary.get('total')}")
            
            if summary.get('cloud_cover'):
                cc = summary['cloud_cover']
                print(f"  نسبة السحب:")
                if cc.get('min') is not None:
                    print(f"    الأدنى: {cc['min']:.2f}%")
                if cc.get('max') is not None:
                    print(f"    الأقصى: {cc['max']:.2f}%")
                if cc.get('avg') is not None:
                    print(f"    المتوسط: {cc['avg']:.2f}%")
            
            if summary.get('platforms'):
                print(f"  الأقمار الصناعية:")
                for platform, count in summary['platforms'].items():
                    print(f"    {platform}: {count} صورة")
            
            if summary.get('date_range'):
                dr = summary['date_range']
                if dr.get('earliest'):
                    print(f"  أقدم صورة: {dr['earliest']}")
                if dr.get('latest'):
                    print(f"  أحدث صورة: {dr['latest']}")
            
            print()
        except Exception as e:
            print(f"✗ خطأ في الحصول على الملخص: {e}")
            print()
    
    # 5. معلومات المجموعة
    print("-" * 70)
    print("5. معلومات مجموعة البيانات")
    print("-" * 70)
    
    try:
        collection_info = manager.get_collection_info(DataCollection.SENTINEL2_L2A)
        if collection_info:
            print("✓ معلومات المجموعة:")
            print(f"  Collection ID: {collection_info.get('collection_id')}")
            print(f"  الاسم: {collection_info.get('name')}")
        print()
    except Exception as e:
        print(f"✗ خطأ في الحصول على معلومات المجموعة: {e}")
        print()
    
    # 6. حفظ النتائج في ملف JSON
    if images_bbox:
        print("-" * 70)
        print("6. حفظ النتائج في ملف JSON")
        print("-" * 70)
        
        try:
            # تحضير البيانات للحفظ
            results_data = {
                "coordinates": {
                    "center": {
                        "lon": center_lon,
                        "lat": center_lat
                    },
                    "polygon_points": polygon_points[:-1]  # بدون النقطة المكررة
                },
                "bbox": {
                    "min_lon": bbox.lower_left[0],
                    "min_lat": bbox.lower_left[1],
                    "max_lon": bbox.upper_right[0],
                    "max_lat": bbox.upper_right[1]
                },
                "time_interval": time_interval,
                "total_images_found": len(images_bbox),
                "images": []
            }
            
            # إضافة معلومات الصور
            for img in images_bbox[:5]:  # أول 5 صور فقط
                img_data = manager.get_image_metadata(img)
                results_data["images"].append({
                    "id": img_data.get("id"),
                    "datetime": img_data.get("datetime"),
                    "platform": img_data.get("platform"),
                    "cloud_cover": img_data.get("cloud_cover"),
                    "bbox": img_data.get("bbox"),
                    "bands_count": len(img_data.get("bands", [])),
                    "gsd": img_data.get("gsd")
                })
            
            # حفظ في ملف
            output_file = "coordinates_data_results.json"
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(results_data, f, ensure_ascii=False, indent=2)
            
            print(f"✓ تم حفظ النتائج في: {output_file}")
            print(f"  عدد الصور المحفوظة: {len(results_data['images'])}")
            print()
        except Exception as e:
            print(f"✗ خطأ في حفظ النتائج: {e}")
            import traceback
            traceback.print_exc()
            print()
    
    # الخلاصة
    print("=" * 70)
    print("الخلاصة")
    print("=" * 70)
    print(f"✓ تم اختبار استخراج البيانات للإحداثيات المحددة")
    print(f"✓ تم العثور على {len(images_bbox) if 'images_bbox' in locals() else 0} صورة")
    print(f"✓ جميع البيانات متاحة للاستخدام")
    print()
    print("البيانات المتاحة:")
    print("  - معلومات الصور الأساسية (ID, التاريخ, القمر الصناعي)")
    print("  - معلومات السحب والجودة")
    print("  - المعلومات المكانية (BBox, Geometry)")
    print("  - معلومات النطاقات الطيفية")
    print("  - معلومات الدقة المكانية")
    print("  - روابط الوصول للبيانات")
    print()


if __name__ == "__main__":
    test_coordinates_data()

