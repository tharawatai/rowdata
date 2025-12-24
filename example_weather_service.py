"""
مثال على استخدام Weather Service - خدمة الطقس
"""

from weather_service import WeatherService
import os

# إعداد مفتاح API (يفضل استخدام متغيرات البيئة)
OPENWEATHER_API_KEY = os.environ.get("OPENWEATHER_API_KEY", "db1e15d44ad790e3f42e2480d7880f01")

# إحداثيات الموقع (اليمن)
lat = 16.0885980
lon = 44.9434066

# إنشاء خدمة الطقس
weather = WeatherService(
    api_key=OPENWEATHER_API_KEY,
    default_language="ar",
    default_units="metric"
)

print("=" * 60)
print("مثال على استخدام Weather Service")
print("=" * 60)

# 1. الحصول على الطقس الحالي (منظم)
print("\n1. الطقس الحالي (منظم):")
print("-" * 60)
current = weather.get_current_weather_formatted(lat, lon)
if current:
    print(f"الموقع: {current['location'].get('city', 'غير معروف')}")
    print(f"درجة الحرارة: {current['temperature']['current']}°C")
    print(f"الإحساس الحراري: {current['temperature']['feels_like']}°C")
    print(f"حالة الطقس: {current['weather']['description']}")
    print(f"الرطوبة: {current['humidity']}%")
    print(f"الضغط: {current['pressure']} hPa")
    print(f"سرعة الرياح: {current['wind']['speed']} م/ث")
else:
    print("فشل في جلب بيانات الطقس الحالي")

# 2. طباعة الطقس الحالي بشكل منسق
print("\n2. طباعة الطقس الحالي بشكل منسق:")
print("-" * 60)
weather.print_current_weather(lat, lon)

# 3. الحصول على التوقعات (5 فترات)
print("\n3. التوقعات القادمة (5 فترات):")
print("-" * 60)
forecast = weather.get_forecast_formatted(lat, lon, limit=5)
for i, period in enumerate(forecast, 1):
    print(f"{i}. {period['datetime']}")
    print(f"   الحرارة: {period['temperature']['current']}°C")
    print(f"   حالة الطقس: {period['weather']['description']}")
    print(f"   احتمال الأمطار: {period['precipitation']['probability']}%")

# 4. الحصول على التوقعات اليومية (3 أيام)
print("\n4. التوقعات اليومية (3 أيام):")
print("-" * 60)
daily = weather.get_daily_forecast(lat, lon, days=3)
for day in daily:
    print(f"{day['date']}:")
    print(f"  الحرارة: {day['temperature']['min']}°C - {day['temperature']['max']}°C")
    print(f"  حالة الطقس: {day['weather']['description']}")
    print(f"  احتمال الأمطار: {day['precipitation']['probability']}%")
    print(f"  الرطوبة: {day['humidity']}%")

# 5. الحصول على ملخص شامل
print("\n5. ملخص شامل لبيانات الطقس:")
print("-" * 60)
summary = weather.get_weather_summary(lat, lon)
if summary:
    print(f"تم إنشاؤه في: {summary['generated_at']}")
    print(f"الطقس الحالي متوفر: {'نعم' if summary.get('current') else 'لا'}")
    print(f"عدد فترات التوقعات: {len(summary.get('forecast_next_5', []))}")
    print(f"عدد أيام التوقعات: {len(summary.get('daily_next_3', []))}")

# 6. مثال على جلب خريطة الطقس (تعليق لأنها تحتاج matplotlib)
print("\n6. مثال على جلب خريطة الطقس:")
print("-" * 60)
print("ملاحظة: يتطلب matplotlib لعرض الخريطة")
print("يمكنك استخدام:")
print("  weather.show_weather_map('clouds_new', lat, lon, zoom=6)")
print("  weather.show_weather_map('wind_new', lat, lon, zoom=6)")
print("  weather.show_weather_map('precipitation_new', lat, lon, zoom=6)")

print("\n" + "=" * 60)
print("تم الانتهاء من الأمثلة")
print("=" * 60)




