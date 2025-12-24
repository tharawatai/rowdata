# Polygon Weather Endpoints - دليل شامل

## نظرة عامة

تم إضافة 5 endpoints جديدة للحصول على بيانات الطقس لمناطق محددة باستخدام Polygon مع بنية موحدة للاستجابة.

---

## البنية الموحدة للاستجابة

جميع Polygon endpoints تستخدم نفس البنية:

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

## الـ Endpoints المتاحة

### 1. POST /api/v1/weather/polygon/current

**الوصف**: الحصول على بيانات الطقس الحالي للمنطقة

**Request Body**:
```json
{
  "coordinates": [[16.0961, 44.9463], [16.0960, 44.9463], ...],
  "language": "ar",
  "units": "metric"
}
```

**Response**:
```json
{
  "success": true,
  "polygon": {...},
  "data": {
    "location": {...},
    "temperature": {...},
    "weather": {...},
    ...
  },
  "metadata": {
    "type": "current",
    ...
  }
}
```

---

### 2. POST /api/v1/weather/polygon/forecast

**الوصف**: الحصول على توقعات الطقس (5 أيام كل 3 ساعات) للمنطقة

**Request Body**:
```json
{
  "coordinates": [[16.0961, 44.9463], ...],
  "language": "ar",
  "units": "metric",
  "limit": 10
}
```

**Response**:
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
      },
      ...
    ],
    "count": 10
  },
  "metadata": {
    "type": "forecast",
    "limit": 10,
    ...
  }
}
```

---

### 3. POST /api/v1/weather/polygon/forecast/daily

**الوصف**: الحصول على التوقعات اليومية (حتى 8 أيام) للمنطقة

**Request Body**:
```json
{
  "coordinates": [[16.0961, 44.9463], ...],
  "language": "ar",
  "units": "metric",
  "days": 5
}
```

**Response**:
```json
{
  "success": true,
  "polygon": {...},
  "data": {
    "daily_forecast": [
      {
        "date": "2025-12-21",
        "temperature": {
          "min": 18.5,
          "max": 25.0,
          "day": 23.0,
          "night": 20.0,
          ...
        },
        ...
      },
      ...
    ],
    "count": 5,
    "days": 5
  },
  "metadata": {
    "type": "daily_forecast",
    "days": 5,
    ...
  }
}
```

---

### 4. POST /api/v1/weather/polygon/summary

**الوصف**: الحصول على ملخص شامل (الحالي + توقعات) للمنطقة

**Request Body**:
```json
{
  "coordinates": [[16.0961, 44.9463], ...],
  "language": "ar",
  "units": "metric"
}
```

**Response**:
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
    ...
  }
}
```

---

### 5. POST /api/v1/weather/polygon/at-datetime

**الوصف**: الحصول على بيانات الطقس في وقت محدد للمنطقة

**ملاحظات مهمة**:
- **للبيانات المستقبلية** (أقل من 5 أيام): يتم البحث في التوقعات
- **للبيانات التاريخية**: يتطلب اشتراك مدفوع في OpenWeather API

**Request Body**:
```json
{
  "coordinates": [[16.0961, 44.9463], ...],
  "datetime": "2025-12-22T12:00:00",
  "language": "ar",
  "units": "metric"
}
```

**Response**:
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
    ...
  }
}
```

---

## أمثلة الاستخدام

### Python

```python
import requests

BASE_URL = "http://localhost:4499"
polygon = [[16.0961, 44.9463], [16.0960, 44.9463], [16.0961, 44.9464]]

# 1. الطقس الحالي
response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/current", json={
    "coordinates": polygon,
    "language": "ar"
})
current = response.json()

# 2. التوقعات
response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/forecast", json={
    "coordinates": polygon,
    "limit": 5
})
forecast = response.json()

# 3. التوقعات اليومية
response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/forecast/daily", json={
    "coordinates": polygon,
    "days": 3
})
daily = response.json()

# 4. الملخص الشامل
response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/summary", json={
    "coordinates": polygon
})
summary = response.json()

# 5. وقت محدد
from datetime import datetime, timedelta
future_dt = (datetime.now() + timedelta(hours=24)).strftime("%Y-%m-%dT%H:00:00")

response = requests.post(f"{BASE_URL}/api/v1/weather/polygon/at-datetime", json={
    "coordinates": polygon,
    "datetime": future_dt
})
at_datetime = response.json()
```

### cURL

```bash
# الطقس الحالي
curl -X POST "http://localhost:4499/api/v1/weather/polygon/current" \
  -H "Content-Type: application/json" \
  -d '{
    "coordinates": [[16.0961, 44.9463], [16.0960, 44.9463], [16.0961, 44.9464]],
    "language": "ar"
  }'

# التوقعات
curl -X POST "http://localhost:4499/api/v1/weather/polygon/forecast" \
  -H "Content-Type: application/json" \
  -d '{
    "coordinates": [[16.0961, 44.9463], ...],
    "limit": 5
  }'
```

---

## ملاحظات مهمة

### البيانات التاريخية
- ⚠️ يتطلب اشتراك مدفوع في OpenWeather API (OneCall API 3.0)
- في الاشتراك المجاني، لن تكون متاحة

### البيانات المستقبلية
- ✅ متاحة من التوقعات (حتى 5 أيام)
- يتم البحث عن أقرب فترة للوقت المطلوب

### النقطة المركزية
- جميع البيانات مأخوذة من النقطة المركزية للمنطقة (Centroid)
- يتم حسابها تلقائياً كمتوسط الإحداثيات

### التوحيد
- جميع endpoints تستخدم نفس البنية الموحدة
- `polygon`: معلومات Polygon
- `data`: البيانات الفعلية
- `metadata`: معلومات إضافية (النوع، الوحدات، اللغة، الملاحظات)

---

## الاختبار

استخدم السكريبت المرفق:

```bash
python test_polygon_all_endpoints.py
```

أو استخدم Swagger UI:
```
http://localhost:4499/docs
```

---

## جدول المقارنة

| Endpoint | النوع | البيانات | متاح في المجاني |
|----------|------|---------|----------------|
| `/polygon/current` | حالي | الطقس الحالي | ✅ |
| `/polygon/forecast` | تنبؤي | توقعات 5 أيام | ✅ |
| `/polygon/forecast/daily` | تنبؤي | توقعات يومية 8 أيام | ⚠️ (قد يتطلب مدفوع) |
| `/polygon/summary` | شامل | حالي + توقعات | ✅ |
| `/polygon/at-datetime` | محدد | وقت محدد | ⚠️ (مستقبلي: ✅، تاريخي: ❌) |

---

**تاريخ الإنشاء**: 2025-12-21  
**الإصدار**: 1.0.0


