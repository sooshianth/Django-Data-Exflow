# Django Data Exflow

یک اپلیکیشن Django قدرتمند برای مدیریت ورود و خروج داده‌ها با رابط کاربری فارسی و پشتیبانی کامل از فرمت‌های Excel و CSV.

## 📋 فهرست مطالب

- [ویژگی‌ها](#ویژگی‌ها)
- [نصب و راه‌اندازی](#نصب-و-راه‌اندازی)
- [استفاده](#استفاده)
- [ساختار پروژه](#ساختار-پروژه)
- [API](#api)
- [امنیت](#امنیت)
- [مشارکت](#مشارکت)
- [مجوز](#مجوز)

## ✨ ویژگی‌ها

### 🔄 ورود داده (Import)
- **پشتیبانی از فرمت‌های مختلف**: Excel (.xlsx, .xls) و CSV
- **پیش‌نمایش داده**: مشاهده و ویرایش داده‌ها قبل از ورود
- **نگاشت فیلدها**: تطبیق ستون‌های فایل با فیلدهای مدل Django
- **اعتبارسنجی هوشمند**: بررسی صحت داده‌ها و شناسایی خطاها
- **پشتیبانی از Choices**: تطبیق خودکار مقادیر با گزینه‌های تعریف شده
- **مدیریت ForeignKey**: جستجوی خودکار اشیاء مرتبط
- **پشتیبانی از تاریخ جلالی**: ورود تاریخ‌های شمسی
- **قابلیت بازگشت**: امکان بازگردانی عملیات ورود داده

### 📤 خروج داده (Export)
- **انتخاب فیلدها**: انتخاب دقیق فیلدهای مورد نظر برای خروج
- **فرمت‌های خروجی**: Excel و CSV
- **پشتیبانی از چندین مدل**: خروج همزمان از چندین مدل
- **تبدیل خودکار تاریخ**: تبدیل تاریخ‌ها به فرمت قابل خواندن

### 📊 داشبورد و گزارش‌گیری
- **آمار جامع**: نمایش آمار ورود و خروج داده‌ها
- **نمودارهای تعاملی**: نمایش روند فعالیت‌ها
- **تاریخچه عملیات**: ردیابی کامل تمام عملیات انجام شده
- **لاگ‌های تفصیلی**: ثبت جزئیات هر عملیات

### 🔒 امنیت و کنترل دسترسی
- **احراز هویت**: نیاز به ورود کاربر
- **کنترل نقش**: محدودیت دسترسی بر اساس نقش کاربر
- **اعتبارسنجی فایل**: بررسی نوع و حجم فایل‌ها
- **محافظت از تزریق**: پاکسازی و اعتبارسنجی داده‌های ورودی

## 🚀 نصب و راه‌اندازی

### پیش‌نیازها
- Python 3.8+
- Django 3.2+
- PostgreSQL/MySQL/SQLite

### نصب از PyPI (توصیه شده)

```bash
pip install django-data-exflow
```

### نصب از منبع

1. **کلون کردن پروژه**:
```bash
git clone https://github.com/your-username/django-data-exflow.git
cd django-data-exflow
```

2. **نصب وابستگی‌ها**:
```bash
pip install -r requirements.txt
```

3. **نصب پکیج**:
```bash
pip install -e .
```

### تنظیمات Django

4. **اضافه کردن به INSTALLED_APPS**:
```python
# settings.py
INSTALLED_APPS = [
    # ... other apps
    'data_exflow',
]
```

5. **تنظیمات پایگاه داده**:
```python
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_database',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

6. **اجرای مایگریشن‌ها**:
```bash
python manage.py makemigrations
python manage.py migrate
```

7. **ایجاد کاربر ادمین**:
```bash
python manage.py createsuperuser
```

8. **اضافه کردن URL ها**:
```python
# urls.py (main project)
from django.urls import path, include

urlpatterns = [
    # ... other patterns
    path('data-exflow/', include('data_exflow.urls')),
]
```

9. **اجرای سرور**:
```bash
python manage.py runserver
```

### تنظیمات اضافی

#### تنظیم MEDIA_ROOT
```python
# settings.py
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_URL = '/media/'
```

#### تنظیم Cache (برای قفل‌های جلسه)
```python
# settings.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

## 📖 استفاده

### دسترسی به رابط کاربری

پس از نصب و تنظیم، می‌توانید از طریق آدرس زیر به رابط کاربری دسترسی پیدا کنید:

```
http://localhost:8000/data-exflow/
```

### ورود داده

1. **انتخاب مدل**: از صفحه ورود داده، مدل مورد نظر را انتخاب کنید
2. **آپلود فایل**: فایل Excel یا CSV خود را آپلود کنید
3. **پیش‌نمایش**: داده‌ها را بررسی و در صورت نیاز ویرایش کنید
4. **نگاشت فیلدها**: ستون‌های فایل را با فیلدهای مدل تطبیق دهید
5. **اعتبارسنجی**: صحت داده‌ها را بررسی کنید
6. **ورود داده**: عملیات ورود را انجام دهید

### خروج داده

1. **انتخاب مدل**: مدل‌های مورد نظر را انتخاب کنید
2. **انتخاب فیلدها**: فیلدهای مورد نظر برای خروج را مشخص کنید
3. **تأیید و دانلود**: فایل خروجی را دریافت کنید

### نمونه فایل

برای دریافت نمونه فایل با فرمت صحیح:
```
GET /data_exflow/import/sample-file/?content_type_id=1&format=xlsx
```

## 🏗️ ساختار پروژه

```
data_exflow/
├── models.py              # مدل‌های اصلی
├── views.py               # ویوهای اپلیکیشن
├── utils.py               # توابع کمکی
├── urls.py                # مسیرهای URL
├── admin.py               # تنظیمات ادمین
├── apps.py                # تنظیمات اپلیکیشن
├── migrations/            # فایل‌های مایگریشن
├── templates/             # قالب‌های HTML
│   └── data_exflow/
├── static/                # فایل‌های استاتیک
│   ├── css/
│   ├── js/
│   └── img/
└── templatetags/          # تگ‌های سفارشی
```

### مدل‌های اصلی

- **ImportExportSession**: مدیریت جلسات ورود/خروج
- **ImportExportLog**: ثبت لاگ‌های عملیات
- **ImportRecord**: ردیابی رکوردهای وارد شده برای بازگشت

## 🔌 API

### دریافت مدل‌ها
```http
GET /data_exflow/api/models/
```

### دریافت فیلدهای مدل
```http
GET /data_exflow/api/model-fields/{app_label}/{model_name}/
```

### ویرایش سلول
```http
POST /data_exflow/api/edit-cell/{session_id}/
Content-Type: application/json

{
    "row": 0,
    "column": "field_name",
    "value": "new_value"
}
```

## 🔐 امنیت

### کنترل دسترسی
- تمام ویوها نیاز به احراز هویت دارند
- کنترل دسترسی بر اساس نقش کاربر (`admin`, `logistics_manager`)
- اعتبارسنجی ContentType برای جلوگیری از دسترسی غیرمجاز

### اعتبارسنجی فایل
- بررسی نوع فایل (فقط Excel و CSV)
- محدودیت حجم فایل (10MB)
- پاکسازی نام فایل

### محافظت از داده
- پاکسازی و اعتبارسنجی تمام داده‌های ورودی
- استفاده از Django ORM برای جلوگیری از SQL Injection
- اعتبارسنجی ForeignKey و Choices

## 🛠️ توسعه

### افزودن مدل جدید

برای افزودن مدل جدید به سیستم:

1. **تعریف مدل در Django**:
```python
class MyModel(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    
    class Meta:
        verbose_name = "مدل من"
```

2. **ثبت در ادمین**:
```python
@admin.register(MyModel)
class MyModelAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
```

### سفارشی‌سازی اعتبارسنجی

```python
# utils.py
def custom_validate_field(value, field_obj):
    # منطق اعتبارسنجی سفارشی
    return validated_value
```

### افزودن فرمت فایل جدید

```python
# utils.py
def read_file_to_dataframe(file_path, file_extension):
    if file_extension == '.json':
        return pd.read_json(file_path)
    # سایر فرمت‌ها...
```

## 🐛 عیب‌یابی

### مشکلات رایج

1. **خطای Permission Denied**:
   - بررسی مجوزهای پوشه MEDIA_ROOT
   - تنظیم مجوزهای مناسب برای IIS AppPool

2. **خطای Database Connection**:
   - بررسی تنظیمات پایگاه داده
   - اطمینان از اجرای سرور پایگاه داده

3. **خطای Import Validation**:
   - بررسی فرمت داده‌ها
   - اطمینان از صحت ForeignKey ها

### لاگ‌ها

تمام عملیات در جدول `ImportExportLog` ثبت می‌شوند:
```python
# مشاهده لاگ‌ها
logs = ImportExportLog.objects.filter(session=session)
```

## 📝 مشارکت

1. Fork کنید
2. شاخه جدید ایجاد کنید (`git checkout -b feature/amazing-feature`)
3. تغییرات را commit کنید (`git commit -m 'Add amazing feature'`)
4. Push کنید (`git push origin feature/amazing-feature`)
5. Pull Request ایجاد کنید

## 📄 مجوز

این پروژه تحت مجوز MIT منتشر شده است. برای جزئیات بیشتر فایل [LICENSE](LICENSE) را مطالعه کنید.

## 📞 پشتیبانی

- **ایمیل**: support@example.com
- **Issues**: [GitHub Issues](https://github.com/your-username/django-data-exflow/issues)
- **مستندات**: [Wiki](https://github.com/your-username/django-data-exflow/wiki)

## 🙏 تشکر

از تمام مشارکت‌کنندگان و کاربران این پروژه تشکر می‌کنیم.

---

**نکته**: این پروژه برای استفاده در محیط‌های تولیدی طراحی شده و شامل تمام ویژگی‌های امنیتی و عملکردی مورد نیاز است.
