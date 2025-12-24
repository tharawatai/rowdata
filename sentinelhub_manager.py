"""
Sentinel Hub Manager - مدير Sentinel Hub
كلاس متكامل لإدارة عمليات Sentinel Hub API
"""

import os
import json
from datetime import datetime, timedelta, UTC
from typing import Tuple, List, Dict, Optional, Any
import numpy as np
from PIL import Image
from io import BytesIO

# جعل matplotlib اختياري
try:
    import matplotlib.pyplot as plt
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    plt = None

from sentinelhub import (
    SHConfig, SentinelHubCatalog, SentinelHubRequest,
    DataCollection, BBox, CRS, MimeType
)


class SentinelHubManager:
    """كلاس لإدارة عمليات Sentinel Hub"""
    
    def __init__(
        self,
        client_id: Optional[str] = None,
        client_secret: Optional[str] = None,
        config: Optional[SHConfig] = None
    ):
        """
        تهيئة مدير Sentinel Hub
        
        Args:
            client_id: معرف العميل (إذا لم يتم توفيره، سيتم قراءته من متغيرات البيئة)
            client_secret: سر العميل (إذا لم يتم توفيره، سيتم قراءته من متغيرات البيئة)
            config: تكوين مخصص (اختياري)
        """
        self.config = config or self._setup_config(client_id, client_secret)
        self.catalog = SentinelHubCatalog(config=self.config)
        self.default_size = (1800, 1800)
        
    def _setup_config(
        self,
        client_id: Optional[str] = None,
        client_secret: Optional[str] = None
    ) -> SHConfig:
        """
        إعداد تكوين Sentinel Hub
        
        Args:
            client_id: معرف العميل
            client_secret: سر العميل
            
        Returns:
            كائن SHConfig
        """
        config = SHConfig()
        
        # محاولة قراءة من المعاملات أولاً
        if client_id:
            config.sh_client_id = client_id
        elif "SH_CLIENT_ID" in os.environ:
            config.sh_client_id = os.environ["SH_CLIENT_ID"]
        else:
            raise ValueError("يجب توفير client_id إما كمعامل أو في متغيرات البيئة")
        
        if client_secret:
            config.sh_client_secret = client_secret
        elif "SH_CLIENT_SECRET" in os.environ:
            config.sh_client_secret = os.environ["SH_CLIENT_SECRET"]
        else:
            raise ValueError("يجب توفير client_secret إما كمعامل أو في متغيرات البيئة")
        
        return config
    
    def create_bbox_from_center(
        self,
        center_lat: float,
        center_lon: float,
        delta: float = 0.02,
        crs: CRS = CRS.WGS84
    ) -> BBox:
        """
        إنشاء BBox من نقطة مركزية
        
        Args:
            center_lat: خط العرض المركزي
            center_lon: خط الطول المركزي
            delta: المسافة من المركز بالدرجات (افتراضي 0.02 ≈ 2.2 كم)
            crs: نظام الإحداثيات (افتراضي WGS84)
            
        Returns:
            كائن BBox
        """
        min_lon = center_lon - delta
        min_lat = center_lat - delta
        max_lon = center_lon + delta
        max_lat = center_lat + delta
        
        return BBox([min_lon, min_lat, max_lon, max_lat], crs=crs)
    
    def create_bbox_from_coords(
        self,
        min_lon: float,
        min_lat: float,
        max_lon: float,
        max_lat: float,
        crs: CRS = CRS.WGS84
    ) -> BBox:
        """
        إنشاء BBox من إحداثيات مباشرة
        
        Args:
            min_lon: الحد الأدنى لخط الطول
            min_lat: الحد الأدنى لخط العرض
            max_lon: الحد الأقصى لخط الطول
            max_lat: الحد الأقصى لخط العرض
            crs: نظام الإحداثيات (افتراضي WGS84)
            
        Returns:
            كائن BBox
        """
        return BBox([min_lon, min_lat, max_lon, max_lat], crs=crs)
    
    def get_time_window(
        self,
        days: int = 30,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> Tuple[str, str]:
        """
        الحصول على نافذة زمنية للبحث
        
        Args:
            days: عدد الأيام الماضية (افتراضي 30)
            start_date: تاريخ البداية (اختياري، بصيغة ISO)
            end_date: تاريخ النهاية (اختياري، بصيغة ISO)
            
        Returns:
            tuple من (start_date, end_date) بصيغة ISO
        """
        if start_date and end_date:
            return (start_date, end_date)
        
        today = datetime.now(UTC).date()
        if not end_date:
            end_date = today.isoformat()
        if not start_date:
            start_date = (today - timedelta(days=days)).isoformat()
        
        return (start_date, end_date)
    
    def search_images(
        self,
        bbox: BBox,
        time_interval: Tuple[str, str],
        data_collection: DataCollection = DataCollection.SENTINEL2_L2A,
        max_cloud_cover: float = 40.0,
        limit: int = 20,
        fields: Optional[Dict] = None
    ) -> List[Dict]:
        """
        البحث عن الصور المتاحة باستخدام Catalog API
        
        Args:
            bbox: منطقة البحث
            time_interval: الفترة الزمنية (start_date, end_date)
            data_collection: مجموعة البيانات (افتراضي SENTINEL2_L2A)
            max_cloud_cover: الحد الأقصى لنسبة السحب (افتراضي 40%)
            limit: الحد الأقصى لعدد النتائج (افتراضي 20)
            fields: الحقول المطلوبة (اختياري)
            
        Returns:
            قائمة بالصور المعثور عليها
        """
        if fields is None:
            fields = {
                "include": ["id", "properties.eo:cloud_cover", "properties.datetime"],
                "exclude": []
            }
        
        try:
            search_iterator = self.catalog.search(
                data_collection,  # positional argument
                bbox=bbox,
                time=time_interval,
                filter=f'eo:cloud_cover < {max_cloud_cover}',
                filter_lang='cql2-text',
                fields=fields,
                limit=limit
            )
            
            items = list(search_iterator)
            # ترتيب حسب نسبة السحب (الأقل سحباً أولاً)
            items_sorted = sorted(
                items,
                key=lambda i: i.get("properties", {}).get("eo:cloud_cover", 100)
            )
            
            return items_sorted
        except Exception as e:
            print(f"خطأ في البحث عن الصور: {e}")
            return []
    
    def get_best_image(
        self,
        bbox: BBox,
        time_interval: Tuple[str, str],
        data_collection: DataCollection = DataCollection.SENTINEL2_L2A,
        max_cloud_cover: float = 40.0
    ) -> Optional[Dict]:
        """
        الحصول على أفضل صورة (أقل نسبة سحب)
        
        Args:
            bbox: منطقة البحث
            time_interval: الفترة الزمنية
            data_collection: مجموعة البيانات
            max_cloud_cover: الحد الأقصى لنسبة السحب
            
        Returns:
            أفضل صورة أو None إذا لم يتم العثور على أي صورة
        """
        images = self.search_images(
            bbox=bbox,
            time_interval=time_interval,
            data_collection=data_collection,
            max_cloud_cover=max_cloud_cover,
            limit=1
        )
        
        return images[0] if images else None
    
    def request_image(
        self,
        evalscript: str,
        bbox: BBox,
        time_interval: Tuple[str, str],
        data_collection: DataCollection = DataCollection.SENTINEL2_L2A,
        size: Tuple[int, int] = None,
        max_cloud_cover: float = 0.4,
        mime_type: MimeType = MimeType.PNG
    ) -> Optional[np.ndarray]:
        """
        طلب صورة من Process API
        
        Args:
            evalscript: سكريبت المعالجة
            bbox: منطقة الصورة
            time_interval: الفترة الزمنية
            data_collection: مجموعة البيانات
            size: حجم الصورة (width, height)
            max_cloud_cover: الحد الأقصى لنسبة السحب (0.0-1.0)
            mime_type: نوع الملف
            
        Returns:
            مصفوفة numpy للصورة أو None في حالة الخطأ
        """
        if size is None:
            size = self.default_size
        
        try:
            request = SentinelHubRequest(
                evalscript=evalscript,
                input_data=[
                    SentinelHubRequest.input_data(
                        data_collection=data_collection,
                        time_interval=time_interval,
                        maxcc=max_cloud_cover
                    )
                ],
                responses=[SentinelHubRequest.output_response("default", mime_type)],
                bbox=bbox,
                size=size,
                config=self.config
            )
            
            result = request.get_data()[0]
            return result
        except Exception as e:
            print(f"خطأ في طلب الصورة: {e}")
            return None
    
    def show_image(
        self,
        image_array: np.ndarray,
        title: str = "",
        cmap: Optional[str] = None,
        vmin: Optional[float] = None,
        vmax: Optional[float] = None,
        figsize: Tuple[int, int] = (10, 10),
        save_path: Optional[str] = None
    ) -> None:
        """
        عرض صورة
        
        Args:
            image_array: مصفوفة الصورة
            title: عنوان الصورة
            cmap: خريطة الألوان (للمصفوفات أحادية البعد)
            vmin: القيمة الدنيا للعرض
            vmax: القيمة العليا للعرض
            figsize: حجم الشكل
            save_path: مسار حفظ الصورة (اختياري)
        """
        if not MATPLOTLIB_AVAILABLE:
            raise ImportError(
                "matplotlib غير مثبت. يرجى تثبيته باستخدام: pip install matplotlib"
            )
        
        plt.figure(figsize=figsize)
        
        if image_array.ndim == 3 and image_array.shape[2] in [3, 4]:
            # صورة ملونة (RGB/RGBA)
            plt.imshow(image_array)
        else:
            # صورة أحادية البعد
            plt.imshow(image_array, cmap=cmap, vmin=vmin, vmax=vmax)
            plt.colorbar()
        
        plt.title(title)
        plt.axis("off")
        
        if save_path:
            plt.savefig(save_path, bbox_inches='tight', dpi=150)
            print(f"تم حفظ الصورة في: {save_path}")
        
        plt.show()
    
    def get_true_color_evalscript(self) -> str:
        """
        الحصول على evalscript لصورة True Color
        
        Returns:
            سكريبت True Color
        """
        return """
//VERSION=3
function setup() {
  return {
    input: ["B02","B03","B04"],
    output: { bands: 3 }
  };
}
function evaluatePixel(sample) {
  return [sample.B04, sample.B03, sample.B02];
}
"""
    
    def get_ndvi_evalscript(self) -> str:
        """
        الحصول على evalscript لحساب NDVI
        
        Returns:
            سكريبت NDVI
        """
        return """
//VERSION=3
function setup() {
  return {
    input: ["B04", "B08"],
    output: { bands: 1 }
  };
}
function evaluatePixel(sample) {
  let ndvi = (sample.B08 - sample.B04) / (sample.B08 + sample.B04);
  return [ndvi];
}
"""
    
    def get_false_color_evalscript(self) -> str:
        """
        الحصول على evalscript لصورة False Color (NIR-Red-Green)
        
        Returns:
            سكريبت False Color
        """
        return """
//VERSION=3
function setup() {
  return {
    input: ["B03","B04","B08"],
    output: { bands: 3 }
  };
}
function evaluatePixel(sample) {
  return [sample.B08, sample.B04, sample.B03];
}
"""
    
    def get_true_color_image(
        self,
        bbox: BBox,
        time_interval: Tuple[str, str],
        size: Tuple[int, int] = None,
        max_cloud_cover: float = 0.4
    ) -> Optional[np.ndarray]:
        """
        الحصول على صورة True Color
        
        Args:
            bbox: منطقة الصورة
            time_interval: الفترة الزمنية
            size: حجم الصورة
            max_cloud_cover: الحد الأقصى لنسبة السحب
            
        Returns:
            مصفوفة numpy للصورة
        """
        evalscript = self.get_true_color_evalscript()
        return self.request_image(
            evalscript=evalscript,
            bbox=bbox,
            time_interval=time_interval,
            size=size,
            max_cloud_cover=max_cloud_cover
        )
    
    def get_ndvi_image(
        self,
        bbox: BBox,
        time_interval: Tuple[str, str],
        size: Tuple[int, int] = None,
        max_cloud_cover: float = 0.4
    ) -> Optional[np.ndarray]:
        """
        الحصول على صورة NDVI
        
        Args:
            bbox: منطقة الصورة
            time_interval: الفترة الزمنية
            size: حجم الصورة
            max_cloud_cover: الحد الأقصى لنسبة السحب
            
        Returns:
            مصفوفة numpy للصورة
        """
        evalscript = self.get_ndvi_evalscript()
        return self.request_image(
            evalscript=evalscript,
            bbox=bbox,
            time_interval=time_interval,
            size=size,
            max_cloud_cover=max_cloud_cover
        )
    
    def get_false_color_image(
        self,
        bbox: BBox,
        time_interval: Tuple[str, str],
        size: Tuple[int, int] = None,
        max_cloud_cover: float = 0.4
    ) -> Optional[np.ndarray]:
        """
        الحصول على صورة False Color
        
        Args:
            bbox: منطقة الصورة
            time_interval: الفترة الزمنية
            size: حجم الصورة
            max_cloud_cover: الحد الأقصى لنسبة السحب
            
        Returns:
            مصفوفة numpy للصورة
        """
        evalscript = self.get_false_color_evalscript()
        return self.request_image(
            evalscript=evalscript,
            bbox=bbox,
            time_interval=time_interval,
            size=size,
            max_cloud_cover=max_cloud_cover
        )
    
    def search_images_with_polygon(
        self,
        polygon: Any,  # shapely.geometry.Polygon or GeoJSON dict
        time_interval: Tuple[str, str],
        data_collection: DataCollection = DataCollection.SENTINEL2_L2A,
        max_cloud_cover: float = 40.0,
        limit: int = 20,
        fields: Optional[Dict] = None
    ) -> List[Dict]:
        """
        البحث عن الصور باستخدام Polygon بدلاً من BBox
        
        Args:
            polygon: شكل Polygon (shapely أو GeoJSON)
            time_interval: الفترة الزمنية (start_date, end_date)
            data_collection: مجموعة البيانات
            max_cloud_cover: الحد الأقصى لنسبة السحب
            limit: الحد الأقصى لعدد النتائج
            fields: الحقول المطلوبة
            
        Returns:
            قائمة بالصور المعثور عليها
        """
        if fields is None:
            fields = {
                "include": ["id", "properties.eo:cloud_cover", "properties.datetime"],
                "exclude": []
            }
        
        try:
            search_iterator = self.catalog.search(
                data_collection,
                geometry=polygon,
                time=time_interval,
                filter=f'eo:cloud_cover < {max_cloud_cover}',
                filter_lang='cql2-text',
                fields=fields,
                limit=limit
            )
            
            items = list(search_iterator)
            items_sorted = sorted(
                items,
                key=lambda i: i.get("properties", {}).get("eo:cloud_cover", 100)
            )
            
            return items_sorted
        except Exception as e:
            print(f"خطأ في البحث عن الصور باستخدام Polygon: {e}")
            return []
    
    def get_collection_info(self, data_collection: DataCollection) -> Optional[Dict]:
        """
        الحصول على معلومات مجموعة البيانات
        
        Args:
            data_collection: مجموعة البيانات
            
        Returns:
            معلومات المجموعة أو None في حالة الخطأ
        """
        try:
            # استخدام Catalog API للحصول على معلومات المجموعة
            # ملاحظة: قد يتطلب هذا استخدام API مباشر
            collection_id = data_collection.value if hasattr(data_collection, 'value') else str(data_collection)
            return {
                "collection_id": collection_id,
                "name": str(data_collection),
                "description": f"معلومات عن مجموعة البيانات {collection_id}"
            }
        except Exception as e:
            print(f"خطأ في الحصول على معلومات المجموعة: {e}")
            return None
    
    def get_image_metadata(self, image: Dict) -> Dict[str, Any]:
        """
        استخراج جميع المعلومات المتاحة من صورة
        
        Args:
            image: كائن الصورة من نتائج البحث
            
        Returns:
            قاموس بجميع المعلومات المستخرجة
        """
        metadata = {
            "id": image.get("id"),
            "collection": image.get("collection"),
            "type": image.get("type"),
            "bbox": image.get("bbox"),
            "geometry": image.get("geometry"),
        }
        
        props = image.get("properties", {})
        
        # معلومات أساسية
        metadata["datetime"] = props.get("datetime")
        metadata["platform"] = props.get("platform")
        metadata["mission"] = props.get("mission")
        
        # معلومات السحب والجودة
        metadata["cloud_cover"] = props.get("eo:cloud_cover")
        metadata["quality"] = props.get("eo:quality")
        
        # معلومات المعالجة
        metadata["processing_level"] = props.get("processing:level")
        metadata["processing_time"] = props.get("processing:time")
        metadata["version"] = props.get("version")
        
        # معلومات طيفية
        metadata["bands"] = props.get("eo:bands", [])
        metadata["gsd"] = props.get("eo:gsd")  # Ground Sample Distance
        
        # معلومات مكانية
        metadata["epsg"] = props.get("proj:epsg")
        metadata["crs"] = props.get("proj:crs")
        
        # معلومات المدار
        metadata["orbit"] = props.get("orbit")
        metadata["orbit_direction"] = props.get("orbit:direction")
        
        # روابط
        metadata["links"] = image.get("links", [])
        metadata["assets"] = image.get("assets", {})
        
        return metadata
    
    def extract_image_properties(
        self,
        images: List[Dict],
        properties: List[str]
    ) -> List[Dict[str, Any]]:
        """
        استخراج خصائص محددة من قائمة الصور
        
        Args:
            images: قائمة الصور
            properties: قائمة الخصائص المطلوبة (مثل ['id', 'datetime', 'cloud_cover'])
            
        Returns:
            قائمة بقواميس تحتوي على الخصائص المطلوبة فقط
        """
        extracted = []
        
        for image in images:
            item = {}
            props = image.get("properties", {})
            
            for prop in properties:
                if prop == "id":
                    item[prop] = image.get("id")
                elif prop == "bbox":
                    item[prop] = image.get("bbox")
                elif prop == "geometry":
                    item[prop] = image.get("geometry")
                elif prop == "collection":
                    item[prop] = image.get("collection")
                elif prop == "datetime":
                    item[prop] = props.get("datetime")
                elif prop == "cloud_cover":
                    item[prop] = props.get("eo:cloud_cover")
                elif prop == "platform":
                    item[prop] = props.get("platform")
                elif prop == "bands":
                    item[prop] = props.get("eo:bands", [])
                elif prop == "gsd":
                    item[prop] = props.get("eo:gsd")
                elif prop == "orbit":
                    item[prop] = props.get("orbit")
                else:
                    # محاولة الحصول من properties مباشرة
                    item[prop] = props.get(prop)
            
            extracted.append(item)
        
        return extracted
    
    def search_images_advanced(
        self,
        bbox: Optional[BBox] = None,
        polygon: Optional[Any] = None,
        time_interval: Optional[Tuple[str, str]] = None,
        data_collection: DataCollection = DataCollection.SENTINEL2_L2A,
        custom_filter: Optional[str] = None,
        max_cloud_cover: Optional[float] = None,
        min_cloud_cover: Optional[float] = None,
        limit: int = 20,
        fields: Optional[Dict] = None,
        sort_by: Optional[str] = None
    ) -> List[Dict]:
        """
        بحث متقدم عن الصور مع خيارات إضافية
        
        Args:
            bbox: منطقة البحث (BBox)
            polygon: شكل Polygon (بديل لـ BBox)
            time_interval: الفترة الزمنية
            data_collection: مجموعة البيانات
            custom_filter: فلتر مخصص بصيغة CQL2
            max_cloud_cover: الحد الأقصى لنسبة السحب
            min_cloud_cover: الحد الأدنى لنسبة السحب
            limit: الحد الأقصى لعدد النتائج
            fields: الحقول المطلوبة
            sort_by: طريقة الترتيب ('cloud_cover', 'datetime')
            
        Returns:
            قائمة بالصور المعثور عليها
        """
        if fields is None:
            fields = {
                "include": [
                    "id",
                    "properties.eo:cloud_cover",
                    "properties.datetime",
                    "properties.platform",
                    "properties.eo:bands",
                    "bbox"
                ],
                "exclude": []
            }
        
        # بناء الفلتر
        filters = []
        if custom_filter:
            filters.append(custom_filter)
        elif max_cloud_cover is not None or min_cloud_cover is not None:
            if max_cloud_cover is not None and min_cloud_cover is not None:
                filter_str = f'eo:cloud_cover >= {min_cloud_cover} AND eo:cloud_cover < {max_cloud_cover}'
            elif max_cloud_cover is not None:
                filter_str = f'eo:cloud_cover < {max_cloud_cover}'
            else:
                filter_str = f'eo:cloud_cover >= {min_cloud_cover}'
            filters.append(filter_str)
        else:
            if max_cloud_cover is None:
                max_cloud_cover = 100.0
            filters.append(f'eo:cloud_cover < {max_cloud_cover}')
        
        combined_filter = ' AND '.join(filters) if len(filters) > 1 else filters[0] if filters else None
        
        try:
            # data_collection يجب أن يكون positional argument
            search_kwargs = {
                "time": time_interval,
                "filter": combined_filter,
                "filter_lang": 'cql2-text',
                "fields": fields,
                "limit": limit
            }
            
            if bbox:
                search_kwargs["bbox"] = bbox
            elif polygon:
                search_kwargs["geometry"] = polygon
            
            search_iterator = self.catalog.search(data_collection, **search_kwargs)
            items = list(search_iterator)
            
            # الترتيب
            if sort_by == 'cloud_cover':
                items = sorted(
                    items,
                    key=lambda i: i.get("properties", {}).get("eo:cloud_cover", 100)
                )
            elif sort_by == 'datetime':
                items = sorted(
                    items,
                    key=lambda i: i.get("properties", {}).get("datetime", ""),
                    reverse=True
                )
            else:
                # افتراضي: ترتيب حسب السحب
                items = sorted(
                    items,
                    key=lambda i: i.get("properties", {}).get("eo:cloud_cover", 100)
                )
            
            return items
        except Exception as e:
            print(f"خطأ في البحث المتقدم: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def get_images_summary(
        self,
        images: List[Dict]
    ) -> Dict[str, Any]:
        """
        الحصول على ملخص إحصائي للصور
        
        Args:
            images: قائمة الصور
            
        Returns:
            قاموس يحتوي على إحصائيات
        """
        if not images:
            return {
                "total": 0,
                "message": "لا توجد صور"
            }
        
        cloud_covers = [
            img.get("properties", {}).get("eo:cloud_cover", 0)
            for img in images
            if img.get("properties", {}).get("eo:cloud_cover") is not None
        ]
        
        platforms = [
            img.get("properties", {}).get("platform", "غير معروف")
            for img in images
        ]
        
        dates = [
            img.get("properties", {}).get("datetime")
            for img in images
            if img.get("properties", {}).get("datetime")
        ]
        
        summary = {
            "total": len(images),
            "cloud_cover": {
                "min": min(cloud_covers) if cloud_covers else None,
                "max": max(cloud_covers) if cloud_covers else None,
                "avg": sum(cloud_covers) / len(cloud_covers) if cloud_covers else None
            },
            "platforms": {
                platform: platforms.count(platform)
                for platform in set(platforms)
            },
            "date_range": {
                "earliest": min(dates) if dates else None,
                "latest": max(dates) if dates else None
            }
        }
        
        return summary
    
    def print_image_info(self, images: List[Dict], limit: int = 5) -> None:
        """
        طباعة معلومات الصور
        
        Args:
            images: قائمة الصور
            limit: عدد الصور للعرض
        """
        print(f"عدد الصور المعثور عليها: {len(images)}")
        
        for i, img in enumerate(images[:limit]):
            props = img.get("properties", {})
            img_id = img.get("id", "غير معروف")
            date = props.get("datetime", "غير معروف")
            clouds = props.get("eo:cloud_cover", "غير معروف")
            
            print(f"{i+1}. ID={img_id}")
            print(f"   التاريخ: {date}")
            print(f"   نسبة السحب: {clouds}%")
            print()
        
        if images:
            best = images[0]
            print(f"أفضل صورة:")
            print(f"  ID: {best.get('id')}")
            print(f"  التاريخ: {best.get('properties', {}).get('datetime')}")
            print(f"  نسبة السحب: {best.get('properties', {}).get('eo:cloud_cover')}%")

