# Weather Service API - قائمة شاملة بجميع الـ Endpoints

**الإصدار**: 1.0.0  
**البورت**: 4499  
**Base URL**: `http://localhost:4499`

---

## 📋 الفهرس

1. [General Endpoints](#1-general-endpoints)
2. [Weather Endpoints (نقاط إحداثية)](#2-weather-endpoints-نقاط-إحداثية)
3. [Weather - Polygon Endpoints](#3-weather---polygon-endpoints)
4. [Maps Endpoints](#4-maps-endpoints)
5. [Utils Endpoints](#5-utils-endpoints)
6. [ملخص شامل](#6-ملخص-شامل)

---

## 1. General Endpoints

### 1.1 GET `/`

**الوصف**: الـ endpoint الرئيسي للخدمة

**Method**: `GET`  
**Tags**: `General`

#### ✅ ما يستقبله:
لا يوجد (endpoint بسيط)

#### 📤 ما يرسله:
```json
{
  "service": "Weather Service API",
  "version": "1.0.0",
  "status": "running",
  "docs": "/docs"
}
```

#### 📝 مثال:
```bash
curl http://localhost:4499/
```

---

### 1.2 GET `/health`

**الوصف**: فحص صحة الخدمة

**Method**: `GET`  
**Tags**: `General`

#### ✅ ما يستقبله:
لا يوجد

#### 📤 ما يرسله:
```json
{
  "status": "healthy",
  "service": "Weather Service",
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

#### 📝 مثال:
```bash
curl http://localhost:4499/health
```

---

## 2. Weather Endpoints (نقاط إحداثية)

### 2.1 GET `/api/v1/weather/current`

**الوصف**: الحصول على بيانات الطقس الحالي لنقطة إحداثية

**Method**: `GET`  
**Tags**: `Weather`  
**Response Model**: `WeatherResponse`

#### ✅ ما يستقبله (Query Parameters):
| المعامل | النوع | مطلوب | الوصف | القيم المقبولة |
|--------|------|-------|-------|----------------|
| `lat` | float | ✅ نعم | خط العرض | -90 إلى 90 |
| `lon` | float | ✅ نعم | خط الطول | -180 إلى 180 |
| `units` | string | ❌ لا | وحدة القياس | `metric`, `imperial`, `kelvin` |
| `language` | string | ❌ لا | اللغة | `ar`, `en`, etc. |

#### 📤 ما يرسله:
```json
{
  "success": true,
  "data": {
    "location": {
      "name": "الروضة",
      "country": "YE",
      "lat": 16.0961,
      "lon": 44.9463
    },
    "temperature": {
      "current": 20.3,
      "feels_like": 19.2,
      "min": 18.5,
      "max": 22.0
    },
    "weather": {
      "main": "Clear",
      "description": "سماء صافية",
      "icon": "01d"
    },
    "pressure": 1014,
    "humidity": 31,
    "visibility": 10000,
    "wind": {
      "speed": 2.1,
      "direction": 270,
      "gust": null
    },
    "clouds": 0,
    "sunrise": "2025-12-21T05:45:00+03:00",
    "sunset": "2025-12-21T17:30:00+03:00",
    "datetime": "2025-12-21T12:00:00+03:00"
  },
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

#### 📝 مثال:
```bash
curl "http://localhost:4499/api/v1/weather/current?lat=16.0961&lon=44.9463&units=metric&language=ar"
```

---

### 2.2 GET `/api/v1/weather/current/raw`

**الوصف**: الحصول على بيانات الطقس الحالي (خام - كما تأتي من OpenWeather API)

**Method**: `GET`  
**Tags**: `Weather`

#### ✅ ما يستقبله (Query Parameters):
| المعامل | النوع | مطلوب | الوصف |
|--------|------|-------|-------|
| `lat` | float | ✅ نعم | خط العرض |
| `lon` | float | ✅ نعم | خط الطول |
| `units` | string | ❌ لا | وحدة القياس |
| `language` | string | ❌ لا | اللغة |

#### 📤 ما يرسله:
```json
{
  "success": true,
  "data": {
    "coord": {"lon": 44.9463, "lat": 16.0961},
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
      "temp_max": 22.0,
      "pressure": 1014,
      "humidity": 31
    },
    "visibility": 10000,
    "wind": {
      "speed": 2.1,
      "deg": 270
    },
    "clouds": {"all": 0},
    "dt": 1703156400,
    "sys": {
      "type": 1,
      "id": 7891,
      "country": "YE",
      "sunrise": 1703124300,
      "sunset": 1703165400
    },
    "timezone": 10800,
    "id": 7891,
    "name": "الروضة",
    "cod": 200
  },
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

#### 📝 مثال:
```bash
curl "http://localhost:4499/api/v1/weather/current/raw?lat=16.0961&lon=44.9463"
```

---

### 2.3 GET `/api/v1/weather/forecast`

**الوصف**: الحصول على توقعات الطقس لـ 5 أيام (كل 3 ساعات)

**Method**: `GET`  
**Tags**: `Weather`  
**Response Model**: `ForecastResponse`

#### ✅ ما يستقبله (Query Parameters):
| المعامل | النوع | مطلوب | الوصف | القيم المقبولة |
|--------|------|-------|-------|----------------|
| `lat` | float | ✅ نعم | خط العرض | -90 إلى 90 |
| `lon` | float | ✅ نعم | خط الطول | -180 إلى 180 |
| `units` | string | ❌ لا | وحدة القياس | `metric`, `imperial`, `kelvin` |
| `language` | string | ❌ لا | اللغة | `ar`, `en`, etc. |
| `limit` | int | ❌ لا | الحد الأقصى لعدد الفترات | 1 إلى 40 |

#### 📤 ما يرسله:
```json
{
  "success": true,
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
  "count": 40,
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

#### 📝 مثال:
```bash
curl "http://localhost:4499/api/v1/weather/forecast?lat=16.0961&lon=44.9463&limit=5&language=ar"
```

---

### 2.4 GET `/api/v1/weather/forecast/daily`

**الوصف**: الحصول على التوقعات اليومية (حتى 8 أيام)

**Method**: `GET`  
**Tags**: `Weather`  
**Response Model**: `ForecastResponse`

#### ✅ ما يستقبله (Query Parameters):
| المعامل | النوع | مطلوب | الوصف | القيم المقبولة |
|--------|------|-------|-------|----------------|
| `lat` | float | ✅ نعم | خط العرض | -90 إلى 90 |
| `lon` | float | ✅ نعم | خط الطول | -180 إلى 180 |
| `units` | string | ❌ لا | وحدة القياس | `metric`, `imperial`, `kelvin` |
| `language` | string | ❌ لا | اللغة | `ar`, `en`, etc. |
| `days` | int | ❌ لا | عدد الأيام | 1 إلى 8 (افتراضي: 8) |

#### 📤 ما يرسله:
```json
{
  "success": true,
  "data": [
    {
      "date": "2025-12-21",
      "temperature": {
        "min": 18.5,
        "max": 25.0,
        "day": 23.0,
        "night": 20.0,
        "eve": 22.5,
        "morn": 19.0
      },
      "pressure": 1014,
      "humidity": 31,
      "weather": {
        "main": "Clear",
        "description": "سماء صافية",
        "icon": "01d"
      },
      "clouds": 0,
      "wind": {
        "speed": 2.1,
        "direction": 270
      },
      "precipitation": {
        "probability": 0,
        "rain": 0.0,
        "snow": 0.0
      },
      "sunrise": "2025-12-21T05:45:00+03:00",
      "sunset": "2025-12-21T17:30:00+03:00",
      "moonrise": "2025-12-21T14:00:00+03:00",
      "moonset": "2025-12-21T02:00:00+03:00"
    }
    // ... المزيد من الأيام
  ],
  "count": 8,
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

#### 📝 مثال:
```bash
curl "http://localhost:4499/api/v1/weather/forecast/daily?lat=16.0961&lon=44.9463&days=3&language=ar"
```

---

### 2.5 GET `/api/v1/weather/summary`

**الوصف**: الحصول على ملخص شامل لبيانات الطقس (الحالي + توقعات)

**Method**: `GET`  
**Tags**: `Weather`  
**Response Model**: `WeatherResponse`

#### ✅ ما يستقبله (Query Parameters):
| المعامل | النوع | مطلوب | الوصف | القيم المقبولة |
|--------|------|-------|-------|----------------|
| `lat` | float | ✅ نعم | خط العرض | -90 إلى 90 |
| `lon` | float | ✅ نعم | خط الطول | -180 إلى 180 |

#### 📤 ما يرسله:
```json
{
  "success": true,
  "data": {
    "summary": {
      "current": {
        "location": {...},
        "temperature": {...},
        "weather": {...}
      },
      "forecast_next_5": [
        // أول 5 فترات من التوقعات
      ],
      "daily_next_3": [
        // أول 3 أيام من التوقعات اليومية
      ],
      "generated_at": "2025-12-21T12:00:00+03:00"
    }
  },
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

#### 📝 مثال:
```bash
curl "http://localhost:4499/api/v1/weather/summary?lat=16.0961&lon=44.9463"
```

---

## 3. Weather - Polygon Endpoints

جميع Polygon endpoints تستخدم نفس البنية الموحدة للاستجابة:

```json
{
  "success": true,
  "polygon": {
    "coordinates": [[lat1, lon1], [lat2, lon2], ...],
    "center": {
      "lat": 16.0961,
      "lon": 44.94635
    },
    "points_count": 4
  },
  "data": {
    // البيانات حسب نوع الـ endpoint
  },
  "metadata": {
    "type": "current|forecast|daily_forecast|summary|datetime_specific",
    "units": "metric",
    "language": "ar",
    "note": "ملاحظات إضافية"
  },
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

---

### 3.1 POST `/api/v1/weather/polygon/current`

**الوصف**: الحصول على بيانات الطقس الحالي لمنطقة محددة بـ Polygon

**Method**: `POST`  
**Tags**: `Weather - Polygon`  
**Response Model**: `PolygonWeatherResponse`

#### ✅ ما يستقبله (Request Body - JSON):
```json
{
  "coordinates": [
    [16.0961, 44.9463],
    [16.0960, 44.9463],
    [16.0961, 44.9464],
    [16.0962, 44.9464]
  ],
  "language": "ar",
  "units": "metric"
}
```

| الحقل | النوع | مطلوب | الوصف | القيم المقبولة |
|------|------|-------|-------|----------------|
| `coordinates` | array | ✅ نعم | قائمة إحداثيات Polygon ([[lat, lon], ...]) | على الأقل 3 نقاط |
| `units` | string | ❌ لا | وحدة القياس | `metric`, `imperial`, `kelvin` |
| `language` | string | ❌ لا | اللغة | `ar`, `en`, etc. |

#### 📤 ما يرسله:
```json
{
  "success": true,
  "polygon": {
    "coordinates": [[16.0961, 44.9463], [16.0960, 44.9463], ...],
    "center": {"lat": 16.0961, "lon": 44.94635},
    "points_count": 4
  },
  "data": {
    "location": {...},
    "temperature": {...},
    "weather": {...},
    ...
  },
  "metadata": {
    "type": "current",
    "note": "البيانات مأخوذة من النقطة المركزية للمنطقة",
    "units": "metric",
    "language": "ar"
  },
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

#### 📝 مثال:
```bash
curl -X POST "http://localhost:4499/api/v1/weather/polygon/current" \
  -H "Content-Type: application/json" \
  -d '{
    "coordinates": [[16.0961, 44.9463], [16.0960, 44.9463], [16.0961, 44.9464]],
    "language": "ar"
  }'
```

---

### 3.2 POST `/api/v1/weather/polygon/forecast`

**الوصف**: الحصول على توقعات الطقس (5 أيام كل 3 ساعات) لمنطقة محددة بـ Polygon

**Method**: `POST`  
**Tags**: `Weather - Polygon`  
**Response Model**: `PolygonWeatherResponse`

#### ✅ ما يستقبله (Request Body - JSON):
```json
{
  "coordinates": [[16.0961, 44.9463], ...],
  "language": "ar",
  "units": "metric",
  "limit": 10
}
```

| الحقل | النوع | مطلوب | الوصف | القيم المقبولة |
|------|------|-------|-------|----------------|
| `coordinates` | array | ✅ نعم | قائمة إحداثيات Polygon | على الأقل 3 نقاط |
| `units` | string | ❌ لا | وحدة القياس | `metric`, `imperial`, `kelvin` |
| `language` | string | ❌ لا | اللغة | `ar`, `en`, etc. |
| `limit` | int | ❌ لا | الحد الأقصى لعدد الفترات | 1 إلى 40 |

#### 📤 ما يرسله:
```json
{
  "success": true,
  "polygon": {...},
  "data": {
    "forecast": [
      {
        "datetime": "2025-12-21T18:00:00+03:00",
        "temperature": {...},
        "weather": {...},
        ...
      }
      // ... المزيد
    ],
    "count": 10
  },
  "metadata": {
    "type": "forecast",
    "limit": 10,
    "note": "التوقعات مأخوذة من النقطة المركزية للمنطقة",
    ...
  },
  "timestamp": "..."
}
```

#### 📝 مثال:
```bash
curl -X POST "http://localhost:4499/api/v1/weather/polygon/forecast" \
  -H "Content-Type: application/json" \
  -d '{
    "coordinates": [[16.0961, 44.9463], ...],
    "limit": 5
  }'
```

---

### 3.3 POST `/api/v1/weather/polygon/forecast/daily`

**الوصف**: الحصول على التوقعات اليومية (حتى 8 أيام) لمنطقة محددة بـ Polygon

**Method**: `POST`  
**Tags**: `Weather - Polygon`  
**Response Model**: `PolygonWeatherResponse`

#### ✅ ما يستقبله (Request Body - JSON):
```json
{
  "coordinates": [[16.0961, 44.9463], ...],
  "language": "ar",
  "units": "metric",
  "days": 5
}
```

| الحقل | النوع | مطلوب | الوصف | القيم المقبولة |
|------|------|-------|-------|----------------|
| `coordinates` | array | ✅ نعم | قائمة إحداثيات Polygon | على الأقل 3 نقاط |
| `units` | string | ❌ لا | وحدة القياس | `metric`, `imperial`, `kelvin` |
| `language` | string | ❌ لا | اللغة | `ar`, `en`, etc. |
| `days` | int | ❌ لا | عدد الأيام | 1 إلى 8 (افتراضي: 8) |

#### 📤 ما يرسله:
```json
{
  "success": true,
  "polygon": {...},
  "data": {
    "daily_forecast": [
      {
        "date": "2025-12-21",
        "temperature": {...},
        "weather": {...},
        ...
      }
      // ... المزيد
    ],
    "count": 5,
    "days": 5
  },
  "metadata": {
    "type": "daily_forecast",
    "days": 5,
    "note": "التوقعات اليومية مأخوذة من النقطة المركزية للمنطقة",
    ...
  },
  "timestamp": "..."
}
```

#### 📝 مثال:
```bash
curl -X POST "http://localhost:4499/api/v1/weather/polygon/forecast/daily" \
  -H "Content-Type: application/json" \
  -d '{
    "coordinates": [[16.0961, 44.9463], ...],
    "days": 3
  }'
```

---

### 3.4 POST `/api/v1/weather/polygon/summary`

**الوصف**: الحصول على ملخص شامل لبيانات الطقس (الحالي + توقعات) لمنطقة محددة بـ Polygon

**Method**: `POST`  
**Tags**: `Weather - Polygon`  
**Response Model**: `PolygonWeatherResponse`

#### ✅ ما يستقبله (Request Body - JSON):
```json
{
  "coordinates": [[16.0961, 44.9463], ...],
  "language": "ar",
  "units": "metric"
}
```

| الحقل | النوع | مطلوب | الوصف | القيم المقبولة |
|------|------|-------|-------|----------------|
| `coordinates` | array | ✅ نعم | قائمة إحداثيات Polygon | على الأقل 3 نقاط |
| `units` | string | ❌ لا | وحدة القياس | `metric`, `imperial`, `kelvin` |
| `language` | string | ❌ لا | اللغة | `ar`, `en`, etc. |

#### 📤 ما يرسله:
```json
{
  "success": true,
  "polygon": {...},
  "data": {
    "summary": {
      "current": {...},
      "forecast_next_5": [...],
      "daily_next_3": [...],
      "generated_at": "..."
    }
  },
  "metadata": {
    "type": "summary",
    "note": "الملخص الشامل مأخوذ من النقطة المركزية للمنطقة",
    ...
  },
  "timestamp": "..."
}
```

#### 📝 مثال:
```bash
curl -X POST "http://localhost:4499/api/v1/weather/polygon/summary" \
  -H "Content-Type: application/json" \
  -d '{
    "coordinates": [[16.0961, 44.9463], ...]
  }'
```

---

### 3.5 POST `/api/v1/weather/polygon/at-datetime`

**الوصف**: الحصول على بيانات الطقس لمنطقة محددة بـ Polygon في وقت محدد

**ملاحظات مهمة**:
- **للبيانات المستقبلية** (أقل من 5 أيام): يتم البحث في التوقعات
- **للبيانات التاريخية**: يتطلب اشتراك مدفوع في OpenWeather API

**Method**: `POST`  
**Tags**: `Weather - Polygon`  
**Response Model**: `PolygonWeatherResponse`

#### ✅ ما يستقبله (Request Body - JSON):
```json
{
  "coordinates": [[16.0961, 44.9463], ...],
  "datetime": "2025-12-22T12:00:00",
  "language": "ar",
  "units": "metric"
}
```

| الحقل | النوع | مطلوب | الوصف | القيم المقبولة |
|------|------|-------|-------|----------------|
| `coordinates` | array | ✅ نعم | قائمة إحداثيات Polygon | على الأقل 3 نقاط |
| `datetime` | string | ✅ نعم | التاريخ والوقت (ISO format) | `YYYY-MM-DDTHH:MM:SS` |
| `units` | string | ❌ لا | وحدة القياس | `metric`, `imperial`, `kelvin` |
| `language` | string | ❌ لا | اللغة | `ar`, `en`, etc. |

#### 📤 ما يرسله:
```json
{
  "success": true,
  "polygon": {...},
  "data": {
    "weather": {
      // بيانات الطقس للوقت المحدد
    },
    "target_datetime": "2025-12-22T12:00:00",
    "source": "forecast|historical|current",
    "requested_at": "2025-12-21T12:00:00+03:00"
  },
  "metadata": {
    "type": "datetime_specific",
    "target_datetime": "2025-12-22T12:00:00",
    "source": "forecast",
    "note": "البيانات من التوقعات (أقرب فترة للوقت المطلوب)",
    "units": "metric",
    "language": "ar"
  },
  "timestamp": "..."
}
```

#### 📝 مثال:
```bash
# مستقبلي (من التوقعات)
curl -X POST "http://localhost:4499/api/v1/weather/polygon/at-datetime" \
  -H "Content-Type: application/json" \
  -d '{
    "coordinates": [[16.0961, 44.9463], ...],
    "datetime": "2025-12-22T12:00:00"
  }'
```

---

### 3.6 POST `/api/v1/weather/polygon` ⚠️ Legacy

**الوصف**: [Legacy] الحصول على بيانات الطقس الحالي لمنطقة محددة بـ Polygon

**⚠️ يرجى استخدام `/api/v1/weather/polygon/current` بدلاً منه**

**Method**: `POST`  
**Tags**: `Weather - Polygon`  
**Response Model**: `PolygonWeatherResponse`

#### ✅ ما يستقبله:
نفس `POST /api/v1/weather/polygon/current`

#### 📤 ما يرسله:
نفس `POST /api/v1/weather/polygon/current`

---

## 4. Maps Endpoints

### 4.1 GET `/api/v1/weather/map/tile`

**الوصف**: الحصول على tile لخريطة الطقس

**Method**: `GET`  
**Tags**: `Maps`

#### ✅ ما يستقبله (Query Parameters):
| المعامل | النوع | مطلوب | الوصف | القيم المقبولة |
|--------|------|-------|-------|----------------|
| `layer` | string | ✅ نعم | نوع الطبقة | `clouds_new`, `precipitation_new`, `wind_new`, `temp_new`, `pressure_new` |
| `lat` | float | ✅ نعم | خط العرض | -90 إلى 90 |
| `lon` | float | ✅ نعم | خط الطول | -180 إلى 180 |
| `zoom` | int | ❌ لا | مستوى التكبير | 1 إلى 18 (افتراضي: 6) |

#### 📤 ما يرسله:
```json
{
  "success": true,
  "layer": "clouds_new",
  "lat": 16.0961,
  "lon": 44.9463,
  "zoom": 6,
  "tile_shape": [256, 256, 3],
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

#### 📝 مثال:
```bash
curl "http://localhost:4499/api/v1/weather/map/tile?layer=clouds_new&lat=16.0961&lon=44.9463&zoom=6"
```

---

## 5. Utils Endpoints

### 5.1 GET `/api/v1/utils/latlon-to-tile`

**الوصف**: تحويل إحداثيات lat/lon إلى tile coordinates

**Method**: `GET`  
**Tags**: `Utils`

#### ✅ ما يستقبله (Query Parameters):
| المعامل | النوع | مطلوب | الوصف | القيم المقبولة |
|--------|------|-------|-------|----------------|
| `lat` | float | ✅ نعم | خط العرض | -90 إلى 90 |
| `lon` | float | ✅ نعم | خط الطول | -180 إلى 180 |
| `zoom` | int | ❌ لا | مستوى التكبير | 1 إلى 18 (افتراضي: 6) |

#### 📤 ما يرسله:
```json
{
  "success": true,
  "lat": 16.0961,
  "lon": 44.9463,
  "zoom": 6,
  "tile_x": 39,
  "tile_y": 29,
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

#### 📝 مثال:
```bash
curl "http://localhost:4499/api/v1/utils/latlon-to-tile?lat=16.0961&lon=44.9463&zoom=6"
```

---

## 6. ملخص شامل

### جدول جميع الـ Endpoints

| # | Method | Endpoint | الوصف | الفئة |
|---|--------|----------|-------|-------|
| 1 | GET | `/` | الـ endpoint الرئيسي | General |
| 2 | GET | `/health` | فحص صحة الخدمة | General |
| 3 | GET | `/api/v1/weather/current` | الطقس الحالي | Weather |
| 4 | GET | `/api/v1/weather/current/raw` | الطقس الحالي (خام) | Weather |
| 5 | GET | `/api/v1/weather/forecast` | توقعات 5 أيام | Weather |
| 6 | GET | `/api/v1/weather/forecast/daily` | توقعات يومية 8 أيام | Weather |
| 7 | GET | `/api/v1/weather/summary` | ملخص شامل | Weather |
| 8 | POST | `/api/v1/weather/polygon/current` | طقس Polygon (حالي) | Polygon |
| 9 | POST | `/api/v1/weather/polygon/forecast` | توقعات Polygon | Polygon |
| 10 | POST | `/api/v1/weather/polygon/forecast/daily` | توقعات يومية Polygon | Polygon |
| 11 | POST | `/api/v1/weather/polygon/summary` | ملخص Polygon | Polygon |
| 12 | POST | `/api/v1/weather/polygon/at-datetime` | طقس Polygon (وقت محدد) | Polygon |
| 13 | POST | `/api/v1/weather/polygon` ⚠️ | طقس Polygon (Legacy) | Polygon |
| 14 | GET | `/api/v1/weather/map/tile` | خريطة الطقس | Maps |
| 15 | GET | `/api/v1/utils/latlon-to-tile` | تحويل lat/lon إلى tile | Utils |

**المجموع**: 15 endpoint

---

### إحصائيات الـ Endpoints

- **General**: 2 endpoints
- **Weather (نقاط إحداثية)**: 5 endpoints
- **Weather - Polygon**: 6 endpoints (5 جديدة + 1 legacy)
- **Maps**: 1 endpoint
- **Utils**: 1 endpoint

---

### ملاحظات عامة

#### 1. وحدات القياس (Units)
- `metric`: درجة مئوية (Celsius) - افتراضي
- `imperial`: فهرنهايت (Fahrenheit)
- `kelvin`: كلفن (Kelvin)

#### 2. اللغات (Languages)
- `ar`: العربية - افتراضي
- `en`: الإنجليزية
- وغيرها من اللغات المدعومة من OpenWeather API

#### 3. Polygon Coordinates
- **صيغة الإحداثيات**: `[[lat, lon], [lat, lon], ...]`
- **الحد الأدنى**: 3 نقاط على الأقل
- **النقطة المركزية**: يتم حسابها تلقائياً (Centroid)

#### 4. الاستجابات الموحدة
- جميع Polygon endpoints تستخدم نفس البنية (`PolygonWeatherResponse`)
- جميع Weather endpoints تستخدم `WeatherResponse` أو `ForecastResponse`
- جميع الاستجابات تحتوي على `success`, `timestamp`

#### 5. البيانات التاريخية
- ⚠️ تتطلب اشتراك مدفوع في OpenWeather API (OneCall API 3.0)
- البيانات المستقبلية متاحة من التوقعات (حتى 5 أيام)

---

### أمثلة Python

```python
import requests

BASE_URL = "http://localhost:4499"

# 1. الطقس الحالي
response = requests.get(f"{BASE_URL}/api/v1/weather/current", params={
    "lat": 16.0961,
    "lon": 44.9463,
    "language": "ar"
})
print(response.json())

# 2. توقعات
response = requests.get(f"{BASE_URL}/api/v1/weather/forecast", params={
    "lat": 16.0961,
    "lon": 44.9463,
    "limit": 5
})
print(response.json())

# 3. Polygon - الطقس الحالي
polygon_coords = [
    [16.0961, 44.9463],
    [16.0960, 44.9463],
    [16.0961, 44.9464]
]
response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/current", json={
    "coordinates": polygon_coords,
    "language": "ar"
})
print(response.json())

# 4. Polygon - توقعات
response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/forecast", json={
    "coordinates": polygon_coords,
    "limit": 10
})
print(response.json())

# 5. Polygon - وقت محدد
from datetime import datetime, timedelta
future_dt = (datetime.now() + timedelta(hours=24)).strftime("%Y-%m-%dT%H:00:00")
response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/at-datetime", json={
    "coordinates": polygon_coords,
    "datetime": future_dt
})
print(response.json())
```

---

### روابط مفيدة

- **Swagger UI**: `http://localhost:4499/docs`
- **ReDoc**: `http://localhost:4499/redoc`
- **Health Check**: `http://localhost:4499/health`

---

**آخر تحديث**: 2025-12-21  
**الإصدار**: 1.0.0



