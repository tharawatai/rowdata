# تحليل تفصيلي لخدمة الطقس (Weather Service)

## نظرة عامة

خدمة الطقس (`WeatherService`) هي كلاس متكامل لإدارة جميع عمليات جلب ومعالجة بيانات الطقس من OpenWeatherMap API. تم تصميمها لتكون واجهة موحدة ومنظمة للحصول على بيانات الطقس المختلفة.

---

## 1. البنية المعمارية

### 1.1 الهيكل العام

```
WeatherService
├── التهيئة والإعداد (__init__)
├── الطقس الحالي (Current Weather)
├── التوقعات (Forecast)
├── OneCall API (بيانات شاملة)
├── خرائط الطقس (Weather Maps)
└── دوال مساعدة (Helper Functions)
```

### 1.2 المكونات الرئيسية

#### **API Endpoints المستخدمة:**
- **Current Weather API**: `https://api.openweathermap.org/data/2.5/weather`
- **Forecast API**: `https://api.openweathermap.org/data/2.5/forecast`
- **OneCall API**: `https://api.openweathermap.org/data/3.0/onecall`
- **Tile Maps API**: `https://tile.openweathermap.org/map`

#### **المتغيرات الأساسية:**
- `api_key`: مفتاح OpenWeather API
- `default_language`: اللغة الافتراضية (ar, en, etc.)
- `default_units`: وحدة القياس الافتراضية (metric, imperial, kelvin)
- `default_timezone`: المنطقة الزمنية الافتراضية (UTC+3 لليمن)

---

## 2. الـ Endpoints (Methods) المتاحة

### 2.1 قسم الطقس الحالي (Current Weather)

#### **`get_current_weather(lat, lon, units=None, language=None)`**

**الوصف:** الحصول على بيانات الطقس الحالي من OpenWeather API

**المعاملات المستلمة:**
- `lat` (float): خط العرض (مطلوب)
- `lon` (float): خط الطول (مطلوب)
- `units` (str, optional): وحدة القياس (metric, imperial, kelvin)
- `language` (str, optional): لغة الوصف (ar, en, etc.)

**البيانات المرجعة (JSON):**
```json
{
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
    "temp": 21.58,
    "feels_like": 21.13,
    "temp_min": 21.58,
    "temp_max": 21.58,
    "pressure": 1014,
    "humidity": 51
  },
  "visibility": 10000,
  "wind": {
    "speed": 1.89,
    "deg": 273
  },
  "clouds": {
    "all": 6
  },
  "dt": 1702849200,
  "sys": {
    "type": 1,
    "id": 7620,
    "country": "YE",
    "sunrise": 1702794071,
    "sunset": 1702834291
  },
  "timezone": 10800,
  "id": 0,
  "name": "",
  "cod": 200
}
```

---

#### **`get_current_weather_formatted(lat, lon, units=None, language=None)`**

**الوصف:** الحصول على بيانات الطقس الحالي بصيغة منظمة ومنسقة

**المعاملات المستلمة:**
- نفس معاملات `get_current_weather()`

**البيانات المرجعة (JSON منظم):**
```json
{
  "location": {
    "lat": 16.0886,
    "lon": 44.9434,
    "city": "المدينة",
    "country": "YE"
  },
  "temperature": {
    "current": 21.58,
    "feels_like": 21.13,
    "min": 21.58,
    "max": 21.58
  },
  "humidity": 51,
  "pressure": 1014,
  "visibility": 10000,
  "wind": {
    "speed": 1.89,
    "direction": 273,
    "gust": null
  },
  "weather": {
    "main": "Clear",
    "description": "سماء صافية",
    "icon": "01d"
  },
  "clouds": 6,
  "rain": {
    "1h": 0.0,
    "3h": 0.0
  },
  "snow": {
    "1h": 0.0,
    "3h": 0.0
  },
  "sun": {
    "sunrise": "2025-12-18T06:21:42+03:00",
    "sunset": "2025-12-18T17:31:57+03:00"
  },
  "datetime": "2025-12-18T12:00:00+03:00"
}
```

**ملاحظات:**
- جميع الأوقات محولة إلى المنطقة الزمنية الافتراضية
- الوحدات متوافقة مع `units` المحدد (metric = مئوية، imperial = فهرنهايت)
- البيانات منظمة في هيكل واضح وسهل الاستخدام

---

### 2.2 قسم التوقعات (Forecast)

#### **`get_forecast(lat, lon, units=None, language=None, cnt=None)`**

**الوصف:** الحصول على توقعات الطقس لـ 5 أيام (كل 3 ساعات)

**المعاملات المستلمة:**
- `lat` (float): خط العرض (مطلوب)
- `lon` (float): خط الطول (مطلوب)
- `units` (str, optional): وحدة القياس
- `language` (str, optional): اللغة
- `cnt` (int, optional): عدد الفترات المطلوبة (افتراضي: كل الفترات ~40)

**البيانات المرجعة (JSON):**
```json
{
  "cod": "200",
  "message": 0,
  "cnt": 40,
  "list": [
    {
      "dt": 1702849200,
      "main": {
        "temp": 21.13,
        "feels_like": 20.84,
        "temp_min": 21.13,
        "temp_max": 21.13,
        "pressure": 1014,
        "sea_level": 1014,
        "grnd_level": 1000,
        "humidity": 59,
        "temp_kf": 0
      },
      "weather": [
        {
          "id": 800,
          "main": "Clear",
          "description": "سماء صافية",
          "icon": "01n"
        }
      ],
      "clouds": {
        "all": 6
      },
      "wind": {
        "speed": 3.03,
        "deg": 273,
        "gust": 5.2
      },
      "visibility": 10000,
      "pop": 0,
      "rain": {
        "3h": 0
      },
      "sys": {
        "pod": "n"
      },
      "dt_txt": "2025-12-17 21:00:00"
    }
    // ... المزيد من الفترات
  ],
  "city": {
    "id": 0,
    "name": "",
    "coord": {
      "lat": 16.0886,
      "lon": 44.9434
    },
    "country": "YE",
    "population": 0,
    "timezone": 10800,
    "sunrise": 1702794071,
    "sunset": 1702834291
  }
}
```

---

#### **`get_forecast_formatted(lat, lon, units=None, language=None, limit=None)`**

**الوصف:** الحصول على التوقعات بصيغة منظمة

**المعاملات المستلمة:**
- `lat`, `lon`, `units`, `language`: نفس المعاملات السابقة
- `limit` (int, optional): الحد الأقصى لعدد الفترات

**البيانات المرجعة (List of JSON):**
```json
[
  {
    "datetime": "2025-12-17T21:00:00+03:00",
    "temperature": {
      "current": 21.13,
      "feels_like": 20.84,
      "min": 21.13,
      "max": 21.13
    },
    "pressure": 1014,
    "humidity": 59,
    "weather": {
      "main": "Clear",
      "description": "سماء صافية",
      "icon": "01n"
    },
    "clouds": 6,
    "wind": {
      "speed": 3.03,
      "direction": 273,
      "gust": 5.2
    },
    "visibility": 10000,
    "precipitation": {
      "probability": 0,
      "rain_3h": 0.0,
      "snow_3h": 0.0
    }
  }
  // ... المزيد من الفترات
]
```

**ملاحظات:**
- كل عنصر يمثل فترة زمنية (3 ساعات)
- `probability` محولة إلى نسبة مئوية (0-100)
- الأوقات محولة إلى المنطقة الزمنية الافتراضية

---

### 2.3 قسم OneCall API

#### **`get_onecall(lat, lon, units=None, language=None, exclude=None)`**

**الوصف:** الحصول على بيانات شاملة للطقس (الطقس الحالي، ساعاتي، يومي، تنبيهات)

**المعاملات المستلمة:**
- `lat`, `lon`, `units`, `language`: نفس المعاملات السابقة
- `exclude` (List[str], optional): قائمة البيانات المستثناة
  - `"current"`: الطقس الحالي
  - `"minutely"`: التوقعات الدقيقة (دقيقة بدقيقة)
  - `"hourly"`: التوقعات الساعاتية
  - `"daily"`: التوقعات اليومية
  - `"alerts"`: التنبيهات

**البيانات المرجعة (JSON):**
```json
{
  "lat": 16.0886,
  "lon": 44.9434,
  "timezone": "Asia/Aden",
  "timezone_offset": 10800,
  "current": {
    "dt": 1702849200,
    "sunrise": 1702794071,
    "sunset": 1702834291,
    "temp": 21.58,
    "feels_like": 21.13,
    "pressure": 1014,
    "humidity": 51,
    "dew_point": 10.5,
    "uvi": 5.2,
    "clouds": 6,
    "visibility": 10000,
    "wind_speed": 1.89,
    "wind_deg": 273,
    "weather": [
      {
        "id": 800,
        "main": "Clear",
        "description": "سماء صافية",
        "icon": "01d"
      }
    ]
  },
  "hourly": [
    // توقعات ساعاتية (48 ساعة)
  ],
  "daily": [
    // توقعات يومية (8 أيام)
  ],
  "alerts": [
    // تنبيهات الطقس (إن وجدت)
  ]
}
```

**ملاحظات:**
- يتطلب اشتراك مدفوع في OpenWeather (OneCall API 3.0)
- يوفر بيانات أكثر تفصيلاً من APIs الأخرى
- يمكن استثناء أقسام معينة لتقليل حجم البيانات

---

#### **`get_daily_forecast(lat, lon, units=None, language=None, days=8)`**

**الوصف:** الحصول على التوقعات اليومية (حتى 8 أيام)

**المعاملات المستلمة:**
- `lat`, `lon`, `units`, `language`: نفس المعاملات السابقة
- `days` (int): عدد الأيام (1-8، افتراضي: 8)

**البيانات المرجعة (List of JSON):**
```json
[
  {
    "date": "2025-12-18",
    "datetime": "2025-12-18T00:00:00+03:00",
    "temperature": {
      "day": 25.5,
      "min": 19.2,
      "max": 26.8,
      "night": 20.1,
      "eve": 23.5,
      "morn": 19.5
    },
    "feels_like": {
      "day": 25.0,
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
      "sunrise": "2025-12-18T06:21:42+03:00",
      "sunset": "2025-12-18T17:31:57+03:00"
    }
  }
  // ... المزيد من الأيام
]
```

**ملاحظات:**
- يعتمد على OneCall API
- يوفر بيانات مفصلة لكل يوم (صباح، ظهر، مساء، ليلة)
- يشمل مؤشر الأشعة فوق البنفسجية (UV Index)

---

### 2.4 قسم خرائط الطقس (Weather Maps)

#### **`get_weather_map_tile(layer, lat, lon, zoom)`**

**الوصف:** الحصول على tile لخريطة الطقس

**المعاملات المستلمة:**
- `layer` (str): نوع الطبقة (مطلوب)
  - `"clouds_new"`: خريطة السحب
  - `"precipitation_new"`: خريطة الأمطار
  - `"wind_new"`: خريطة الرياح
  - `"temp_new"`: خريطة الحرارة
  - `"pressure_new"`: خريطة الضغط
- `lat` (float): خط العرض (مطلوب)
- `lon` (float): خط الطول (مطلوب)
- `zoom` (int): مستوى التكبير (1-18، مطلوب)

**البيانات المرجعة:**
- `np.ndarray`: مصفوفة numpy للصورة (PNG) أو `None` في حالة الخطأ

**ملاحظات:**
- كل tile يمثل منطقة محددة على الخريطة
- يجب دمج عدة tiles لعرض منطقة أكبر
- الصور بصيغة PNG

---

#### **`show_weather_map(layer, lat, lon, zoom=6, title=None, save_path=None)`**

**الوصف:** عرض خريطة الطقس باستخدام matplotlib

**المعاملات المستلمة:**
- `layer`, `lat`, `lon`, `zoom`: نفس معاملات `get_weather_map_tile()`
- `title` (str, optional): عنوان الخريطة
- `save_path` (str, optional): مسار حفظ الصورة

**البيانات المرجعة:**
- `None` (يعرض الخريطة مباشرة)

---

#### **`latlon_to_tile(lat, lon, zoom)`**

**الوصف:** تحويل إحداثيات lat/lon إلى tile coordinates

**المعاملات المستلمة:**
- `lat` (float): خط العرض
- `lon` (float): خط الطول
- `zoom` (int): مستوى التكبير

**البيانات المرجعة:**
- `Tuple[int, int]`: (x_tile, y_tile)

---

### 2.5 دوال مساعدة (Helper Functions)

#### **`print_current_weather(lat, lon)`**

**الوصف:** طباعة بيانات الطقس الحالي بشكل منسق في وحدة التحكم

**المعاملات المستلمة:**
- `lat` (float): خط العرض
- `lon` (float): خط الطول

**البيانات المرجعة:**
- `None` (يطبع النتائج مباشرة)

**مثال على المخرجات:**
```
==================================================
الطقس الحالي:
==================================================
الموقع: المدينة, YE

درجة الحرارة:
  الحالية: 21.58°C
  الإحساس: 21.13°C
  الصغرى: 21.58°C
  الكبرى: 21.58°C

الرطوبة: 51%
الضغط الجوي: 1014 hPa

الرياح:
  السرعة: 1.89 م/ث
  الاتجاه: 273°

حالة الطقس: سماء صافية
الغيوم: 6%

الشروق: 2025-12-18T06:21:42+03:00
الغروب: 2025-12-18T17:31:57+03:00
==================================================
```

---

#### **`get_weather_summary(lat, lon)`**

**الوصف:** الحصول على ملخص شامل لبيانات الطقس (الحالي + توقعات)

**المعاملات المستلمة:**
- `lat` (float): خط العرض
- `lon` (float): خط الطول

**البيانات المرجعة (JSON):**
```json
{
  "current": {
    // بيانات الطقس الحالي (من get_current_weather_formatted)
  },
  "forecast_next_5": [
    // أول 5 فترات من التوقعات (من get_forecast_formatted)
  ],
  "daily_next_3": [
    // أول 3 أيام من التوقعات اليومية (من get_daily_forecast)
  ],
  "generated_at": "2025-12-18T12:00:00+03:00"
}
```

---

## 3. أمثلة على الاستخدام

### 3.1 مثال أساسي

```python
from weather_service import WeatherService

# إنشاء خدمة الطقس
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

### 3.2 الحصول على التوقعات

```python
# التوقعات لـ 5 أيام (كل 3 ساعات)
forecast = weather.get_forecast_formatted(
    lat=16.0886,
    lon=44.9434,
    limit=5
)

for period in forecast:
    print(f"{period['datetime']}: {period['temperature']['current']}°C")
```

### 3.3 التوقعات اليومية

```python
# التوقعات اليومية لـ 8 أيام
daily = weather.get_daily_forecast(
    lat=16.0886,
    lon=44.9434,
    days=8
)

for day in daily:
    print(f"{day['date']}: {day['temperature']['min']}°C - {day['temperature']['max']}°C")
```

### 3.4 عرض خريطة الطقس

```python
# عرض خريطة السحب
weather.show_weather_map(
    layer="clouds_new",
    lat=16.0886,
    lon=44.9434,
    zoom=6,
    title="خريطة السحب",
    save_path="clouds_map.png"
)
```

### 3.5 ملخص شامل

```python
# الحصول على ملخص شامل
summary = weather.get_weather_summary(
    lat=16.0886,
    lon=44.9434
)

print("الطقس الحالي:", summary['current']['temperature']['current'])
print("التوقعات القادمة:", len(summary['forecast_next_5']), "فترة")
print("الأيام القادمة:", len(summary['daily_next_3']), "يوم")
```

### 3.6 طباعة منسقة

```python
# طباعة بيانات الطقس بشكل منسق
weather.print_current_weather(
    lat=16.0886,
    lon=44.9434
)
```

---

## 4. أنواع البيانات والوحدات

### 4.1 وحدات القياس (Units)

- **metric**: 
  - الحرارة: مئوية (°C)
  - الرياح: م/ث (m/s)
  - الضغط: hPa
  - الأمطار: mm

- **imperial**: 
  - الحرارة: فهرنهايت (°F)
  - الرياح: ميل/ساعة (mph)
  - الضغط: inHg
  - الأمطار: inches

- **kelvin**: 
  - الحرارة: كلفن (K)
  - باقي الوحدات مثل metric

### 4.2 أنواع البيانات المسترجعة

| النوع | الوصف | مثال |
|------|-------|------|
| `float` | درجات الحرارة، الرطوبة، الضغط | `21.58`, `51.0` |
| `int` | الاتجاهات (درجات)، النسب المئوية | `273`, `51` |
| `str` | الوصف، المدينة، الدولة | `"سماء صافية"`, `"YE"` |
| `datetime` | الأوقات (شروق، غروب، تاريخ) | `"2025-12-18T06:21:42+03:00"` |
| `dict` | البيانات المتداخلة (temperature, wind) | `{"current": 21.58, "min": 19.2}` |
| `list` | قوائم البيانات (forecast, daily) | `[{...}, {...}]` |
| `np.ndarray` | صور الخرائط | مصفوفة numpy للصورة |

---

## 5. معالجة الأخطاء

### 5.1 أنواع الأخطاء المحتملة

1. **خطأ في المفتاح (API Key)**:
   - إذا كان المفتاح غير صحيح أو منتهي
   - الرسالة: `"Invalid API key"`

2. **خطأ في الإحداثيات**:
   - إذا كانت الإحداثيات خارج النطاق المسموح
   - الرسالة: `"wrong latitude"` أو `"wrong longitude"`

3. **خطأ في الاتصال**:
   - إذا فشل الاتصال بالخادم
   - الرسالة: `"خطأ في جلب بيانات الطقس: {error}"`

4. **خطأ في OneCall API**:
   - إذا لم يكن الاشتراك يدعم OneCall API 3.0
   - الرسالة: `"Unauthorized"` أو `"Forbidden"`

### 5.2 التعامل مع الأخطاء

جميع الدوال تحتوي على `try-except` للتعامل مع الأخطاء وترجع:
- `{}` (قاموس فارغ) في حالة الأخطاء في `get_current_weather()`, `get_forecast()`, `get_onecall()`
- `[]` (قائمة فارغة) في حالة الأخطاء في `get_forecast_formatted()`, `get_daily_forecast()`
- `None` في حالة الأخطاء في `get_weather_map_tile()`

---

## 6. التوصيات والممارسات الجيدة

### 6.1 الاستخدام الأمثل

1. **استخدام البيانات المنظمة**: استخدم الدوال `*_formatted()` للحصول على بيانات منظمة وسهلة الاستخدام
2. **التحقق من البيانات**: تحقق دائماً من أن البيانات المرجعة ليست فارغة قبل الاستخدام
3. **حفظ المفتاح**: استخدم متغيرات البيئة لحفظ مفتاح API
4. **التخزين المؤقت**: فكر في إضافة تخزين مؤقت للبيانات لتقليل عدد الطلبات

### 6.2 الأداء

1. **الحد من الطلبات**: استخدم `limit` لتقليل عدد الفترات المرجعة عند الحاجة
2. **استخدام exclude**: استخدم `exclude` في OneCall API لتقليل حجم البيانات
3. **الخرائط**: استخدم مستوى تكبير مناسب (`zoom`) حسب احتياجك

### 6.3 الأمان

1. **لا تشارك المفتاح**: لا تقم بإضافة مفتاح API في الكود مباشرة
2. **استخدم متغيرات البيئة**: استخدم `.env` أو متغيرات البيئة لحفظ المفتاح

---

## 7. ملخص الـ Endpoints

| Endpoint (Method) | الوصف | المدخلات | المخرجات |
|------------------|-------|----------|----------|
| `get_current_weather()` | الطقس الحالي (خام) | lat, lon, units, language | JSON خام |
| `get_current_weather_formatted()` | الطقس الحالي (منظم) | lat, lon, units, language | JSON منظم |
| `get_forecast()` | التوقعات 5 أيام (خام) | lat, lon, units, language, cnt | JSON خام |
| `get_forecast_formatted()` | التوقعات (منظم) | lat, lon, units, language, limit | List[JSON] |
| `get_onecall()` | بيانات شاملة (خام) | lat, lon, units, language, exclude | JSON خام |
| `get_daily_forecast()` | توقعات يومية (منظم) | lat, lon, units, language, days | List[JSON] |
| `get_weather_map_tile()` | tile خريطة الطقس | layer, lat, lon, zoom | np.ndarray |
| `show_weather_map()` | عرض خريطة الطقس | layer, lat, lon, zoom, title, save_path | None (عرض) |
| `print_current_weather()` | طباعة الطقس | lat, lon | None (طباعة) |
| `get_weather_summary()` | ملخص شامل | lat, lon | JSON شامل |
| `latlon_to_tile()` | تحويل إحداثيات | lat, lon, zoom | Tuple[int, int] |

---

## 8. التطوير المستقبلي

### 8.1 تحسينات مقترحة

1. **التخزين المؤقت (Caching)**: إضافة تخزين مؤقت للبيانات لتقليل عدد الطلبات
2. **Batch Requests**: إمكانية جلب بيانات لعدة مواقع في طلب واحد
3. **Webhooks**: إضافة دعم للإشعارات عند تغير الطقس
4. **التنبيهات (Alerts)**: معالجة وتحليل تنبيهات الطقس
5. **الإحصائيات**: إضافة دوال لتحليل إحصائيات الطقس (متوسطات، اتجاهات)

### 8.2 تكامل محتمل

1. **قاعدة البيانات**: حفظ البيانات في قاعدة بيانات للتحليل اللاحق
2. **API Server**: إنشاء REST API server لخدمة الطقس
3. **Dashboard**: إنشاء لوحة تحكم لعرض بيانات الطقس
4. **التنبيهات**: إرسال تنبيهات عند ظروف طقس معينة

---

## 9. المراجع

- [OpenWeatherMap API Documentation](https://openweathermap.org/api)
- [Current Weather API](https://openweathermap.org/current)
- [5 Day / 3 Hour Forecast API](https://openweathermap.org/forecast5)
- [One Call API 3.0](https://openweathermap.org/api/one-call-3)
- [Weather Maps](https://openweathermap.org/api/weathermaps)

---

**تاريخ الإنشاء:** 2025-12-18  
**آخر تحديث:** 2025-12-18




