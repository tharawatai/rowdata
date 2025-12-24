# معمارية Weather Service

## نظرة عامة

خدمة Weather Service مصممة بمعمارية احترافية وقابلة للتطوير، تستخدم FastAPI كإطار عمل رئيسي و Docker للحاوية والتوزيع.

## البنية المعمارية

```
weather_service/
│
├── app/                          # التطبيق الرئيسي
│   ├── __init__.py              # تهيئة الحزمة
│   ├── main.py                  # FastAPI Application & Routes
│   ├── config.py                # Configuration Management
│   └── weather_service.py       # Weather Service Core Logic
│
├── tests/                        # الاختبارات
│   ├── __init__.py
│   └── test_weather_service.py  # Unit Tests
│
├── Dockerfile                    # Docker Image Definition
├── docker-compose.yml           # Docker Compose Configuration
├── requirements.txt             # Python Dependencies
├── .env.example                 # Environment Variables Template
├── .dockerignore               # Docker Ignore Rules
├── .gitignore                  # Git Ignore Rules
├── Makefile                    # Build Automation
├── README.md                   # Documentation
├── QUICK_START.md             # Quick Start Guide
└── ARCHITECTURE.md            # This File
```

## الطبقات المعمارية

### 1. طبقة العرض (Presentation Layer)
**الملف:** `app/main.py`

- **FastAPI Application**: نقطة الدخول الرئيسية
- **API Routes**: تعريف جميع الـ endpoints
- **Request/Response Models**: نماذج البيانات (Pydantic)
- **Error Handling**: معالجة الأخطاء العامة
- **CORS Middleware**: للسماح بالطلبات من مصادر مختلفة

### 2. طبقة التكوين (Configuration Layer)
**الملف:** `app/config.py`

- **Settings Class**: إدارة جميع إعدادات التطبيق
- **Environment Variables**: قراءة من ملف `.env` أو متغيرات البيئة
- **Type Validation**: استخدام Pydantic للتحقق من الأنواع

### 3. طبقة الأعمال (Business Logic Layer)
**الملف:** `app/weather_service.py`

- **WeatherService Class**: الكلاس الرئيسي لإدارة بيانات الطقس
- **API Integration**: الاتصال بـ OpenWeatherMap API
- **Data Transformation**: تحويل البيانات من API إلى صيغة منظمة
- **Utility Functions**: دوال مساعدة للتحويلات والحسابات

### 4. طبقة البيانات (Data Layer)
- **OpenWeatherMap API**: المصدر الخارجي للبيانات
- **HTTP Requests**: استخدام `requests` للاتصال بـ API

## تدفق البيانات

```
Client Request
    ↓
FastAPI Router (main.py)
    ↓
WeatherService (weather_service.py)
    ↓
OpenWeatherMap API
    ↓
WeatherService (Data Transformation)
    ↓
FastAPI Response (JSON)
    ↓
Client
```

## المكونات الرئيسية

### FastAPI Application (`app/main.py`)

**Endpoints:**
- `GET /` - الصفحة الرئيسية
- `GET /health` - فحص الصحة
- `GET /api/v1/weather/current` - الطقس الحالي
- `GET /api/v1/weather/current/raw` - الطقس الحالي (خام)
- `GET /api/v1/weather/forecast` - التوقعات
- `GET /api/v1/weather/forecast/daily` - التوقعات اليومية
- `GET /api/v1/weather/summary` - ملخص شامل
- `GET /api/v1/weather/map/tile` - خريطة الطقس
- `GET /api/v1/utils/latlon-to-tile` - تحويل الإحداثيات

### Weather Service (`app/weather_service.py`)

**الوظائف الرئيسية:**
- `get_current_weather()` - جلب الطقس الحالي (خام)
- `get_current_weather_formatted()` - جلب الطقس الحالي (منظم)
- `get_forecast()` - جلب التوقعات (خام)
- `get_forecast_formatted()` - جلب التوقعات (منظم)
- `get_daily_forecast()` - جلب التوقعات اليومية
- `get_weather_summary()` - ملخص شامل
- `get_weather_map_tile()` - جلب خريطة الطقس
- `latlon_to_tile()` - تحويل الإحداثيات

## Docker Architecture

### Dockerfile
- **Base Image**: Python 3.11-slim
- **Working Directory**: /app
- **Dependencies**: تثبيت من requirements.txt
- **Expose Port**: 4499
- **Command**: uvicorn app.main:app

### Docker Compose
- **Service**: weather-service
- **Port Mapping**: 4499:4499
- **Environment Variables**: من ملف .env
- **Health Check**: فحص تلقائي كل 30 ثانية
- **Restart Policy**: unless-stopped

## الأمان

1. **API Key Management**: استخدام متغيرات البيئة
2. **Input Validation**: استخدام Pydantic للتحقق
3. **Error Handling**: معالجة شاملة للأخطاء
4. **CORS**: قابل للتخصيص حسب الحاجة

## الأداء

1. **FastAPI**: أداء عالي (مبني على Starlette)
2. **Async Support**: دعم للعمليات غير المتزامنة
3. **Type Hints**: للتحسينات في الأداء
4. **Docker**: عزل وعزل الموارد

## القابلية للتطوير

1. **Modular Design**: تصميم معياري
2. **Separation of Concerns**: فصل الاهتمامات
3. **Configuration Management**: إدارة تكوين مرنة
4. **Testing**: بنية جاهزة للاختبارات

## التوسعات المستقبلية

1. **Caching**: إضافة Redis للتخزين المؤقت
2. **Database**: إضافة قاعدة بيانات لتخزين البيانات
3. **Authentication**: إضافة نظام مصادقة
4. **Rate Limiting**: إضافة حدود للطلبات
5. **Monitoring**: إضافة مراقبة وسجلات
6. **CI/CD**: إضافة خطوط أنابيب التكامل المستمر

## الاعتمادات

- **FastAPI**: إطار عمل الويب
- **Pydantic**: التحقق من البيانات
- **Uvicorn**: ASGI Server
- **Requests**: HTTP Client
- **OpenWeatherMap**: مصدر بيانات الطقس

