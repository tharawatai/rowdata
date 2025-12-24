# استكشاف الأخطاء وإصلاحها

## مشاكل شائعة وحلولها

### 1. Docker Desktop غير مشغّل

**الخطأ:**
```
error during connect: Get "http://%2F%2F.%2Fpipe%2FdockerDesktopLinuxEngine/v1.51/images/...": 
open //./pipe/dockerDesktopLinuxEngine: The system cannot find the file specified.
```

**الحل:**
1. قم بتشغيل **Docker Desktop** أولاً
2. انتظر حتى يظهر Docker Desktop في حالة "Running"
3. جرب مرة أخرى: `docker-compose up --build`

**أو استخدم التشغيل المحلي بدون Docker:**
```bash
start-local.bat
```

---

### 2. تحذير version في docker-compose.yml

**التحذير:**
```
level=warning msg="docker-compose.yml: the attribute `version` is obsolete"
```

**الحل:**
تم إصلاح هذا بالفعل! تم إزالة `version` من `docker-compose.yml`.

---

### 3. ملف .env غير موجود

**الخطأ:**
```
ملف .env غير موجود
```

**الحل:**
```bash
# نسخ ملف المثال
copy env.example .env

# ثم تعديل .env وإضافة مفتاح API
notepad .env
```

---

### 4. مفتاح API غير صحيح

**الخطأ:**
```
401 Unauthorized
Invalid API key
```

**الحل:**
1. تأكد من صحة مفتاح OpenWeather API في ملف `.env`
2. يمكنك الحصول على مفتاح من: https://openweathermap.org/api
3. تأكد من عدم وجود مسافات إضافية في المفتاح

---

### 5. المنفذ 4499 مستخدم

**الخطأ:**
```
Error: [Errno 10048] Only one usage of each socket address
```

**الحل:**
**الطريقة 1:** تغيير المنفذ في `.env`:
```env
PORT=4500
```

**الطريقة 2:** إيقاف التطبيق الذي يستخدم المنفذ 4499

**التحقق من المنفذ المستخدم:**
```bash
# Windows PowerShell
netstat -ano | findstr :4499

# Linux/Mac
lsof -i :4499
```

---

### 6. Python غير مثبت

**الخطأ:**
```
'python' is not recognized as an internal or external command
```

**الحل:**
1. قم بتثبيت Python من https://www.python.org/downloads/
2. تأكد من إضافة Python إلى PATH أثناء التثبيت
3. أعد تشغيل Terminal/PowerShell

---

### 7. خطأ في تثبيت المكتبات

**الخطأ:**
```
ERROR: Could not install packages due to an OSError
```

**الحل:**
```bash
# تحديث pip
python -m pip install --upgrade pip

# محاولة التثبيت مرة أخرى
pip install -r requirements.txt
```

**أو استخدام --user:**
```bash
pip install --user -r requirements.txt
```

---

### 8. خطأ في تشغيل uvicorn

**الخطأ:**
```
ModuleNotFoundError: No module named 'uvicorn'
```

**الحل:**
```bash
# تأكد من تفعيل البيئة الافتراضية
venv\Scripts\activate

# تثبيت المكتبات
pip install -r requirements.txt
```

---

### 9. خطأ في قراءة ملف .env

**الخطأ:**
```
OPENWEATHER_API_KEY not found
```

**الحل:**
1. تأكد من وجود ملف `.env` في نفس مجلد `app/`
2. تأكد من تنسيق الملف:
   ```env
   OPENWEATHER_API_KEY=your_key_here
   ```
   (بدون مسافات حول =)

3. في Docker، تأكد من أن `.env` موجود في مجلد المشروع

---

### 10. الخدمة لا تستجيب

**التحقق:**
```bash
# فحص الصحة
curl http://localhost:4499/health

# فحص المنفذ
netstat -ano | findstr :4499
```

**الحل:**
1. تحقق من السجلات:
   ```bash
   docker-compose logs
   # أو
   # شاهد output في Terminal
   ```

2. تحقق من إعدادات Firewall

3. أعد تشغيل الخدمة:
   ```bash
   docker-compose restart
   # أو
   # Ctrl+C ثم تشغيل مرة أخرى
   ```

---

## نصائح عامة

### التشغيل بدون Docker (أسهل للتطوير)

```bash
start-local.bat
```

هذا الأسلوب:
- ✅ لا يحتاج Docker
- ✅ أسرع في التطوير
- ✅ أسهل في استكشاف الأخطاء
- ✅ يدعم hot reload

### استخدام Docker (أفضل للإنتاج)

```bash
# تأكد من تشغيل Docker Desktop أولاً
docker-compose up --build
```

---

## الحصول على المساعدة

1. تحقق من السجلات:
   ```bash
   docker-compose logs -f
   ```

2. تحقق من حالة الخدمة:
   ```bash
   curl http://localhost:4499/health
   ```

3. تحقق من التوثيق:
   - http://localhost:4499/docs
   - http://localhost:4499/redoc

4. راجع ملف README.md للحصول على معلومات أكثر

---

## أوامر مفيدة للتشخيص

```bash
# فحص Docker
docker --version
docker-compose --version
docker info

# فحص Python
python --version
pip --version

# فحص المنافذ
netstat -ano | findstr :4499

# فحص ملفات المشروع
dir
dir app

# فحص ملف .env (بدون عرض المحتوى)
if exist .env (echo .env موجود) else (echo .env غير موجود)
```

