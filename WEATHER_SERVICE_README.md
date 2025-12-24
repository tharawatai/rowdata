# Weather Service - خدمة الطقس

خدمة متكاملة لإدارة بيانات الطقس من OpenWeatherMap API.

## المميزات

- ✅ كلاس منظم يحتوي على جميع الوظائف
- ✅ دوال منفصلة لكل نوع من بيانات الطقس
- ✅ دعم الطقس الحالي
- ✅ دعم التوقعات (5 أيام كل 3 ساعات)
- ✅ دعم التوقعات اليومية (8 أيام)
- ✅ دعم خرائط الطقس (السحب، الأمطار، الرياح، الحرارة، الضغط)
- ✅ بيانات منظمة وسهلة الاستخدام
- ✅ معالجة الأخطاء
- ✅ دعم اللغة العربية

## التثبيت

تأكد من تثبيت المكتبات المطلوبة:

```bash
pip install -r requirements.txt
```

## الإعداد

قم بإعداد مفتاح OpenWeather API:

```bash
# في ملف .env أو متغيرات البيئة
export OPENWEATHER_API_KEY="your_api_key_here"
```

أو قم بتمريره مباشرة عند إنشاء الخدمة:

```python
weather = WeatherService(api_key="your_api_key")
```

## الاستخدام السريع

```python
from weather_service import WeatherService

# إنشاء الخدمة
weather = WeatherService(
    api_key="your_api_key",
    default_language="ar",
    default_units="metric"
)

# الحصول على الطقس الحالي
current = weather.get_current_weather_formatted(
    lat=16.0886,
    lon=44.9434
)

print(f"درجة الحرارة: {current['temperature']['current']}°C")
print(f"حالة الطقس: {current['weather']['description']}")
```

## الدوال المتاحة

### الطقس الحالي
- `get_current_weather()` - الطقس الحالي (خام)
- `get_current_weather_formatted()` - الطقس الحالي (منظم)
- `print_current_weather()` - طباعة الطقس بشكل منسق

### التوقعات
- `get_forecast()` - توقعات 5 أيام كل 3 ساعات (خام)
- `get_forecast_formatted()` - توقعات منظمة
- `get_daily_forecast()` - توقعات يومية (8 أيام)

### OneCall API
- `get_onecall()` - بيانات شاملة (الطقس الحالي، ساعاتي، يومي، تنبيهات)

### خرائط الطقس
- `get_weather_map_tile()` - جلب tile لخريطة الطقس
- `show_weather_map()` - عرض خريطة الطقس
- `latlon_to_tile()` - تحويل إحداثيات إلى tile coordinates

### دوال مساعدة
- `get_weather_summary()` - ملخص شامل لبيانات الطقس

## أمثلة

### مثال 1: الطقس الحالي

```python
weather = WeatherService(api_key="your_api_key")
current = weather.get_current_weather_formatted(lat=16.0886, lon=44.9434)

print(f"الحرارة: {current['temperature']['current']}°C")
print(f"الرطوبة: {current['humidity']}%")
print(f"الرياح: {current['wind']['speed']} م/ث")
```

### مثال 2: التوقعات

```python
forecast = weather.get_forecast_formatted(lat=16.0886, lon=44.9434, limit=5)

for period in forecast:
    print(f"{period['datetime']}: {period['temperature']['current']}°C")
```

### مثال 3: التوقعات اليومية

```python
daily = weather.get_daily_forecast(lat=16.0886, lon=44.9434, days=8)

for day in daily:
    print(f"{day['date']}: {day['temperature']['min']}°C - {day['temperature']['max']}°C")
```

### مثال 4: خريطة الطقس

```python
# عرض خريطة السحب
weather.show_weather_map(
    layer="clouds_new",
    lat=16.0886,
    lon=44.9434,
    zoom=6,
    title="خريطة السحب"
)
```

### مثال 5: ملخص شامل

```python
summary = weather.get_weather_summary(lat=16.0886, lon=44.9434)

print("الطقس الحالي:", summary['current']['temperature']['current'])
print("التوقعات:", len(summary['forecast_next_5']), "فترة")
```

## أنواع الخرائط المتاحة

- `clouds_new` - خريطة السحب
- `precipitation_new` - خريطة الأمطار
- `wind_new` - خريطة الرياح
- `temp_new` - خريطة الحرارة
- `pressure_new` - خريطة الضغط

## الوحدات المتاحة

- `metric` - مئوية، م/ث، hPa، mm
- `imperial` - فهرنهايت، ميل/ساعة، inHg، inches
- `kelvin` - كلفن، باقي الوحدات مثل metric

## اللغات المتاحة

- `ar` - العربية
- `en` - الإنجليزية
- وغيرها (راجع OpenWeatherMap API documentation)

## ملفات المشروع

- `weather_service.py` - الكلاس الرئيسي
- `weather_service_analysis.md` - التحليل التفصيلي الشامل
- `example_weather_service.py` - أمثلة على الاستخدام
- `WEATHER_SERVICE_README.md` - هذا الملف

## ملاحظات مهمة

1. **OneCall API**: يتطلب اشتراك مدفوع في OpenWeather
2. **الخرائط**: تحتاج `matplotlib` لعرض الخرائط
3. **التخزين المؤقت**: يُنصح بإضافة تخزين مؤقت لتقليل عدد الطلبات
4. **الأمان**: لا تشارك مفتاح API في الكود مباشرة

## المراجع

- [OpenWeatherMap API Documentation](https://openweathermap.org/api)
- [Weather Service Analysis](./weather_service_analysis.md) - التحليل التفصيلي

## الترخيص

هذا المشروع مفتوح المصدر.




