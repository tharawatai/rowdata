@echo off
REM سكريبت تشغيل الخدمة محلياً بدون Docker

echo 🐍 تشغيل Weather Service محلياً (بدون Docker)...
echo.

REM التحقق من وجود ملف .env
if not exist .env (
    echo ⚠️  ملف .env غير موجود. يتم نسخه من env.example...
    copy env.example .env
    echo ⚠️  يرجى تعديل ملف .env وإضافة مفتاح OpenWeather API
    echo.
)

REM التحقق من وجود Python
python --version >nul 2>nul
if errorlevel 1 (
    echo ❌ Python غير مثبت. يرجى تثبيت Python أولاً.
    pause
    exit /b 1
)

REM إنشاء بيئة افتراضية إذا لم تكن موجودة
if not exist venv (
    echo 📦 إنشاء بيئة افتراضية...
    python -m venv venv
    echo.
)

REM تفعيل البيئة الافتراضية
echo 📦 تفعيل البيئة الافتراضية...
call venv\Scripts\activate.bat

REM تثبيت المكتبات
echo 📦 تثبيت المكتبات...
pip install -q -r requirements.txt
echo.

REM التحقق من وجود .env وتحميل المتغيرات
if exist .env (
    echo 📝 تحميل متغيرات البيئة من .env...
    for /f "tokens=1,* delims==" %%a in (.env) do (
        set "%%a=%%b"
    )
)

REM التحقق من وجود مفتاح API
if "%OPENWEATHER_API_KEY%"=="" (
    echo ⚠️  تحذير: OPENWEATHER_API_KEY غير محدد في ملف .env
    echo ⚠️  سيحاول التطبيق قراءته من متغيرات البيئة
    echo.
)

echo 🚀 بدء تشغيل الخدمة على http://localhost:4499
echo 📖 التوثيق: http://localhost:4499/docs
echo.
echo ⏹️  لإيقاف الخدمة، اضغط Ctrl+C
echo.

uvicorn app.main:app --host 0.0.0.0 --port 4499 --reload

