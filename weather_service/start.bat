@echo off
REM سكريبت بدء تشغيل الخدمة على Windows

echo 🚀 بدء تشغيل Weather Service...
echo.

REM التحقق من وجود ملف .env
if not exist .env (
    echo ⚠️  ملف .env غير موجود. يتم نسخه من env.example...
    copy env.example .env
    echo ⚠️  يرجى تعديل ملف .env وإضافة مفتاح OpenWeather API
    echo.
)

REM التحقق من وجود Docker وقابلية الوصول إليه
where docker >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    REM التحقق من أن Docker يعمل
    docker info >nul 2>nul
    if %ERRORLEVEL% EQU 0 (
        echo 🐳 استخدام Docker...
        echo.
        docker-compose up --build
        goto :end
    ) else (
        echo ⚠️  Docker مثبت لكنه غير مشغّل.
        echo 💡 يرجى تشغيل Docker Desktop أولاً
        echo 💡 أو استخدم: start-local.bat للتشغيل بدون Docker
        echo.
        choice /C YN /M "هل تريد تشغيل الخدمة بدون Docker الآن"
        if errorlevel 2 goto :end
        if errorlevel 1 goto :local
    )
) else (
    echo 🐍 Docker غير مثبت. سيتم تشغيل الخدمة بدون Docker...
    echo.
    goto :local
)

:local
echo 🐍 استخدام Python مباشرة...
echo.

if not exist venv (
    echo 📦 إنشاء بيئة افتراضية...
    python -m venv venv
    echo.
)

echo 📦 تفعيل البيئة الافتراضية...
call venv\Scripts\activate.bat

echo 📦 تثبيت المكتبات...
pip install -r requirements.txt
echo.

    echo 🚀 تشغيل الخدمة على http://localhost:4499
    echo 📖 التوثيق: http://localhost:4499/docs
    echo ⏹️  لإيقاف الخدمة، اضغط Ctrl+C
    echo.

uvicorn app.main:app --host 0.0.0.0 --port 4499 --reload

:end
