# Polygon Weather Endpoint - دليل استخدام

## نظرة عامة

تم إضافة endpoint جديد `POST /api/v1/weather/polygon` للحصول على بيانات الطقس لمنطقة محددة باستخدام إحداثيات Polygon (مضلع).

---

## كيفية الاستخدام

### Endpoint

```
POST /api/v1/weather/polygon
```

### Request Body

```json
{
  "coordinates": [
    [16.0961, 44.9463],
    [16.0960, 44.9463],
    [16.0961, 44.9464],
    [16.0962, 44.9464],
    [16.0961, 44.9463]
  ],
  "language": "ar",
  "units": "metric"
}
```

### Parameters

| الحقل | النوع | مطلوب | الوصف | مثال |
|------|------|-------|-------|------|
| `coordinates` | `List[List[float]]` | ✅ نعم | قائمة من الإحداثيات `[[lat, lon], ...]` - يجب أن يكون على الأقل 3 نقاط | `[[16.0961, 44.9463], [16.0960, 44.9463], ...]` |
| `language` | `string` | ❌ لا | اللغة (ar, en, etc.) | `"ar"` |
| `units` | `string` | ❌ لا | وحدة القياس (metric, imperial, kelvin) | `"metric"` |

### Response

```json
{
  "success": true,
  "data": {
    "polygon": {
      "coordinates": [
        [16.0961, 44.9463],
        [16.0960, 44.9463],
        [16.0961, 44.9464],
        [16.0962, 44.9464]
      ],
      "center": {
        "lat": 16.0961,
        "lon": 44.94635
      },
      "points_count": 4
    },
    "weather": {
      "location": {
        "lat": 16.0961,
        "lon": 44.94635,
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
      "weather": {
        "main": "Clear",
        "description": "سماء صافية",
        "icon": "01d"
      },
      // ... باقي بيانات الطقس
    },
    "note": "البيانات مأخوذة من النقطة المركزية للمنطقة"
  },
  "timestamp": "2025-12-21T12:00:00+03:00"
}
```

---

## أمثلة الاستخدام

### Python

```python
import requests

BASE_URL = "http://localhost:4499"

# إحداثيات Polygon (مثال: مزرعة)
polygon_coords = [
    [16.0961, 44.9463],
    [16.0960, 44.9463],
    [16.0961, 44.9464],
    [16.0962, 44.9464]
]

payload = {
    "coordinates": polygon_coords,
    "language": "ar",
    "units": "metric"
}

response = requests.post(f"{BASE_URL}/api/v1/weather/polygon", json=payload)
data = response.json()

if data['success']:
    weather = data['data']['weather']
    center = data['data']['polygon']['center']
    
    print(f"الطقس في المركز ({center['lat']}, {center['lon']}):")
    print(f"الحرارة: {weather['temperature']['current']}°C")
    print(f"الوصف: {weather['weather']['description']}")
```

### JavaScript/Node.js

```javascript
const BASE_URL = 'http://localhost:4499';

const polygonCoords = [
  [16.0961, 44.9463],
  [16.0960, 44.9463],
  [16.0961, 44.9464],
  [16.0962, 44.9464]
];

const payload = {
  coordinates: polygonCoords,
  language: 'ar',
  units: 'metric'
};

fetch(`${BASE_URL}/api/v1/weather/polygon`, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify(payload)
})
  .then(response => response.json())
  .then(data => {
    if (data.success) {
      const weather = data.data.weather;
      const center = data.data.polygon.center;
      
      console.log(`الطقس في المركز (${center.lat}, ${center.lon}):`);
      console.log(`الحرارة: ${weather.temperature.current}°C`);
      console.log(`الوصف: ${weather.weather.description}`);
    }
  });
```

### cURL

```bash
curl -X POST "http://localhost:4499/api/v1/weather/polygon" \
  -H "Content-Type: application/json" \
  -d '{
    "coordinates": [
      [16.0961, 44.9463],
      [16.0960, 44.9463],
      [16.0961, 44.9464],
      [16.0962, 44.9464]
    ],
    "language": "ar",
    "units": "metric"
  }'
```

---

## كيفية عمل الـ Endpoint

1. **استقبال الإحداثيات**: يستقبل قائمة من الإحداثيات `[[lat, lon], ...]`
2. **حساب المركز**: يحسب النقطة المركزية للمضلع (Centroid) عن طريق حساب متوسط الإحداثيات
3. **جلب الطقس**: يجلب بيانات الطقس للنقطة المركزية
4. **إرجاع النتيجة**: يرجع بيانات الطقس + معلومات Polygon (الإحداثيات، المركز، عدد النقاط)

---

## ملاحظات مهمة

1. **تنسيق الإحداثيات**: يجب أن تكون بصيغة `[lat, lon]` (خط العرض أولاً، ثم خط الطول)
2. **الحد الأدنى**: يجب أن يكون على الأقل 3 نقاط لتكوين مضلع
3. **إغلاق المضلع**: يمكن إغلاق المضلع بإعادة النقطة الأولى في النهاية (اختياري)
4. **النقطة المركزية**: البيانات المُرجعَة هي للنقطة المركزية للمنطقة (المتوسط الحسابي)
5. **الدقة**: للدقة الأعلى في المناطق الكبيرة، يُنصح باستخدام عدة نقاط داخل Polygon

---

## مثال عملي: مزرعة

```python
# إحداثيات مزرعة (مثال من المشروع)
farm_polygon = [
    [16.096178703589068, 44.94638643680489],
    [16.096080686448737, 44.946381621531565],
    [16.09598361326705, 44.9463672220853],
    [16.096178703589068, 44.94638643680489]  # إغلاق
]

payload = {
    "coordinates": farm_polygon,
    "language": "ar"
}

response = requests.post(f"{BASE_URL}/api/v1/weather/polygon", json=payload)
```

---

## الاختبار

استخدم السكريبت المرفق للاختبار:

```bash
python test_polygon_endpoint.py
```

أو استخدم Swagger UI في:
```
http://localhost:4499/docs
```

---

**تاريخ الإضافة**: 2025-12-21  
**الإصدار**: 1.0.0


