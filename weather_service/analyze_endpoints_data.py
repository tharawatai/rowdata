"""
سكريبت لتحليل وطباعة البيانات الكاملة التي ترجعها جميع الـ endpoints
"""

import requests
import json
from datetime import datetime
from typing import Any, Dict

BASE_URL = "http://localhost:4499"
LAT = 16.0886
LON = 44.9434

def print_section(title: str, char: str = "="):
    """طباعة عنوان قسم"""
    print(f"\n{char * 80}")
    print(f"{title}")
    print(f"{char * 80}\n")

def print_json_pretty(data: Any, indent: int = 2):
    """طباعة JSON بشكل منظم"""
    print(json.dumps(data, indent=indent, ensure_ascii=False))

def analyze_current_weather():
    """تحليل بيانات الطقس الحالي (منظم)"""
    print_section("1. GET /api/v1/weather/current (منظم)", "=")
    
    url = f"{BASE_URL}/api/v1/weather/current"
    params = {"lat": LAT, "lon": LON, "language": "ar"}
    
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            
            print("📊 بنية البيانات:")
            print_json_pretty(data)
            
            print("\n" + "-" * 80)
            print("📝 تحليل الحقول:")
            print("-" * 80)
            
            if 'success' in data:
                print(f"✓ success: {data['success']} (حالة نجاح الطلب)")
            
            if 'timestamp' in data:
                print(f"✓ timestamp: {data['timestamp']} (وقت إنشاء الاستجابة)")
            
            if 'data' in data and isinstance(data['data'], dict):
                data_dict = data['data']
                
                # Location
                if 'location' in data_dict:
                    loc = data_dict['location']
                    print(f"\n📍 location:")
                    print(f"   - lat: {loc.get('lat')} (خط العرض)")
                    print(f"   - lon: {loc.get('lon')} (خط الطول)")
                    print(f"   - city: {loc.get('city')} (اسم المدينة)")
                    print(f"   - country: {loc.get('country')} (رمز الدولة)")
                
                # Temperature
                if 'temperature' in data_dict:
                    temp = data_dict['temperature']
                    print(f"\n🌡️  temperature:")
                    print(f"   - current: {temp.get('current')}°C (درجة الحرارة الحالية)")
                    print(f"   - feels_like: {temp.get('feels_like')}°C (درجة الحرارة المحسوسة)")
                    print(f"   - min: {temp.get('min')}°C (أدنى درجة حرارة)")
                    print(f"   - max: {temp.get('max')}°C (أعلى درجة حرارة)")
                
                # Weather
                if 'weather' in data_dict:
                    weather = data_dict['weather']
                    print(f"\n☁️  weather:")
                    print(f"   - main: {weather.get('main')} (الحالة الرئيسية)")
                    print(f"   - description: {weather.get('description')} (الوصف)")
                    print(f"   - icon: {weather.get('icon')} (رمز الأيقونة)")
                
                # Other fields
                if 'humidity' in data_dict:
                    print(f"\n💧 humidity: {data_dict['humidity']}% (الرطوبة)")
                
                if 'pressure' in data_dict:
                    print(f"\n📊 pressure: {data_dict['pressure']} hPa (الضغط الجوي)")
                
                if 'visibility' in data_dict:
                    print(f"\n👁️  visibility: {data_dict['visibility']} متر (الرؤية)")
                
                if 'wind' in data_dict:
                    wind = data_dict['wind']
                    print(f"\n💨 wind:")
                    print(f"   - speed: {wind.get('speed')} م/ث (سرعة الرياح)")
                    print(f"   - direction: {wind.get('direction')}° (اتجاه الرياح)")
                    if wind.get('gust'):
                        print(f"   - gust: {wind.get('gust')} م/ث (سرعة الرياح القصوى)")
                
                if 'clouds' in data_dict:
                    print(f"\n☁️  clouds: {data_dict['clouds']}% (نسبة الغيوم)")
                
                if 'rain' in data_dict:
                    rain = data_dict['rain']
                    print(f"\n🌧️  rain:")
                    print(f"   - 1h: {rain.get('1h', 0)} mm (الأمطار آخر ساعة)")
                    print(f"   - 3h: {rain.get('3h', 0)} mm (الأمطار آخر 3 ساعات)")
                
                if 'sun' in data_dict:
                    sun = data_dict['sun']
                    print(f"\n☀️  sun:")
                    print(f"   - sunrise: {sun.get('sunrise')} (وقت الشروق)")
                    print(f"   - sunset: {sun.get('sunset')} (وقت الغروب)")
                
                if 'datetime' in data_dict:
                    print(f"\n🕐 datetime: {data_dict['datetime']} (وقت البيانات)")
            
            return data
        else:
            print(f"❌ Error: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

def analyze_current_weather_raw():
    """تحليل بيانات الطقس الحالي (خام)"""
    print_section("2. GET /api/v1/weather/current/raw (خام)", "=")
    
    url = f"{BASE_URL}/api/v1/weather/current/raw"
    params = {"lat": LAT, "lon": LON}
    
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            
            print("📊 بنية البيانات الخام (من OpenWeather API مباشرة):")
            print_json_pretty(data)
            
            print("\n" + "-" * 80)
            print("📝 تحليل الحقول الرئيسية:")
            print("-" * 80)
            
            if 'data' in data and isinstance(data['data'], dict):
                raw = data['data']
                
                # Coordinates
                if 'coord' in raw:
                    coord = raw['coord']
                    print(f"\n📍 coord (الإحداثيات):")
                    print(f"   - lon: {coord.get('lon')} (خط الطول)")
                    print(f"   - lat: {coord.get('lat')} (خط العرض)")
                
                # Weather (قائمة)
                if 'weather' in raw:
                    print(f"\n☁️  weather (قائمة):")
                    for i, w in enumerate(raw['weather']):
                        print(f"   [{i}] id: {w.get('id')}, main: {w.get('main')}, description: {w.get('description')}, icon: {w.get('icon')}")
                
                # Main data
                if 'main' in raw:
                    main = raw['main']
                    print(f"\n🌡️  main (البيانات الرئيسية):")
                    print(f"   - temp: {main.get('temp')}°C (درجة الحرارة)")
                    print(f"   - feels_like: {main.get('feels_like')}°C (الإحساس الحراري)")
                    print(f"   - temp_min: {main.get('temp_min')}°C (الحد الأدنى)")
                    print(f"   - temp_max: {main.get('temp_max')}°C (الحد الأقصى)")
                    print(f"   - pressure: {main.get('pressure')} hPa (الضغط)")
                    print(f"   - humidity: {main.get('humidity')}% (الرطوبة)")
                
                # Wind
                if 'wind' in raw:
                    wind = raw['wind']
                    print(f"\n💨 wind:")
                    print(f"   - speed: {wind.get('speed')} م/ث")
                    print(f"   - deg: {wind.get('deg')}° (الاتجاه)")
                    if 'gust' in wind:
                        print(f"   - gust: {wind.get('gust')} م/ث")
                
                # Clouds
                if 'clouds' in raw:
                    print(f"\n☁️  clouds: {raw['clouds'].get('all')}%")
                
                # Visibility
                if 'visibility' in raw:
                    print(f"\n👁️  visibility: {raw['visibility']} متر")
                
                # Rain/Snow
                if 'rain' in raw:
                    print(f"\n🌧️  rain: {raw['rain']}")
                if 'snow' in raw:
                    print(f"\n❄️  snow: {raw['snow']}")
                
                # Sys
                if 'sys' in raw:
                    sys = raw['sys']
                    print(f"\n🌍 sys (معلومات النظام):")
                    print(f"   - country: {sys.get('country')} (رمز الدولة)")
                    print(f"   - sunrise: {sys.get('sunrise')} (timestamp الشروق)")
                    print(f"   - sunset: {sys.get('sunset')} (timestamp الغروب)")
                
                # Other
                if 'dt' in raw:
                    print(f"\n🕐 dt: {raw['dt']} (timestamp البيانات)")
                if 'timezone' in raw:
                    print(f"\n🌐 timezone: {raw['timezone']} ثانية (إزاحة المنطقة الزمنية)")
                if 'name' in raw:
                    print(f"\n🏙️  name: {raw['name']} (اسم الموقع)")
            
            return data
        else:
            print(f"❌ Error: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

def analyze_forecast():
    """تحليل بيانات التوقعات"""
    print_section("3. GET /api/v1/weather/forecast (توقعات 5 أيام)", "=")
    
    url = f"{BASE_URL}/api/v1/weather/forecast"
    params = {"lat": LAT, "lon": LON, "limit": 3}
    
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            
            print("📊 بنية البيانات:")
            print(f"{{")
            print(f"  'success': {data.get('success')},")
            print(f"  'count': {data.get('count')},")
            print(f"  'data': [list with {len(data.get('data', []))} items],")
            print(f"  'timestamp': '{data.get('timestamp')}'")
            print(f"}}")
            
            print("\n" + "-" * 80)
            print(f"📝 تحليل العناصر ({data.get('count', 0)} عنصر):")
            print("-" * 80)
            
            if 'data' in data and isinstance(data['data'], list):
                for i, item in enumerate(data['data'][:3]):  # عرض أول 3 فقط
                    print(f"\n[{i+1}] العنصر رقم {i+1}:")
                    print(f"   📅 datetime: {item.get('datetime')}")
                    
                    if 'temperature' in item:
                        temp = item['temperature']
                        print(f"   🌡️  temperature:")
                        print(f"      - current: {temp.get('current')}°C")
                        print(f"      - feels_like: {temp.get('feels_like')}°C")
                        print(f"      - min: {temp.get('min')}°C")
                        print(f"      - max: {temp.get('max')}°C")
                    
                    if 'weather' in item:
                        weather = item['weather']
                        print(f"   ☁️  weather: {weather.get('description')} ({weather.get('main')})")
                    
                    if 'precipitation' in item:
                        prec = item['precipitation']
                        print(f"   🌧️  precipitation:")
                        print(f"      - probability: {prec.get('probability')}%")
                        print(f"      - rain_3h: {prec.get('rain_3h', 0)} mm")
                        print(f"      - snow_3h: {prec.get('snow_3h', 0)} mm")
                    
                    if 'wind' in item:
                        wind = item['wind']
                        print(f"   💨 wind: {wind.get('speed')} م/ث، اتجاه: {wind.get('direction')}°")
                    
                    if 'humidity' in item:
                        print(f"   💧 humidity: {item['humidity']}%")
                    
                    if 'pressure' in item:
                        print(f"   📊 pressure: {item['pressure']} hPa")
            
            # طباعة عنصر كامل كمثال
            if data.get('data') and len(data['data']) > 0:
                print("\n" + "-" * 80)
                print("📋 مثال على عنصر كامل (JSON):")
                print("-" * 80)
                print_json_pretty(data['data'][0])
            
            return data
        else:
            print(f"❌ Error: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

def analyze_daily_forecast():
    """تحليل التوقعات اليومية"""
    print_section("4. GET /api/v1/weather/forecast/daily (توقعات يومية)", "=")
    
    url = f"{BASE_URL}/api/v1/weather/forecast/daily"
    params = {"lat": LAT, "lon": LON, "days": 3}
    
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            
            print("📊 بنية البيانات:")
            print(f"{{")
            print(f"  'success': {data.get('success')},")
            print(f"  'count': {data.get('count')},")
            print(f"  'data': [list with {len(data.get('data', []))} items]")
            print(f"}}")
            
            if data.get('count', 0) == 0:
                print("\n⚠️  لا توجد بيانات يومية (قد يتطلب OneCall API مدفوع)")
                return data
            
            print("\n" + "-" * 80)
            print(f"📝 تحليل الأيام ({data.get('count', 0)} يوم):")
            print("-" * 80)
            
            if 'data' in data and isinstance(data['data'], list):
                for i, day in enumerate(data['data'][:3]):  # عرض أول 3 فقط
                    print(f"\n[{i+1}] اليوم {day.get('date', 'N/A')}:")
                    
                    if 'temperature' in day:
                        temp = day['temperature']
                        print(f"   🌡️  temperature:")
                        print(f"      - day: {temp.get('day')}°C (نهاراً)")
                        print(f"      - min: {temp.get('min')}°C (أدنى)")
                        print(f"      - max: {temp.get('max')}°C (أعلى)")
                        print(f"      - night: {temp.get('night')}°C (ليلاً)")
                        print(f"      - morn: {temp.get('morn')}°C (صباحاً)")
                        print(f"      - eve: {temp.get('eve')}°C (مساءً)")
                    
                    if 'weather' in day:
                        weather = day['weather']
                        print(f"   ☁️  weather: {weather.get('description')}")
                    
                    if 'precipitation' in day:
                        prec = day['precipitation']
                        print(f"   🌧️  precipitation:")
                        print(f"      - probability: {prec.get('probability')}%")
                        print(f"      - rain: {prec.get('rain', 0)} mm")
                        print(f"      - snow: {prec.get('snow', 0)} mm")
                    
                    if 'wind' in day:
                        wind = day['wind']
                        print(f"   💨 wind: {wind.get('speed')} م/ث")
                    
                    if 'sun' in day:
                        sun = day['sun']
                        print(f"   ☀️  sun:")
                        print(f"      - sunrise: {sun.get('sunrise')}")
                        print(f"      - sunset: {sun.get('sunset')}")
            
            # طباعة يوم كامل كمثال
            if data.get('data') and len(data['data']) > 0:
                print("\n" + "-" * 80)
                print("📋 مثال على يوم كامل (JSON):")
                print("-" * 80)
                print_json_pretty(data['data'][0])
            
            return data
        else:
            print(f"❌ Error: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

def analyze_summary():
    """تحليل الملخص الشامل"""
    print_section("5. GET /api/v1/weather/summary (ملخص شامل)", "=")
    
    url = f"{BASE_URL}/api/v1/weather/summary"
    params = {"lat": LAT, "lon": LON}
    
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            
            print("📊 بنية البيانات:")
            print(f"{{")
            print(f"  'success': {data.get('success')},")
            print(f"  'data': {{")
            print(f"    'current': {{...}},")
            print(f"    'forecast_next_5': [list],")
            print(f"    'daily_next_3': [list],")
            print(f"    'generated_at': '{data.get('data', {}).get('generated_at', 'N/A')}'")
            print(f"  }}")
            print(f"}}")
            
            print("\n" + "-" * 80)
            print("📝 تحليل المحتويات:")
            print("-" * 80)
            
            if 'data' in data:
                summary_data = data['data']
                
                if 'current' in summary_data:
                    print("\n✓ current: بيانات الطقس الحالي (كاملة)")
                
                if 'forecast_next_5' in summary_data:
                    forecast_count = len(summary_data['forecast_next_5'])
                    print(f"\n✓ forecast_next_5: {forecast_count} فترة توقعات (كل 3 ساعات)")
                
                if 'daily_next_3' in summary_data:
                    daily_count = len(summary_data['daily_next_3'])
                    print(f"\n✓ daily_next_3: {daily_count} يوم من التوقعات اليومية")
                
                if 'generated_at' in summary_data:
                    print(f"\n✓ generated_at: {summary_data['generated_at']} (وقت إنشاء الملخص)")
            
            # طباعة الملخص الكامل
            print("\n" + "-" * 80)
            print("📋 البيانات الكاملة (JSON مختصر):")
            print("-" * 80)
            # طباعة مبسطة
            if 'data' in data and 'current' in data['data']:
                current = data['data']['current']
                if 'temperature' in current:
                    print(f"Current temp: {current['temperature'].get('current')}°C")
            
            return data
        else:
            print(f"❌ Error: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

def analyze_latlon_to_tile():
    """تحليل تحويل الإحداثيات"""
    print_section("6. GET /api/v1/utils/latlon-to-tile", "=")
    
    url = f"{BASE_URL}/api/v1/utils/latlon-to-tile"
    params = {"lat": LAT, "lon": LON, "zoom": 6}
    
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            
            print("📊 بنية البيانات:")
            print_json_pretty(data)
            
            print("\n" + "-" * 80)
            print("📝 تحليل الحقول:")
            print("-" * 80)
            print(f"✓ success: {data.get('success')} (حالة النجاح)")
            print(f"✓ lat: {data.get('lat')} (خط العرض المدخل)")
            print(f"✓ lon: {data.get('lon')} (خط الطول المدخل)")
            print(f"✓ zoom: {data.get('zoom')} (مستوى التكبير)")
            print(f"✓ tile_x: {data.get('tile_x')} (إحداثي X للـ tile)")
            print(f"✓ tile_y: {data.get('tile_y')} (إحداثي Y للـ tile)")
            print(f"✓ timestamp: {data.get('timestamp')} (وقت الاستجابة)")
            
            return data
        else:
            print(f"❌ Error: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

def main():
    """الدالة الرئيسية"""
    print("\n" + "=" * 80)
    print("تحليل تفصيلي لبيانات Weather Service API")
    print("=" * 80)
    print(f"\n📍 الموقع المستخدم: Lat={LAT}, Lon={LON}")
    print(f"🕐 وقت التحليل: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🌐 Base URL: {BASE_URL}")
    
    # تحليل جميع الـ endpoints
    analyze_current_weather()
    analyze_current_weather_raw()
    analyze_forecast()
    analyze_daily_forecast()
    analyze_summary()
    analyze_latlon_to_tile()
    
    print("\n" + "=" * 80)
    print("✅ اكتمل التحليل")
    print("=" * 80 + "\n")

if __name__ == "__main__":
    main()




