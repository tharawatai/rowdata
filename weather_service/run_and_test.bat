@echo off
REM سكريبت لتشغيل الخدمة واختبار endpoints

echo ================================================
echo Weather Service - Run and Test
echo ================================================
echo.

REM التحقق من ملف .env
if not exist .env (
    echo Creating .env file...
    copy env.example .env
)

REM تعيين متغير البيئة
set OPENWEATHER_API_KEY=db1e15d44ad790e3f42e2480d7880f01

REM تشغيل الخادم في نافذة منفصلة
echo Starting server in new window...
start "Weather Service API" cmd /k "cd /d %~dp0 && .\venv\Scripts\activate && set OPENWEATHER_API_KEY=db1e15d44ad790e3f42e2480d7880f01 && uvicorn app.main:app --host 0.0.0.0 --port 4499"

echo Waiting for server to start (15 seconds)...
timeout /t 15 /nobreak >nul

echo.
echo ================================================
echo Testing Endpoints
echo ================================================
echo.

REM تشغيل سكريبت الاختبار
.\venv\Scripts\python.exe test_endpoints.py

echo.
echo ================================================
echo Server is running in the separate window.
echo Close that window to stop the server.
echo ================================================
pause

