# دليل البدء السريع - Weather Service

## 🚀 البدء السريع (3 خطوات)

### 1️⃣ إعداد ملف البيئة

```bash
# نسخ ملف المثال
cp env.example .env

# تعديل ملف .env وإضافة مفتاح API
# OPENWEATHER_API_KEY=your_api_key_here
```

### 2️⃣ تشغيل الخدمة

**باستخدام Docker (إذا كان Docker Desktop مشغّل):**
```bash
docker-compose up --build
```

**بدون Docker (أسهل للتطوير):**
```bash
# Windows
start-local.bat

# أو يدوياً
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 4499 --reload
```

### 3️⃣ الوصول للخدمة

- **API**: http://localhost:4499
- **التوثيق (Swagger)**: http://localhost:4499/docs
- **التوثيق (ReDoc)**: http://localhost:4499/redoc

## 📝 أمثلة سريعة

### الطقس الحالي
```bash
curl "http://localhost:4499/api/v1/weather/current?lat=16.0886&lon=44.9434&language=ar"
```

### التوقعات
```bash
curl "http://localhost:4499/api/v1/weather/forecast?lat=16.0886&lon=44.9434&limit=5"
```

### التوقعات اليومية
```bash
curl "http://localhost:4499/api/v1/weather/forecast/daily?lat=16.0886&lon=44.9434&days=8"
```

## 🛠️ الأوامر المفيدة

```bash
# بناء وإعادة تشغيل
docker-compose up --build -d

# عرض السجلات
docker-compose logs -f

# إيقاف الخدمة
docker-compose down

# استخدام Makefile (إذا كان متوفر)
make build    # بناء الصورة
make up       # تشغيل الخدمة
make down     # إيقاف الخدمة
make logs     # عرض السجلات
```

## ⚙️ متغيرات البيئة المهمة

| المتغير | الوصف | مطلوب |
|---------|-------|-------|
| `OPENWEATHER_API_KEY` | مفتاح OpenWeather API | ✅ نعم |
| `DEFAULT_LANGUAGE` | اللغة الافتراضية | ❌ لا (افتراضي: ar) |
| `DEFAULT_UNITS` | وحدة القياس | ❌ لا (افتراضي: metric) |
| `PORT` | منفذ الخادم | ❌ لا (افتراضي: 4499) |

## 🔍 استكشاف الأخطاء

### المشكلة: Docker Desktop غير مشغّل
```
error during connect: open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified
```

**الحل:**
1. قم بتشغيل Docker Desktop أولاً
2. أو استخدم `start-local.bat` للتشغيل بدون Docker

### المشكلة: الخدمة لا تبدأ
- تحقق من وجود ملف `.env` مع `OPENWEATHER_API_KEY`
- تحقق من أن المنفذ 4499 غير مستخدم

### المشكلة: خطأ في API
- تأكد من صحة مفتاح OpenWeather API
- تحقق من اتصالك بالإنترنت

### المشكلة: Docker لا يعمل
- تأكد من تثبيت Docker و Docker Compose
- **استخدم `start-local.bat` للتشغيل بدون Docker** (أسهل للتطوير)

## 📚 المزيد من المعلومات

راجع ملف `README.md` للحصول على تفاصيل أكثر.

