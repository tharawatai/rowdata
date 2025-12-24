"""
مثال على استخدام Sentinel Hub Manager
"""

import os
from sentinelhub_manager import SentinelHubManager
from sentinelhub import CRS

# إعداد المفاتيح (يمكن قراءتها من متغيرات البيئة)
CLIENT_ID = os.environ.get("SH_CLIENT_ID", "62a7c66a-609f-4c23-9d18-f30aed8b0b3a")
CLIENT_SECRET = os.environ.get("SH_CLIENT_SECRET", "crlaMXUVfelTwoqoq7EZafx05A8tqnV9")

# إنشاء مدير Sentinel Hub
manager = SentinelHubManager(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET
)

# إحداثيات المنطقة (اليمن)
center_lat, center_lon = 16.096262640123683, 44.945392487064346

# إنشاء BBox من نقطة مركزية
bbox = manager.create_bbox_from_center(
    center_lat=center_lat,
    center_lon=center_lon,
    delta=0.02  # حوالي 2.2 كم
)

# الحصول على نافذة زمنية (آخر 30 يوم)
time_interval = manager.get_time_window(days=30)

print(f"المنطقة: {bbox}")
print(f"الفترة الزمنية: {time_interval[0]} إلى {time_interval[1]}")

# البحث عن الصور المتاحة
print("\nجاري البحث عن الصور...")
images = manager.search_images(
    bbox=bbox,
    time_interval=time_interval,
    max_cloud_cover=40.0,
    limit=10
)

# عرض معلومات الصور
manager.print_image_info(images, limit=5)

# الحصول على أفضل صورة
if images:
    best_image = manager.get_best_image(
        bbox=bbox,
        time_interval=time_interval
    )
    
    if best_image:
        print("\n" + "="*50)
        print("أفضل صورة:")
        print(f"  ID: {best_image.get('id')}")
        print(f"  التاريخ: {best_image.get('properties', {}).get('datetime')}")
        print(f"  نسبة السحب: {best_image.get('properties', {}).get('eo:cloud_cover')}%")
        
        # طلب صورة True Color
        print("\nجاري طلب صورة True Color...")
        true_color_img = manager.get_true_color_image(
            bbox=bbox,
            time_interval=time_interval,
            size=(1024, 1024),
            max_cloud_cover=0.4
        )
        
        if true_color_img is not None:
            print("✓ تم الحصول على الصورة")
            print(f"  الشكل: {true_color_img.shape}")
            
            # عرض الصورة
            manager.show_image(
                true_color_img,
                title="Sentinel-2 True Color",
                save_path="true_color_image.png"
            )
        else:
            print("⚠ لم يتم الحصول على الصورة")
    else:
        print("⚠ لم يتم العثور على صور مناسبة")
else:
    print("⚠ لم يتم العثور على أي صور في هذه المنطقة والفترة الزمنية")






