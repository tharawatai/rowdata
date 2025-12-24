#!/bin/bash

# سكريبت بدء تشغيل الخدمة

echo "🚀 بدء تشغيل Weather Service..."

# التحقق من وجود ملف .env
if [ ! -f .env ]; then
    echo "⚠️  ملف .env غير موجود. يتم نسخه من env.example..."
    cp env.example .env
    echo "⚠️  يرجى تعديل ملف .env وإضافة مفتاح OpenWeather API"
fi

# التحقق من وجود Docker
if command -v docker &> /dev/null; then
    echo "🐳 استخدام Docker..."
    docker-compose up --build
else
    echo "🐍 استخدام Python مباشرة..."
    if [ ! -d "venv" ]; then
        echo "📦 إنشاء بيئة افتراضية..."
        python3 -m venv venv
    fi
    echo "📦 تفعيل البيئة الافتراضية..."
    source venv/bin/activate
    echo "📦 تثبيت المكتبات..."
    pip install -r requirements.txt
    echo "🚀 تشغيل الخدمة..."
    uvicorn app.main:app --host 0.0.0.0 --port 4499 --reload
fi

