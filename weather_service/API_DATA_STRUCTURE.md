# تحليل بنية البيانات - Weather Service API

## نظرة عامة

هذا الملف يشرح بنية البيانات التي ترجعها جميع الـ endpoints في Weather Service API.

---

## 1. GET /api/v1/weather/current

### الوصف
الطقس الحالي بصيغة منظمة ومنسقة

### بنية الاستجابة

```json
{
  "success": true,
  "data": {
    "location": {
      "lat": 16.0886,
      "lon": 44.9434,
      "city": "اسم المدينة",
      "country": "YE"
    },
    "temperature": {
      "current": 20.3,
      "feels_like": 19.2,
      "min": 18.5,
      "max": 22.1
    },
    "humidity": 31,
    "pressure": 1014,
    "visibility": 10000,
    "wind": {
      "speed": 2.5,
      "direction": 270,
      "gust": null
    },
    "weather": {
      "main": "Clear",
      "description": "سماء صافية",
      "icon": "01d"
    },
    "clouds": 0,
    "rain": {
      "1h": 0.0,
      "3h": 0.0
    },
    "snow": {
      "1h": 0.0,
      "3h": 0.0
    },
    "sun": {
      "sunrise": "2025-12-21T06:20:00+03:00",
      "sunset": "2025-12-21T17:30:00+03:00"
    },
    "datetime": "2025-12-21T12:00:00+03:00"
  },
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

### شرح الحقول

| الحقل | النوع | الوصف |
|------|------|-------|
| `success` | boolean | حالة نجاح الطلب |
| `timestamp` | string | وقت إنشاء الاستجابة (ISO format) |
| `data.location.lat` | float | خط العرض |
| `data.location.lon` | float | خط الطول |
| `data.location.city` | string | اسم المدينة |
| `data.location.country` | string | رمز الدولة |
| `data.temperature.current` | float | درجة الحرارة الحالية (°C) |
| `data.temperature.feels_like` | float | درجة الحرارة المحسوسة (°C) |
| `data.temperature.min` | float | أدنى درجة حرارة (°C) |
| `data.temperature.max` | float | أعلى درجة حرارة (°C) |
| `data.humidity` | int | نسبة الرطوبة (%) |
| `data.pressure` | int | الضغط الجوي (hPa) |
| `data.visibility` | int | مدى الرؤية (متر) |
| `data.wind.speed` | float | سرعة الرياح (م/ث) |
| `data.wind.direction` | int | اتجاه الرياح (درجة، 0-360) |
| `data.wind.gust` | float/null | سرعة الرياح القصوى (م/ث) |
| `data.weather.main` | string | الحالة الرئيسية (Clear, Clouds, Rain, etc.) |
| `data.weather.description` | string | الوصف (بالعربية إذا تم تمرير language=ar) |
| `data.weather.icon` | string | رمز الأيقونة |
| `data.clouds` | int | نسبة الغيوم (%) |
| `data.rain.1h` | float | كمية الأمطار آخر ساعة (mm) |
| `data.rain.3h` | float | كمية الأمطار آخر 3 ساعات (mm) |
| `data.snow.1h` | float | كمية الثلج آخر ساعة (mm) |
| `data.snow.3h` | float | كمية الثلج آخر 3 ساعات (mm) |
| `data.sun.sunrise` | string | وقت الشروق (ISO format) |
| `data.sun.sunset` | string | وقت الغروب (ISO format) |
| `data.datetime` | string | وقت البيانات (ISO format) |

---

## 2. GET /api/v1/weather/current/raw

### الوصف
الطقس الحالي بالصيغة الخام من OpenWeather API

### بنية الاستجابة

```json
{
  "success": true,
  "data": {
    "coord": {
      "lon": 44.9434,
      "lat": 16.0886
    },
    "weather": [
      {
        "id": 800,
        "main": "Clear",
        "description": "سماء صافية",
        "icon": "01d"
      }
    ],
    "base": "stations",
    "main": {
      "temp": 20.3,
      "feels_like": 19.2,
      "temp_min": 18.5,
      "temp_max": 22.1,
      "pressure": 1014,
      "humidity": 31
    },
    "visibility": 10000,
    "wind": {
      "speed": 2.5,
      "deg": 270,
      "gust": 3.2
    },
    "clouds": {
      "all": 0
    },
    "dt": 1703145600,
    "sys": {
      "type": 1,
      "id": 7620,
      "country": "YE",
      "sunrise": 1703125200,
      "sunset": 1703164200
    },
    "timezone": 10800,
    "id": 0,
    "name": "الروضة",
    "cod": 200
    },
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

### ملاحظات مهمة

- `weather` هو **قائمة** وليس قاموس (قد يحتوي على أكثر من عنصر)
- `dt`, `sunrise`, `sunset` هي timestamps (Unix timestamp)
- `timezone` بالثواني (10800 = UTC+3)
- هذا هو نفس تنسيق OpenWeather API مباشرة

---

## 3. GET /api/v1/weather/forecast

### الوصف
توقعات الطقس لـ 5 أيام (كل 3 ساعات)

### بنية الاستجابة

```json
{
  "success": true,
  "count": 40,
  "data": [
    {
      "datetime": "2025-12-21T18:00:00+03:00",
      "temperature": {
        "current": 19.5,
        "feels_like": 18.8,
        "min": 19.5,
        "max": 19.5
      },
      "pressure": 1014,
      "humidity": 35,
      "weather": {
        "main": "Clear",
        "description": "سماء صافية",
        "icon": "01n"
      },
      "clouds": 0,
      "wind": {
        "speed": 2.1,
        "direction": 270,
        "gust": null
      },
      "visibility": 10000,
      "precipitation": {
        "probability": 0,
        "rain_3h": 0.0,
        "snow_3h": 0.0
      }
    }
    // ... المزيد من العناصر (كل 3 ساعات)
  ],
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

### شرح الحقول الإضافية

| الحقل | النوع | الوصف |
|------|------|-------|
| `count` | int | عدد العناصر في القائمة |
| `data[].datetime` | string | وقت التوقعات (ISO format) |
| `data[].precipitation.probability` | float | احتمال هطول الأمطار (0-100%) |
| `data[].precipitation.rain_3h` | float | كمية الأمطار خلال 3 ساعات (mm) |
| `data[].precipitation.snow_3h` | float | كمية الثلج خلال 3 ساعات (mm) |

### ملاحظات

- كل عنصر يمثل فترة 3 ساعات
- العدد الكلي عادة يكون ~40 عنصر (5 أيام × 8 فترات يومياً)
- يمكن استخدام `limit` لتحديد عدد العناصر

---

## 4. GET /api/v1/weather/forecast/daily

### الوصف
التوقعات اليومية (حتى 8 أيام)

### بنية الاستجابة

```json
{
  "success": true,
  "count": 8,
  "data": [
    {
      "date": "2025-12-21",
      "datetime": "2025-12-21T00:00:00+03:00",
      "temperature": {
        "day": 25.0,
        "min": 18.5,
        "max": 27.2,
        "night": 20.1,
        "eve": 23.5,
        "morn": 19.5
      },
      "feels_like": {
        "day": 24.5,
        "night": 19.8,
        "eve": 23.0,
        "morn": 19.2
      },
      "pressure": 1014,
      "humidity": 45,
      "weather": {
        "main": "Clouds",
        "description": "غيوم متناثرة",
        "icon": "03d"
      },
      "wind": {
        "speed": 3.5,
        "direction": 280,
        "gust": 6.2
      },
      "clouds": 40,
      "precipitation": {
        "probability": 20,
        "rain": 0.5,
        "snow": 0.0
      },
      "uv_index": 7.2,
      "sun": {
        "sunrise": "2025-12-21T06:20:00+03:00",
        "sunset": "2025-12-21T17:30:00+03:00"
      }
    }
    // ... المزيد من الأيام
  ],
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

### شرح الحقول الإضافية

| الحقل | النوع | الوصف |
|------|------|-------|
| `data[].date` | string | التاريخ (YYYY-MM-DD) |
| `data[].temperature.day` | float | درجة الحرارة في النهار (°C) |
| `data[].temperature.night` | float | درجة الحرارة في الليل (°C) |
| `data[].temperature.eve` | float | درجة الحرارة في المساء (°C) |
| `data[].temperature.morn` | float | درجة الحرارة في الصباح (°C) |
| `data[].feels_like.day` | float | الإحساس الحراري في النهار (°C) |
| `data[].uv_index` | float | مؤشر الأشعة فوق البنفسجية |
| `data[].precipitation.probability` | float | احتمال هطول الأمطار (0-100%) |

### ملاحظات

- يتطلب OneCall API (قد يحتاج اشتراك مدفوع)
- إذا كان `count: 0`، قد يكون API غير متاح أو يحتاج اشتراك

---

## 5. GET /api/v1/weather/summary

### الوصف
ملخص شامل يجمع الطقس الحالي والتوقعات

### بنية الاستجابة

```json
{
  "success": true,
  "data": {
    "current": {
      // نفس بنية /api/v1/weather/current
    },
    "forecast_next_5": [
      // أول 5 عناصر من /api/v1/weather/forecast
    ],
    "daily_next_3": [
      // أول 3 أيام من /api/v1/weather/forecast/daily
    ],
    "generated_at": "2025-12-21T12:00:00+03:00"
  },
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

### ملاحظات

- يجمع بيانات من endpoints متعددة في استجابة واحدة
- مفيد للحصول على نظرة شاملة سريعة

---

## 6. GET /api/v1/utils/latlon-to-tile

### الوصف
تحويل إحداثيات lat/lon إلى tile coordinates للخرائط

### بنية الاستجابة

```json
{
  "success": true,
  "lat": 16.0886,
  "lon": 44.9434,
  "zoom": 6,
  "tile_x": 39,
  "tile_y": 29,
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

### شرح الحقول

| الحقل | النوع | الوصف |
|------|------|-------|
| `tile_x` | int | إحداثي X للـ tile |
| `tile_y` | int | إحداثي Y للـ tile |
| `zoom` | int | مستوى التكبير (1-18) |

---

## 7. GET /api/v1/weather/map/tile

### الوصف
معلومات tile لخريطة الطقس

### بنية الاستجابة

```json
{
  "success": true,
  "layer": "clouds_new",
  "lat": 16.0886,
  "lon": 44.9434,
  "zoom": 6,
  "tile_shape": [256, 256, 3],
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

### أنواع الطبقات (layers)

- `clouds_new` - خريطة السحب
- `precipitation_new` - خريطة الأمطار
- `wind_new` - خريطة الرياح
- `temp_new` - خريطة الحرارة
- `pressure_new` - خريطة الضغط

### ملاحظات

- `tile_shape` يحدد أبعاد الصورة [height, width, channels]
- الصورة الفعلية (numpy array) غير مرسلة في JSON (حجم كبير)
- يمكن استخدام tile coordinates لبناء خريطة كاملة

---

## استخدام البيانات

### Python Example

```python
import requests

BASE_URL = "http://localhost:4499"

# الحصول على الطقس الحالي
response = requests.get(f"{BASE_URL}/api/v1/weather/current", params={
    "lat": 16.0886,
    "lon": 44.9434,
    "language": "ar"
})

data = response.json()

if data['success']:
    weather_data = data['data']
    temp = weather_data['temperature']['current']
    description = weather_data['weather']['description']
    print(f"Temperature: {temp}°C, Weather: {description}")
```

### JavaScript Example

```javascript
const BASE_URL = 'http://localhost:4499';

fetch(`${BASE_URL}/api/v1/weather/current?lat=16.0886&lon=44.9434&language=ar`)
  .then(response => response.json())
  .then(data => {
    if (data.success) {
      const temp = data.data.temperature.current;
      const desc = data.data.weather.description;
      console.log(`Temperature: ${temp}°C, Weather: ${desc}`);
    }
  });
```

---

## ملاحظات عامة

1. **الأوقات**: جميع الأوقات بصيغة ISO 8601 مع المنطقة الزمنية
2. **الوحدات**: جميع الوحدات حسب `units` parameter (metric/imperial/kelvin)
3. **اللغة**: الوصف بالعربية إذا تم تمرير `language=ar`
4. **الأخطاء**: في حالة الخطأ، `success: false` و `error` يحتوي على رسالة الخطأ

---

**تاريخ الإنشاء**: 2025-12-21  
**الإصدار**: 1.0.0




