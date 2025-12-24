# نتائج اختبار الـ Endpoints

> **ملاحظة**: لاختبار الخدمة، قم بتشغيل `run_and_test.bat` أو اتبع التعليمات في `HOW_TO_TEST.md`

## الـ Endpoints المتاحة للاختبار

### ✅ Endpoints الأساسية

1. **GET /** - الصفحة الرئيسية
2. **GET /health** - فحص صحة الخدمة

### ✅ Weather Endpoints

3. **GET /api/v1/weather/current**
   - الطقس الحالي (منظم)
   - Parameters: `lat`, `lon`, `units` (optional), `language` (optional)
   - Returns: بيانات منظمة للطقس الحالي

4. **GET /api/v1/weather/current/raw**
   - الطقس الحالي (خام من OpenWeather API)
   - Parameters: `lat`, `lon`, `units` (optional), `language` (optional)
   - Returns: البيانات الخام من API

5. **GET /api/v1/weather/forecast**
   - توقعات 5 أيام (كل 3 ساعات)
   - Parameters: `lat`, `lon`, `limit` (optional), `units`, `language`
   - Returns: قائمة بالتوقعات

6. **GET /api/v1/weather/forecast/daily**
   - التوقعات اليومية (حتى 8 أيام)
   - Parameters: `lat`, `lon`, `days` (1-8), `units`, `language`
   - Returns: قائمة بالتوقعات اليومية

7. **GET /api/v1/weather/summary**
   - ملخص شامل (الحالي + توقعات)
   - Parameters: `lat`, `lon`
   - Returns: ملخص كامل بجميع البيانات

### ✅ Utility Endpoints

8. **GET /api/v1/utils/latlon-to-tile**
   - تحويل إحداثيات lat/lon إلى tile coordinates
   - Parameters: `lat`, `lon`, `zoom`
   - Returns: إحداثيات Tile (x, y)

9. **GET /api/v1/weather/map/tile**
   - جلب tile لخريطة الطقس
   - Parameters: `layer`, `lat`, `lon`, `zoom`
   - Layers: `clouds_new`, `precipitation_new`, `wind_new`, `temp_new`, `pressure_new`
   - Returns: معلومات Tile

### ✅ Documentation Endpoints

10. **GET /docs** - Swagger UI (التوثيق التفاعلي)
11. **GET /redoc** - ReDoc (توثيق بديل)

---

## مثال على الاستجابة

### GET /api/v1/weather/current

```json
{
  "success": true,
  "data": {
    "location": {
      "lat": 16.0886,
      "lon": 44.9434,
      "city": "City Name",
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
    "weather": {
      "main": "Clear",
      "description": "سماء صافية",
      "icon": "01d"
    },
    "wind": {
      "speed": 1.89,
      "direction": 273
    }
  },
  "timestamp": "2025-12-21T04:30:00"
}
```

---

## سكريبت الاختبار

تم إنشاء `test_endpoints.py` لاختبار جميع الـ endpoints تلقائياً.

للتشغيل:
```bash
python test_endpoints.py
```

أو:
```batch
run_and_test.bat
```




