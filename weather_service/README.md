# Weather Service API

خدمة API احترافية لجلب بيانات الطقس من OpenWeatherMap باستخدام FastAPI و Docker.

## المميزات

- ✅ API سريعة وقوية باستخدام FastAPI
- ✅ معمارية احترافية ومنظمة
- ✅ Docker و Docker Compose جاهز للاستخدام
- ✅ دعم جميع أنواع بيانات الطقس (الحالي، التوقعات، اليومي)
- ✅ دعم خرائط الطقس
- ✅ توثيق تلقائي (Swagger/ReDoc)
- ✅ معالجة أخطاء شاملة
- ✅ دعم اللغة العربية

## البنية المعمارية

```
weather_service/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI Application
│   ├── config.py            # Configuration Settings
│   └── weather_service.py   # Weather Service Core
├── tests/                   # Unit Tests
├── Dockerfile              # Docker Image
├── docker-compose.yml      # Docker Compose Configuration
├── requirements.txt        # Python Dependencies
├── .env.example           # Environment Variables Example
├── .dockerignore          # Docker Ignore File
└── README.md              # This File
```

## التثبيت والتشغيل

### الطريقة 1: استخدام Docker Compose (موصى بها)

1. **استنساخ المشروع أو التنقل إلى المجلد:**
```bash
cd weather_service
```

2. **إنشاء ملف `.env`:**
```bash
cp .env.example .env
```

3. **تعديل ملف `.env` وإضافة مفتاح OpenWeather API:**
```env
OPENWEATHER_API_KEY=your_api_key_here
DEFAULT_LANGUAGE=ar
DEFAULT_UNITS=metric
```

4. **بناء وتشغيل الخدمة:**
```bash
docker-compose up --build
```

5. **الخدمة ستعمل على:** `http://localhost:4499`

### الطريقة 2: التشغيل المحلي (بدون Docker)

1. **إنشاء بيئة افتراضية:**
```bash
python -m venv venv
source venv/bin/activate  # على Windows: venv\Scripts\activate
```

2. **تثبيت المكتبات:**
```bash
pip install -r requirements.txt
```

3. **إعداد متغيرات البيئة:**
```bash
export OPENWEATHER_API_KEY=your_api_key_here
# أو إنشاء ملف .env
```

4. **تشغيل الخدمة:**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 4499 --reload
```

## API Endpoints

### الوثائق التفاعلية

- **Swagger UI**: http://localhost:4499/docs
- **ReDoc**: http://localhost:4499/redoc

### Endpoints الرئيسية

#### 1. الصفحة الرئيسية
```
GET /
```

#### 2. فحص الصحة
```
GET /health
```

#### 3. الطقس الحالي (منظم)
```
GET /api/v1/weather/current?lat={lat}&lon={lon}&units={units}&language={language}
```

**مثال:**
```bash
curl "http://localhost:4499/api/v1/weather/current?lat=16.0886&lon=44.9434&language=ar"
```

#### 4. الطقس الحالي (خام)
```
GET /api/v1/weather/current/raw?lat={lat}&lon={lon}
```

#### 5. التوقعات (5 أيام كل 3 ساعات)
```
GET /api/v1/weather/forecast?lat={lat}&lon={lon}&limit={limit}
```

**مثال:**
```bash
curl "http://localhost:4499/api/v1/weather/forecast?lat=16.0886&lon=44.9434&limit=5"
```

#### 6. التوقعات اليومية (8 أيام)
```
GET /api/v1/weather/forecast/daily?lat={lat}&lon={lon}&days={days}
```

**مثال:**
```bash
curl "http://localhost:4499/api/v1/weather/forecast/daily?lat=16.0886&lon=44.9434&days=8"
```

#### 7. ملخص شامل
```
GET /api/v1/weather/summary?lat={lat}&lon={lon}
```

#### 8. خريطة الطقس (Tile)
```
GET /api/v1/weather/map/tile?layer={layer}&lat={lat}&lon={lon}&zoom={zoom}
```

**أنواع الطبقات:**
- `clouds_new` - السحب
- `precipitation_new` - الأمطار
- `wind_new` - الرياح
- `temp_new` - الحرارة
- `pressure_new` - الضغط

#### 9. تحويل الإحداثيات
```
GET /api/v1/utils/latlon-to-tile?lat={lat}&lon={lon}&zoom={zoom}
```

## أمثلة على الاستخدام

### باستخدام cURL

```bash
# الطقس الحالي
curl "http://localhost:4499/api/v1/weather/current?lat=16.0886&lon=44.9434&language=ar"

# التوقعات
curl "http://localhost:4499/api/v1/weather/forecast?lat=16.0886&lon=44.9434&limit=5"

# التوقعات اليومية
curl "http://localhost:4499/api/v1/weather/forecast/daily?lat=16.0886&lon=44.9434&days=3"
```

### باستخدام Python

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
print(data)
```

### باستخدام JavaScript (fetch)

```javascript
const BASE_URL = 'http://localhost:4499';

// الطقس الحالي
fetch(`${BASE_URL}/api/v1/weather/current?lat=16.0886&lon=44.9434&language=ar`)
  .then(response => response.json())
  .then(data => console.log(data));
```

## متغيرات البيئة

| المتغير | الوصف | الافتراضي |
|---------|-------|-----------|
| `OPENWEATHER_API_KEY` | مفتاح OpenWeather API | (مطلوب) |
| `DEFAULT_LANGUAGE` | اللغة الافتراضية | `ar` |
| `DEFAULT_UNITS` | وحدة القياس الافتراضية | `metric` |
| `HOST` | عنوان الخادم | `0.0.0.0` |
| `PORT` | منفذ الخادم | `4499` |
| `DEBUG` | وضع التصحيح | `false` |

## الأوامر المفيدة

### Docker

```bash
# بناء الصورة
docker-compose build

# تشغيل الخدمة
docker-compose up

# تشغيل في الخلفية
docker-compose up -d

# إيقاف الخدمة
docker-compose down

# عرض السجلات
docker-compose logs -f

# إعادة بناء وإعادة التشغيل
docker-compose up --build -d
```

### التطوير

```bash
# تشغيل مع إعادة تحميل تلقائي
uvicorn app.main:app --reload --host 0.0.0.0 --port 4499

# تشغيل الاختبارات
pytest tests/

# فحص الكود
flake8 app/
black app/
```

## الاختبار

```bash
# اختبار الصحة
curl http://localhost:4499/health

# اختبار الطقس الحالي
curl "http://localhost:4499/api/v1/weather/current?lat=16.0886&lon=44.9434"
```

## استكشاف الأخطاء

1. **التحقق من مفتاح API:**
   - تأكد من وجود `OPENWEATHER_API_KEY` في ملف `.env`
   - تأكد من صحة المفتاح

2. **التحقق من المنفذ:**
   - تأكد من أن المنفذ 4499 غير مستخدم
   - يمكن تغيير المنفذ في `docker-compose.yml`

3. **عرض السجلات:**
```bash
docker-compose logs -f weather-service
```

## الأمان

- لا تشارك مفتاح API في الكود
- استخدم ملف `.env` لحفظ المفاتيح
- لا ترفع ملف `.env` إلى Git
- استخدم HTTPS في الإنتاج

## الترخيص

هذا المشروع مفتوح المصدر.

## المساهمة

نرحب بجميع المساهمات! يرجى فتح issue أو pull request.

## الدعم

للأسئلة أو المشاكل، يرجى فتح issue في المشروع.

