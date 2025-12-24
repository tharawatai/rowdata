"""
Weather Service - خدمة الطقس
كلاس متكامل لإدارة بيانات الطقس من OpenWeatherMap API
"""

import os
import requests
import math
from datetime import datetime, timezone, timedelta
from typing import Dict, List, Optional, Tuple, Any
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
        exclude: Optional[List[str]] = None,
        silent: bool = True
    ) -> Dict[str, Any]:
        """
        الحصول على بيانات شاملة للطقس (OneCall API)
        يشمل: الطقس الحالي، ساعاتي، يومي، تنبيهات
        
        ملاحظة: يتطلب اشتراك مدفوع في OpenWeatherMap
        
        Args:
            lat: خط العرض
            lon: خط الطول
            units: وحدة القياس
            language: اللغة
            exclude: قائمة البيانات المستثناة (current, minutely, hourly, daily, alerts)
            silent: إذا كان True، لا يطبع رسائل الخطأ (افتراضي: True)
            
        Returns:
            قاموس يحتوي على جميع بيانات OneCall أو {} في حالة الفشل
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
            if not silent:
                print(f"خطأ في جلب بيانات OneCall: {e}")
                if hasattr(e, 'response') and e.response is not None:
                    if e.response.status_code == 401:
                        print("ملاحظة: OneCall API يتطلب اشتراك مدفوع. سيتم استخدام API المجاني بدلاً منه.")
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
        
        يحاول استخدام OneCall API أولاً، وإذا فشل يستخدم التوقعات المجانية (5 أيام)
        
        Args:
            lat: خط العرض
            lon: خط الطول
            units: وحدة القياس
            language: اللغة
            days: عدد الأيام (1-8)
            
        Returns:
            قائمة بالتوقعات اليومية
        """
        # محاولة استخدام OneCall API أولاً
        onecall_data = self.get_onecall(lat, lon, units, language, exclude=["current", "minutely", "hourly", "alerts"])
        if onecall_data and "daily" in onecall_data:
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
        
        # إذا فشل OneCall، استخدم التوقعات المجانية (5 أيام)
        return self._get_daily_forecast_from_free_api(lat, lon, units, language, days)
    
    def _get_daily_forecast_from_free_api(
        self,
        lat: float,
        lon: float,
        units: Optional[str] = None,
        language: Optional[str] = None,
        days: int = 5
    ) -> List[Dict[str, Any]]:
        """
        الحصول على التوقعات اليومية من API المجاني (5 أيام كحد أقصى)
        عن طريق تجميع التوقعات كل 3 ساعات
        
        Args:
            lat: خط العرض
            lon: خط الطول
            units: وحدة القياس
            language: اللغة
            days: عدد الأيام (1-5)
            
        Returns:
            قائمة بالتوقعات اليومية
        """
        # الحصول على التوقعات كل 3 ساعات (5 أيام)
        forecast_data = self.get_forecast(lat, lon, units, language)
        if not forecast_data or "list" not in forecast_data:
            return []
        
        forecast_list = forecast_data.get("list", [])
        if not forecast_list:
            return []
        
        # تجميع التوقعات حسب اليوم
        daily_groups = {}
        for item in forecast_list:
            dt = datetime.fromtimestamp(item.get("dt", 0), self.default_timezone)
            date_key = dt.date().isoformat()
            
            if date_key not in daily_groups:
                daily_groups[date_key] = []
            daily_groups[date_key].append(item)
        
        # تحويل إلى قائمة مرتبة
        sorted_dates = sorted(daily_groups.keys())[:days]
        formatted_list = []
        
        for date_key in sorted_dates:
            day_items = daily_groups[date_key]
            
            # حساب القيم اليومية
            temps = [item.get("main", {}).get("temp") for item in day_items if item.get("main", {}).get("temp")]
            temp_min = min(temps) if temps else None
            temp_max = max(temps) if temps else None
            temp_avg = sum(temps) / len(temps) if temps else None
            
            pressures = [item.get("main", {}).get("pressure") for item in day_items if item.get("main", {}).get("pressure")]
            pressure_avg = sum(pressures) / len(pressures) if pressures else None
            
            humidities = [item.get("main", {}).get("humidity") for item in day_items if item.get("main", {}).get("humidity")]
            humidity_avg = sum(humidities) / len(humidities) if humidities else None
            
            # الحصول على حالة الطقس الأكثر شيوعاً
            weather_counts = {}
            for item in day_items:
                weather = item.get("weather", [{}])[0]
                desc = weather.get("description", "")
                weather_counts[desc] = weather_counts.get(desc, 0) + 1
            
            most_common_weather = max(weather_counts.items(), key=lambda x: x[1])[0] if weather_counts else ""
            weather_item = next((item.get("weather", [{}])[0] for item in day_items if item.get("weather", [{}])[0].get("description") == most_common_weather), {})
            
            # حساب احتمالية الأمطار (متوسط)
            pop_values = [item.get("pop", 0) for item in day_items]
            pop_avg = sum(pop_values) / len(pop_values) if pop_values else 0
            
            # حساب الرياح
            wind_speeds = [item.get("wind", {}).get("speed", 0) for item in day_items if item.get("wind", {}).get("speed")]
            wind_avg = sum(wind_speeds) / len(wind_speeds) if wind_speeds else None
            wind_dirs = [item.get("wind", {}).get("deg") for item in day_items if item.get("wind", {}).get("deg")]
            wind_dir_avg = sum(wind_dirs) / len(wind_dirs) if wind_dirs else None
            
            # حساب الغيوم
            clouds = [item.get("clouds", {}).get("all", 0) for item in day_items]
            clouds_avg = sum(clouds) / len(clouds) if clouds else None
            
            # حساب الأمطار والثلوج
            rain_total = sum(item.get("rain", {}).get("3h", 0) for item in day_items if item.get("rain", {}).get("3h"))
            snow_total = sum(item.get("snow", {}).get("3h", 0) for item in day_items if item.get("snow", {}).get("3h"))
            
            # استخدام أول توقعات اليوم للتاريخ
            first_item = day_items[0]
            dt = datetime.fromtimestamp(first_item.get("dt", 0), self.default_timezone)
            
            formatted_day = {
                "date": date_key,
                "datetime": dt.isoformat(),
                "temperature": {
                    "day": temp_avg,
                    "min": temp_min,
                    "max": temp_max,
                    "night": None,  # غير متوفر في API المجاني
                    "eve": None,
                    "morn": None
                },
                "feels_like": {
                    "day": None,
                    "night": None,
                    "eve": None,
                    "morn": None
                },
                "pressure": pressure_avg,
                "humidity": round(humidity_avg) if humidity_avg else None,
                "weather": {
                    "main": weather_item.get("main"),
                    "description": weather_item.get("description"),
                    "icon": weather_item.get("icon")
                },
                "wind": {
                    "speed": wind_avg,
                    "direction": round(wind_dir_avg) if wind_dir_avg else None,
                    "gust": None
                },
                "clouds": round(clouds_avg) if clouds_avg else None,
                "precipitation": {
                    "probability": round(pop_avg * 100),
                    "rain": round(rain_total, 2),
                    "snow": round(snow_total, 2)
                },
                "uv_index": None,  # غير متوفر في API المجاني
                "sun": {
                    "sunrise": None,  # غير متوفر في API المجاني
                    "sunset": None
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




