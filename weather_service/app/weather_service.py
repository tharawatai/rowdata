"""
Weather Service - خدمة الطقس
كلاس متكامل لإدارة بيانات الطقس من OpenWeatherMap API
"""

import os
import requests
import math
from datetime import datetime, timezone, timedelta
from typing import Dict, List, Optional, Tuple, Any, Union
from PIL import Image
import numpy as np

# جعل matplotlib اختياري
try:
    import matplotlib.pyplot as plt
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    plt = None


class WeatherService:
    """كلاس لإدارة بيانات الطقس من OpenWeatherMap API"""
    
    BASE_URL_CURRENT = "https://api.openweathermap.org/data/2.5/weather"
    BASE_URL_FORECAST = "https://api.openweathermap.org/data/2.5/forecast"
    BASE_URL_ONECALL = "https://api.openweathermap.org/data/3.0/onecall"
    BASE_URL_TILE = "https://tile.openweathermap.org/map"
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        default_language: str = "ar",
        default_units: str = "metric",
        default_timezone: Optional[timezone] = None
    ):
        """
        تهيئة خدمة الطقس
        
        Args:
            api_key: مفتاح OpenWeather API (إذا لم يتم توفيره، سيتم قراءته من متغيرات البيئة)
            default_language: اللغة الافتراضية (افتراضي: "ar")
            default_units: وحدة القياس الافتراضية (metric, imperial, kelvin)
            default_timezone: المنطقة الزمنية الافتراضية (افتراضي: UTC+3 لليمن)
        """
        self.api_key = api_key or os.environ.get("OPENWEATHER_API_KEY")
        if not self.api_key:
            raise ValueError("يجب توفير api_key إما كمعامل أو في متغيرات البيئة OPENWEATHER_API_KEY")
        
        self.default_language = default_language
        self.default_units = default_units
        self.default_timezone = default_timezone or timezone(timedelta(hours=3))  # UTC+3 لليمن
    
    # ==================== الطقس الحالي ====================
    
    def get_current_weather(
        self,
        lat: float,
        lon: float,
        units: Optional[str] = None,
        language: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        الحصول على بيانات الطقس الحالي لموقع محدد
        
        Args:
            lat: خط العرض
            lon: خط الطول
            units: وحدة القياس (metric, imperial, kelvin)
            language: لغة الوصف (ar, en, etc.)
            
        Returns:
            قاموس يحتوي على بيانات الطقس الحالي
        """
        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.api_key,
            "units": units or self.default_units,
            "lang": language or self.default_language
        }
        
        try:
            response = requests.get(self.BASE_URL_CURRENT, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"خطأ في جلب بيانات الطقس الحالي: {e}")
            return {}
    
    def get_current_weather_formatted(
        self,
        lat: float,
        lon: float,
        units: Optional[str] = None,
        language: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        الحصول على بيانات الطقس الحالي بصيغة منظمة ومنسقة
        
        Args:
            lat: خط العرض
            lon: خط الطول
            units: وحدة القياس
            language: اللغة
            
        Returns:
            قاموس منظم ببيانات الطقس
        """
        raw_data = self.get_current_weather(lat, lon, units, language)
        if not raw_data:
            return {}
        
        main = raw_data.get("main", {})
        weather = raw_data.get("weather", [{}])[0]
        wind = raw_data.get("wind", {})
        sys = raw_data.get("sys", {})
        
        # تحويل timestamps إلى datetime
        sunrise_ts = sys.get("sunrise")
        sunset_ts = sys.get("sunset")
        sunrise = datetime.fromtimestamp(sunrise_ts, self.default_timezone) if sunrise_ts else None
        sunset = datetime.fromtimestamp(sunset_ts, self.default_timezone) if sunset_ts else None
        
        formatted = {
            "location": {
                "lat": raw_data.get("coord", {}).get("lat"),
                "lon": raw_data.get("coord", {}).get("lon"),
                "city": raw_data.get("name"),
                "country": sys.get("country")
            },
            "temperature": {
                "current": main.get("temp"),
                "feels_like": main.get("feels_like"),
                "min": main.get("temp_min"),
                "max": main.get("temp_max")
            },
            "humidity": main.get("humidity"),  # %
            "pressure": main.get("pressure"),  # hPa
            "visibility": raw_data.get("visibility"),  # متر
            "wind": {
                "speed": wind.get("speed"),  # م/ث
                "direction": wind.get("deg"),  # درجة
                "gust": wind.get("gust")  # سرعة الرياح القصوى
            },
            "weather": {
                "main": weather.get("main"),
                "description": weather.get("description"),
                "icon": weather.get("icon")
            },
            "clouds": raw_data.get("clouds", {}).get("all"),  # %
            "rain": {
                "1h": raw_data.get("rain", {}).get("1h", 0.0),  # mm
                "3h": raw_data.get("rain", {}).get("3h", 0.0)  # mm
            },
            "snow": {
                "1h": raw_data.get("snow", {}).get("1h", 0.0),  # mm
                "3h": raw_data.get("snow", {}).get("3h", 0.0)  # mm
            },
            "sun": {
                "sunrise": sunrise.isoformat() if sunrise else None,
                "sunset": sunset.isoformat() if sunset else None
            },
            "datetime": datetime.fromtimestamp(
                raw_data.get("dt", 0),
                self.default_timezone
            ).isoformat() if raw_data.get("dt") else None
        }
        
        return formatted
    
    # ==================== التوقعات (Forecast) ====================
    
    def get_forecast(
        self,
        lat: float,
        lon: float,
        units: Optional[str] = None,
        language: Optional[str] = None,
        cnt: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        الحصول على توقعات الطقس لـ 5 أيام (كل 3 ساعات)
        
        Args:
            lat: خط العرض
            lon: خط الطول
            units: وحدة القياس
            language: اللغة
            cnt: عدد الفترات (افتراضي: كل الفترات المتاحة ~40)
            
        Returns:
            قاموس يحتوي على التوقعات
        """
        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.api_key,
            "units": units or self.default_units,
            "lang": language or self.default_language
        }
        
        if cnt:
            params["cnt"] = cnt
        
        try:
            response = requests.get(self.BASE_URL_FORECAST, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"خطأ في جلب التوقعات: {e}")
            return {}
    
    def get_forecast_formatted(
        self,
        lat: float,
        lon: float,
        units: Optional[str] = None,
        language: Optional[str] = None,
        limit: Optional[int] = None
    ) -> List[Dict[str, Any]]:
        """
        الحصول على التوقعات بصيغة منظمة
        
        Args:
            lat: خط العرض
            lon: خط الطول
            units: وحدة القياس
            language: اللغة
            limit: الحد الأقصى لعدد الفترات (افتراضي: كل الفترات)
            
        Returns:
            قائمة ببيانات التوقعات المنظمة
        """
        raw_data = self.get_forecast(lat, lon, units, language)
        if not raw_data or "list" not in raw_data:
            return []
        
        forecast_list = raw_data.get("list", [])
        if limit:
            forecast_list = forecast_list[:limit]
        
        formatted_list = []
        for item in forecast_list:
            main = item.get("main", {})
            weather = item.get("weather", [{}])[0]
            wind = item.get("wind", {})
            clouds = item.get("clouds", {})
            rain = item.get("rain", {})
            snow = item.get("snow", {})
            
            formatted_item = {
                "datetime": datetime.fromtimestamp(
                    item.get("dt", 0),
                    self.default_timezone
                ).isoformat() if item.get("dt") else None,
                "temperature": {
                    "current": main.get("temp"),
                    "feels_like": main.get("feels_like"),
                    "min": main.get("temp_min"),
                    "max": main.get("temp_max")
                },
                "pressure": main.get("pressure"),  # hPa
                "humidity": main.get("humidity"),  # %
                "weather": {
                    "main": weather.get("main"),
                    "description": weather.get("description"),
                    "icon": weather.get("icon")
                },
                "clouds": clouds.get("all"),  # %
                "wind": {
                    "speed": wind.get("speed"),  # م/ث
                    "direction": wind.get("deg"),  # درجة
                    "gust": wind.get("gust")
                },
                "visibility": item.get("visibility"),  # متر
                "precipitation": {
                    "probability": item.get("pop", 0) * 100,  # % (0-100)
                    "rain_3h": rain.get("3h", 0.0) if rain else 0.0,  # mm
                    "snow_3h": snow.get("3h", 0.0) if snow else 0.0  # mm
                }
            }
            formatted_list.append(formatted_item)
        
        return formatted_list
    
    # ==================== OneCall API (توقعات شاملة) ====================
    
    def get_onecall(
        self,
        lat: float,
        lon: float,
        units: Optional[str] = None,
        language: Optional[str] = None,
        exclude: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        الحصول على بيانات شاملة للطقس (OneCall API)
        يشمل: الطقس الحالي، ساعاتي، يومي، تنبيهات
        
        Args:
            lat: خط العرض
            lon: خط الطول
            units: وحدة القياس
            language: اللغة
            exclude: قائمة البيانات المستثناة (current, minutely, hourly, daily, alerts)
            
        Returns:
            قاموس يحتوي على جميع بيانات OneCall
        """
        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.api_key,
            "units": units or self.default_units,
            "lang": language or self.default_language
        }
        
        if exclude:
            params["exclude"] = ",".join(exclude)
        
        try:
            response = requests.get(self.BASE_URL_ONECALL, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"خطأ في جلب بيانات OneCall: {e}")
            return {}
    
    def get_daily_forecast(
        self,
        lat: float,
        lon: float,
        units: Optional[str] = None,
        language: Optional[str] = None,
        days: int = 8
    ) -> List[Dict[str, Any]]:
        """
        الحصول على التوقعات اليومية (حتى 8 أيام)
        
        Args:
            lat: خط العرض
            lon: خط الطول
            units: وحدة القياس
            language: اللغة
            days: عدد الأيام (1-8)
            
        Returns:
            قائمة بالتوقعات اليومية
        """
        onecall_data = self.get_onecall(lat, lon, units, language, exclude=["current", "minutely", "hourly", "alerts"])
        if not onecall_data or "daily" not in onecall_data:
            return []
        
        daily_list = onecall_data.get("daily", [])[:days]
        formatted_list = []
        
        for day in daily_list:
            temp = day.get("temp", {})
            feels_like = day.get("feels_like", {})
            weather = day.get("weather", [{}])[0]
            
            formatted_day = {
                "date": datetime.fromtimestamp(
                    day.get("dt", 0),
                    self.default_timezone
                ).date().isoformat() if day.get("dt") else None,
                "datetime": datetime.fromtimestamp(
                    day.get("dt", 0),
                    self.default_timezone
                ).isoformat() if day.get("dt") else None,
                "temperature": {
                    "day": temp.get("day"),
                    "min": temp.get("min"),
                    "max": temp.get("max"),
                    "night": temp.get("night"),
                    "eve": temp.get("eve"),
                    "morn": temp.get("morn")
                },
                "feels_like": {
                    "day": feels_like.get("day"),
                    "night": feels_like.get("night"),
                    "eve": feels_like.get("eve"),
                    "morn": feels_like.get("morn")
                },
                "pressure": day.get("pressure"),  # hPa
                "humidity": day.get("humidity"),  # %
                "weather": {
                    "main": weather.get("main"),
                    "description": weather.get("description"),
                    "icon": weather.get("icon")
                },
                "wind": {
                    "speed": day.get("wind_speed"),  # م/ث
                    "direction": day.get("wind_deg"),  # درجة
                    "gust": day.get("wind_gust")  # سرعة الرياح القصوى
                },
                "clouds": day.get("clouds"),  # %
                "precipitation": {
                    "probability": day.get("pop", 0) * 100,  # %
                    "rain": day.get("rain", 0.0),  # mm
                    "snow": day.get("snow", 0.0)  # mm
                },
                "uv_index": day.get("uvi"),
                "sun": {
                    "sunrise": datetime.fromtimestamp(
                        day.get("sunrise", 0),
                        self.default_timezone
                    ).isoformat() if day.get("sunrise") else None,
                    "sunset": datetime.fromtimestamp(
                        day.get("sunset", 0),
                        self.default_timezone
                    ).isoformat() if day.get("sunset") else None
                }
            }
            formatted_list.append(formatted_day)
        
        return formatted_list
    
    # ==================== خرائط الطقس (Weather Maps) ====================
    
    def latlon_to_tile(self, lat: float, lon: float, zoom: int) -> Tuple[int, int]:
        """
        تحويل إحداثيات lat/lon إلى tile coordinates
        
        Args:
            lat: خط العرض
            lon: خط الطول
            zoom: مستوى التكبير
            
        Returns:
            tuple من (x_tile, y_tile)
        """
        lat_rad = math.radians(lat)
        n = 2.0 ** zoom
        xtile = int((lon + 180.0) / 360.0 * n)
        ytile = int((1.0 - math.log(math.tan(lat_rad) + 1.0 / math.cos(lat_rad)) / math.pi) / 2.0 * n)
        return xtile, ytile
    
    def get_weather_map_tile(
        self,
        layer: str,
        lat: float,
        lon: float,
        zoom: int
    ) -> Optional[np.ndarray]:
        """
        الحصول على tile لخريطة الطقس
        
        Args:
            layer: نوع الطبقة (clouds_new, precipitation_new, wind_new, temp_new, pressure_new)
            lat: خط العرض
            lon: خط الطول
            zoom: مستوى التكبير (1-18)
            
        Returns:
            مصفوفة numpy للصورة أو None في حالة الخطأ
        """
        x, y = self.latlon_to_tile(lat, lon, zoom)
        tile_url = f"{self.BASE_URL_TILE}/{layer}/{zoom}/{x}/{y}.png?appid={self.api_key}"
        
        try:
            response = requests.get(tile_url, stream=True)
            response.raise_for_status()
            img = Image.open(response.raw)
            return np.array(img)
        except Exception as e:
            print(f"خطأ في جلب خريطة الطقس: {e}")
            return None
    
    def show_weather_map(
        self,
        layer: str,
        lat: float,
        lon: float,
        zoom: int = 6,
        title: Optional[str] = None,
        save_path: Optional[str] = None
    ) -> None:
        """
        عرض خريطة الطقس
        
        Args:
            layer: نوع الطبقة
            lat: خط العرض
            lon: خط الطول
            zoom: مستوى التكبير
            title: عنوان الخريطة
            save_path: مسار حفظ الصورة (اختياري)
        """
        if not MATPLOTLIB_AVAILABLE:
            raise ImportError("matplotlib غير مثبت. يرجى تثبيته باستخدام: pip install matplotlib")
        
        tile_img = self.get_weather_map_tile(layer, lat, lon, zoom)
        if tile_img is None:
            print("فشل في جلب خريطة الطقس")
            return
        
        layer_names = {
            "clouds_new": "خريطة السحب",
            "precipitation_new": "خريطة الأمطار",
            "wind_new": "خريطة الرياح",
            "temp_new": "خريطة الحرارة",
            "pressure_new": "خريطة الضغط"
        }
        
        plt.figure(figsize=(10, 10))
        plt.imshow(tile_img)
        plt.axis("off")
        plt.title(title or layer_names.get(layer, f"خريطة الطقس - {layer}"))
        
        if save_path:
            plt.savefig(save_path, bbox_inches='tight', dpi=150)
            print(f"تم حفظ الخريطة في: {save_path}")
        
        plt.show()
    
    # ==================== دوال مساعدة ====================
    
    def print_current_weather(self, lat: float, lon: float) -> None:
        """
        طباعة بيانات الطقس الحالي بشكل منسق
        
        Args:
            lat: خط العرض
            lon: خط الطول
        """
        data = self.get_current_weather_formatted(lat, lon)
        if not data:
            print("لا توجد بيانات متاحة")
            return
        
        print("=" * 50)
        print("الطقس الحالي:")
        print("=" * 50)
        
        if data.get("location"):
            loc = data["location"]
            print(f"الموقع: {loc.get('city', 'غير معروف')}, {loc.get('country', '')}")
        
        if data.get("temperature"):
            temp = data["temperature"]
            print(f"\nدرجة الحرارة:")
            print(f"  الحالية: {temp.get('current')}°C")
            print(f"  الإحساس: {temp.get('feels_like')}°C")
            print(f"  الصغرى: {temp.get('min')}°C")
            print(f"  الكبرى: {temp.get('max')}°C")
        
        print(f"\nالرطوبة: {data.get('humidity')}%")
        print(f"الضغط الجوي: {data.get('pressure')} hPa")
        
        if data.get("wind"):
            wind = data["wind"]
            print(f"\nالرياح:")
            print(f"  السرعة: {wind.get('speed')} م/ث")
            print(f"  الاتجاه: {wind.get('direction')}°")
            if wind.get("gust"):
                print(f"  القصوى: {wind.get('gust')} م/ث")
        
        if data.get("weather"):
            weather = data["weather"]
            print(f"\nحالة الطقس: {weather.get('description')}")
        
        print(f"الغيوم: {data.get('clouds')}%")
        
        if data.get("rain", {}).get("1h", 0) > 0:
            print(f"الأمطار (آخر ساعة): {data['rain']['1h']} mm")
        
        if data.get("sun"):
            sun = data["sun"]
            print(f"\nالشروق: {sun.get('sunrise')}")
            print(f"الغروب: {sun.get('sunset')}")
        
        print("=" * 50)
    
    def get_weather_summary(
        self,
        lat: float,
        lon: float
    ) -> Dict[str, Any]:
        """
        الحصول على ملخص شامل لبيانات الطقس
        
        Args:
            lat: خط العرض
            lon: خط الطول
            
        Returns:
            قاموس بملخص بيانات الطقس
        """
        current = self.get_current_weather_formatted(lat, lon)
        forecast = self.get_forecast_formatted(lat, lon, limit=5)
        daily = self.get_daily_forecast(lat, lon, days=3)
        
        summary = {
            "current": current,
            "forecast_next_5": forecast,
            "daily_next_3": daily,
            "generated_at": datetime.now(self.default_timezone).isoformat()
        }
        
        return summary
    
    def calculate_polygon_center(
        self,
        polygon_coords: Union[List[Tuple[float, float]], List[List[float]]]
    ) -> Tuple[float, float]:
        """
        حساب النقطة المركزية لمضلع (Polygon)
        
        Args:
            polygon_coords: قائمة من الإحداثيات [(lon, lat), ...] أو [(lat, lon), ...]
                            نحدد التنسيق تلقائياً
        
        Returns:
            tuple من (lat, lon) - النقطة المركزية
        """
        if not polygon_coords or len(polygon_coords) < 3:
            raise ValueError("يجب أن يحتوي المضلع على 3 نقاط على الأقل")
        
        # إزالة النقطة المكررة الأخيرة إن وجدت (إذا كانت نفس الأولى)
        if len(polygon_coords) > 3 and polygon_coords[0] == polygon_coords[-1]:
            polygon_coords = polygon_coords[:-1]
        
        # حساب المتوسط (المركز البسيط)
        # نفترض أن الإحداثيات تأتي بصيغة (lat, lon) أو (lon, lat)
        # سنحسب المتوسط ونفترض أنها (lat, lon)
        lats = []
        lons = []
        
        for coord in polygon_coords:
            if isinstance(coord, (list, tuple)) and len(coord) >= 2:
                # إذا كانت lat في النطاق الصحيح (-90 إلى 90) نستخدمها كـ lat
                if -90 <= coord[0] <= 90:
                    lats.append(coord[0])
                    lons.append(coord[1])
                else:
                    # إذا لم تكن، قد تكون (lon, lat)
                    lons.append(coord[0])
                    lats.append(coord[1])
        
        if not lats or not lons:
            raise ValueError("تنسيق الإحداثيات غير صحيح")
        
        center_lat = sum(lats) / len(lats)
        center_lon = sum(lons) / len(lons)
        
        return center_lat, center_lon
    
    def get_weather_for_polygon(
        self,
        polygon_coords: List[Tuple[float, float]],
        units: Optional[str] = None,
        language: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        الحصول على بيانات الطقس لمنطقة محددة بـ Polygon
        
        Args:
            polygon_coords: قائمة من الإحداثيات [(lat, lon), ...]
            units: وحدة القياس
            language: اللغة
            
        Returns:
            قاموس يحتوي على بيانات الطقس للنقطة المركزية + معلومات Polygon
        """
        # حساب النقطة المركزية
        center_lat, center_lon = self.calculate_polygon_center(polygon_coords)
        
        # الحصول على بيانات الطقس للنقطة المركزية
        weather_data = self.get_current_weather_formatted(center_lat, center_lon, units, language)
        
        # إضافة معلومات Polygon
        result = {
            "polygon": {
                "coordinates": polygon_coords,
                "center": {
                    "lat": center_lat,
                    "lon": center_lon
                },
                "points_count": len(polygon_coords)
            },
            "weather": weather_data,
            "note": "البيانات مأخوذة من النقطة المركزية للمنطقة"
        }
        
        return result
    
    def get_historical_weather(
        self,
        lat: float,
        lon: float,
        dt: int,  # Unix timestamp
        units: Optional[str] = None,
        language: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        الحصول على بيانات الطقس التاريخية (يتطلب اشتراك مدفوع)
        
        ⚠️ ملاحظة: هذا يتطلب OneCall API 3.0 مع Historical Weather Data
        
        Args:
            lat: خط العرض
            lon: خط الطول
            dt: Unix timestamp للتاريخ المطلوب
            units: وحدة القياس
            language: اللغة
            
        Returns:
            قاموس يحتوي على البيانات التاريخية
        """
        params = {
            "lat": lat,
            "lon": lon,
            "dt": dt,
            "appid": self.api_key,
            "units": units or self.default_units,
            "lang": language or self.default_language
        }
        
        try:
            response = requests.get(self.BASE_URL_HISTORICAL, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"خطأ في جلب البيانات التاريخية: {e}")
            return {}
    
    def get_weather_for_polygon_forecast(
        self,
        polygon_coords: List[Tuple[float, float]],
        units: Optional[str] = None,
        language: Optional[str] = None,
        limit: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        الحصول على توقعات الطقس لمنطقة محددة بـ Polygon
        
        Args:
            polygon_coords: قائمة من الإحداثيات [(lat, lon), ...]
            units: وحدة القياس
            language: اللغة
            limit: الحد الأقصى لعدد الفترات
            
        Returns:
            قاموس يحتوي على التوقعات للنقطة المركزية + معلومات Polygon
        """
        # حساب النقطة المركزية
        center_lat, center_lon = self.calculate_polygon_center(polygon_coords)
        
        # الحصول على التوقعات
        forecast_data = self.get_forecast_formatted(center_lat, center_lon, units, language, limit)
        
        result = {
            "polygon": {
                "coordinates": polygon_coords,
                "center": {
                    "lat": center_lat,
                    "lon": center_lon
                },
                "points_count": len(polygon_coords)
            },
            "forecast": forecast_data,
            "count": len(forecast_data),
            "note": "التوقعات مأخوذة من النقطة المركزية للمنطقة"
        }
        
        return result
    
    def get_weather_for_polygon_daily(
        self,
        polygon_coords: List[Tuple[float, float]],
        units: Optional[str] = None,
        language: Optional[str] = None,
        days: int = 8
    ) -> Dict[str, Any]:
        """
        الحصول على التوقعات اليومية لمنطقة محددة بـ Polygon
        
        Args:
            polygon_coords: قائمة من الإحداثيات [(lat, lon), ...]
            units: وحدة القياس
            language: اللغة
            days: عدد الأيام
            
        Returns:
            قاموس يحتوي على التوقعات اليومية للنقطة المركزية + معلومات Polygon
        """
        # حساب النقطة المركزية
        center_lat, center_lon = self.calculate_polygon_center(polygon_coords)
        
        # الحصول على التوقعات اليومية
        daily_data = self.get_daily_forecast(center_lat, center_lon, units, language, days)
        
        result = {
            "polygon": {
                "coordinates": polygon_coords,
                "center": {
                    "lat": center_lat,
                    "lon": center_lon
                },
                "points_count": len(polygon_coords)
            },
            "daily_forecast": daily_data,
            "count": len(daily_data),
            "days": days,
            "note": "التوقعات اليومية مأخوذة من النقطة المركزية للمنطقة"
        }
        
        return result
    
    def get_weather_for_polygon_summary(
        self,
        polygon_coords: List[Tuple[float, float]],
        units: Optional[str] = None,
        language: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        الحصول على ملخص شامل لبيانات الطقس لمنطقة محددة بـ Polygon
        
        Args:
            polygon_coords: قائمة من الإحداثيات [(lat, lon), ...]
            units: وحدة القياس
            language: اللغة
            
        Returns:
            قاموس يحتوي على ملخص شامل (الحالي + توقعات) + معلومات Polygon
        """
        # حساب النقطة المركزية
        center_lat, center_lon = self.calculate_polygon_center(polygon_coords)
        
        # الحصول على الملخص الشامل
        summary_data = self.get_weather_summary(center_lat, center_lon)
        
        result = {
            "polygon": {
                "coordinates": polygon_coords,
                "center": {
                    "lat": center_lat,
                    "lon": center_lon
                },
                "points_count": len(polygon_coords)
            },
            "summary": summary_data,
            "note": "الملخص الشامل مأخوذ من النقطة المركزية للمنطقة"
        }
        
        return result
    
    def get_weather_for_polygon_at_datetime(
        self,
        polygon_coords: List[Tuple[float, float]],
        target_datetime: str,  # ISO format: YYYY-MM-DDTHH:MM:SS
        units: Optional[str] = None,
        language: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        الحصول على بيانات الطقس لمنطقة محددة بـ Polygon بعد وقت محدد
        
        ⚠️ ملاحظة: للبيانات التاريخية يتطلب اشتراك مدفوع
                    للبيانات المستقبلية، سيتم البحث في التوقعات
        
        Args:
            polygon_coords: قائمة من الإحداثيات [(lat, lon), ...]
            target_datetime: التاريخ والوقت المطلوب (ISO format)
            units: وحدة القياس
            language: اللغة
            
        Returns:
            قاموس يحتوي على بيانات الطقس للوقت المحدد + معلومات Polygon
        """
        from datetime import datetime as dt
        
        # حساب النقطة المركزية
        center_lat, center_lon = self.calculate_polygon_center(polygon_coords)
        
        try:
            # تحويل التاريخ المطلوب إلى datetime
            # دعم صيغ مختلفة
            target_datetime_clean = target_datetime.replace('Z', '+00:00')
            if '+' not in target_datetime_clean and target_datetime_clean.count(':') == 2:
                # إضافة timezone إذا لم يكن موجوداً
                target_datetime_clean += '+00:00'
            
            try:
                target_dt = dt.fromisoformat(target_datetime_clean)
            except ValueError:
                # محاولة صيغة أخرى
                target_dt = dt.strptime(target_datetime, "%Y-%m-%dT%H:%M:%S")
            
            current_dt = dt.now(self.default_timezone)
            
            # جعل target_dt timezone-aware إذا لم يكن
            if target_dt.tzinfo is None:
                target_dt = target_dt.replace(tzinfo=self.default_timezone)
            
            # حساب الفرق الزمني
            time_diff = target_dt - current_dt
            
            result_base = {
                "polygon": {
                    "coordinates": polygon_coords,
                    "center": {
                        "lat": center_lat,
                        "lon": center_lon
                    },
                    "points_count": len(polygon_coords)
                },
                "target_datetime": target_datetime,
                "requested_at": current_dt.isoformat()
            }
            
            # إذا كان التاريخ في المستقبل (أقل من 5 أيام)، نستخدم التوقعات
            if time_diff.total_seconds() > 0 and time_diff.days < 5:
                # بيانات مستقبلية - من التوقعات
                forecast_data = self.get_forecast_formatted(center_lat, center_lon, units, language)
                
                # البحث عن أقرب فترة للوقت المطلوب
                closest_forecast = None
                min_diff = float('inf')
                
                for forecast in forecast_data:
                    forecast_dt_str = forecast.get('datetime')
                    if forecast_dt_str:
                        try:
                            forecast_dt = dt.fromisoformat(forecast_dt_str)
                            if forecast_dt.tzinfo is None:
                                forecast_dt = forecast_dt.replace(tzinfo=self.default_timezone)
                            
                            diff = abs((forecast_dt - target_dt).total_seconds())
                            if diff < min_diff:
                                min_diff = diff
                                closest_forecast = forecast
                        except (ValueError, AttributeError):
                            continue
                
                result_base["weather"] = closest_forecast
                result_base["source"] = "forecast"
                result_base["note"] = "البيانات من التوقعات (أقرب فترة للوقت المطلوب)"
            
            elif time_diff.total_seconds() < -3600:  # أكثر من ساعة في الماضي
                # بيانات تاريخية - يتطلب اشتراك مدفوع
                unix_timestamp = int(target_dt.timestamp())
                historical_data = self.get_historical_weather(
                    center_lat, center_lon, unix_timestamp, units, language
                )
                
                if historical_data and 'current' in historical_data:
                    # تنسيق البيانات التاريخية
                    result_base["weather"] = historical_data['current']
                    result_base["source"] = "historical"
                    result_base["note"] = "البيانات التاريخية"
                else:
                    result_base["weather"] = None
                    result_base["source"] = "historical"
                    result_base["note"] = "البيانات التاريخية غير متاحة (يتطلب اشتراك مدفوع في OneCall API 3.0)"
                    result_base["error"] = "Historical data requires paid subscription"
            else:
                # الوقت الحالي (أقل من ساعة في الماضي أو المستقبل القريب)
                current_weather = self.get_current_weather_formatted(center_lat, center_lon, units, language)
                result_base["weather"] = current_weather
                result_base["source"] = "current"
                result_base["note"] = "البيانات الحالية"
            
            return result_base
            
        except ValueError as e:
            raise ValueError(f"تنسيق التاريخ غير صحيح: {str(e)}")
        except Exception as e:
            raise Exception(f"خطأ في معالجة التاريخ: {str(e)}")

