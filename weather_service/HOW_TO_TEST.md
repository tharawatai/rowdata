# كيفية تشغيل واختبار الخدمة

## الطريقة 1: التشغيل والاختبار التلقائي (الأسهل)

### على Windows:
```batch
run_and_test.bat
```

هذا السكريبت سيقوم بـ:
1. تشغيل الخادم في نافذة منفصلة
2. الانتظار 15 ثانية حتى يبدأ الخادم
3. اختبار جميع الـ endpoints تلقائياً

---

## الطريقة 2: التشغيل اليدوي (للتطوير)

### الخطوة 1: تشغيل الخادم

افتح Terminal/PowerShell في مجلد `weather_service` وقم بتشغيل:

```powershell
# Windows PowerShell
.\start-local.bat

# أو يدوياً:
.\venv\Scripts\activate
$env:OPENWEATHER_API_KEY="db1e15d44ad790e3f42e2480d7880f01"
uvicorn app.main:app --host 0.0.0.0 --port 4499 --reload
```

### الخطوة 2: اختبار الـ endpoints

**في terminal آخر**، قم بتشغيل:

```powershell
cd D:\sentinelhub\Farm\weather_service
.\venv\Scripts\python.exe test_endpoints.py
```

---

## الطريقة 3: الاختبار اليدوي باستخدام cURL أو المتصفح

بعد تشغيل الخادم (الخطوة 1 أعلاه)، يمكنك اختبار الـ endpoints يدوياً:

### 1. الصفحة الرئيسية
```
http://localhost:4499/
```

### 2. فحص الصحة
```
http://localhost:4499/health
```

### 3. الطقس الحالي
```
http://localhost:4499/api/v1/weather/current?lat=16.0886&lon=44.9434&language=ar
```

### 4. التوقعات
```
http://localhost:4499/api/v1/weather/forecast?lat=16.0886&lon=44.9434&limit=5
```

### 5. التوقعات اليومية
```
http://localhost:4499/api/v1/weather/forecast/daily?lat=16.0886&lon=44.9434&days=3
```

### 6. ملخص شامل
```
http://localhost:4499/api/v1/weather/summary?lat=16.0886&lon=44.9434
```

### 7. تحويل الإحداثيات
```
http://localhost:4499/api/v1/utils/latlon-to-tile?lat=16.0886&lon=44.9434&zoom=6
```

### 8. خريطة الطقس
```
http://localhost:4499/api/v1/weather/map/tile?layer=clouds_new&lat=16.0886&lon=44.9434&zoom=6
```

### 9. Swagger UI (التوثيق التفاعلي)
```
http://localhost:4499/docs
```

### 10. ReDoc (توثيق بديل)
```
http://localhost:4499/redoc
```

---

## قائمة الـ Endpoints الكاملة

| # | Method | Endpoint | الوصف |
|---|--------|----------|-------|
| 1 | GET | `/` | الصفحة الرئيسية |
| 2 | GET | `/health` | فحص صحة الخدمة |
| 3 | GET | `/api/v1/weather/current` | الطقس الحالي (منظم) |
| 4 | GET | `/api/v1/weather/current/raw` | الطقس الحالي (خام) |
| 5 | GET | `/api/v1/weather/forecast` | التوقعات (5 أيام كل 3 ساعات) |
| 6 | GET | `/api/v1/weather/forecast/daily` | التوقعات اليومية (8 أيام) |
| 7 | GET | `/api/v1/weather/summary` | ملخص شامل |
| 8 | GET | `/api/v1/utils/latlon-to-tile` | تحويل الإحداثيات إلى tile |
| 9 | GET | `/api/v1/weather/map/tile` | خريطة الطقس (tile) |
| 10 | GET | `/docs` | Swagger UI |
| 11 | GET | `/redoc` | ReDoc |

---

## أمثلة على الاستخدام

### باستخدام PowerShell:

```powershell
# الطقس الحالي
$response = Invoke-RestMethod -Uri "http://localhost:4499/api/v1/weather/current?lat=16.0886&lon=44.9434&language=ar"
$response.data.temperature.current
$response.data.weather.description

# التوقعات
$forecast = Invoke-RestMethod -Uri "http://localhost:4499/api/v1/weather/forecast?lat=16.0886&lon=44.9434&limit=5"
$forecast.data | ForEach-Object { Write-Host "$($_.datetime): $($_.temperature.current)°C" }
```

### باستخدام Python:

```python
import requests

BASE_URL = "http://localhost:4499"

# الطقس الحالي
response = requests.get(f"{BASE_URL}/api/v1/weather/current", params={
    "lat": 16.0886,
    "lon": 44.9434,
    "language": "ar"
})
data = response.json()
print(f"Temperature: {data['data']['temperature']['current']}°C")
```

### باستخدام cURL:

```bash
# الطقس الحالي
curl "http://localhost:4499/api/v1/weather/current?lat=16.0886&lon=44.9434&language=ar"

# التوقعات
curl "http://localhost:4499/api/v1/weather/forecast?lat=16.0886&lon=44.9434&limit=5"
```

---

## استكشاف الأخطاء

### الخادم لا يبدأ

1. تحقق من أن Python مثبت
2. تحقق من أن المكتبات مثبتة: `pip install -r requirements.txt`
3. تحقق من ملف `.env` وأن `OPENWEATHER_API_KEY` موجود

### لا يمكن الاتصال بالخادم

1. تحقق من أن الخادم يعمل (يجب أن ترى رسائل uvicorn في Terminal)
2. تحقق من أن المنفذ 4499 غير مستخدم
3. جرب `http://localhost:4499/health` في المتصفح

### خطأ في API

1. تحقق من صحة مفتاح OpenWeather API
2. تحقق من اتصالك بالإنترنت
3. راجع السجلات في نافذة الخادم

---

## ملاحظات

- الخادم يجب أن يكون شغالاً قبل اختبار الـ endpoints
- استخدم Swagger UI (`/docs`) للاختبار التفاعلي
- يمكنك استخدام `--reload` flag لـ hot reload أثناء التطوير

