# Windows Installation Guide

## مشکل نصب در Windows

اگر در Windows با خطای compilation مواجه شدید، این راه‌حل‌ها را امتحان کنید:

### راه‌حل 1: برای Python 3.13 (توصیه شده)

```bash
# Step 1: نصب پکیج بدون dependencies
pip install --no-deps -e .

# Step 2: نصب Django
pip install Django==4.2.7

# Step 3: نصب numpy از nightly builds (پشتیبانی از Python 3.13)
pip install --pre --extra-index-url https://pypi.anaconda.org/scientific-python-nightly-wheels/simple numpy

# Step 4: نصب pandas از nightly builds
pip install --pre --extra-index-url https://pypi.anaconda.org/scientific-python-nightly-wheels/simple pandas

# Step 5: نصب openpyxl
pip install openpyxl
```

### راه‌حل 2: نصب نسخه‌های مشخص (برای Python قدیمی‌تر)

```bash
pip install pandas==2.1.4 numpy==1.24.4 openpyxl==3.1.2
pip install -e .
```

### راه‌حل 2: استفاده از pre-compiled wheels

```bash
pip install --only-binary=all pandas numpy openpyxl
pip install -e .
```

### راه‌حل 3: استفاده از Conda

```bash
conda install pandas numpy openpyxl
pip install -e .
```

### راه‌حل 4: نصب Visual Studio Build Tools

1. دانلود کنید از: https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. نصب کنید "C++ build tools"
3. سپس:
```bash
pip install -r requirements.txt
pip install -e .
```

### راه‌حل 5: استفاده از Python قدیمی‌تر

اگر Python 3.13 استفاده می‌کنید، ممکن است با مشکلات compatibility مواجه شوید. توصیه می‌شود از Python 3.10 یا 3.11 استفاده کنید.

## تست نصب

```bash
python -c "import data_exflow; print('نصب موفق!')"
```

## استفاده در Django

```python
# settings.py
INSTALLED_APPS = [
    'data_exflow',
]

# urls.py
urlpatterns = [
    path('data-exflow/', include('data_exflow.urls')),
]
```

## دستورات مفید

```bash
# بررسی نصب
python manage.py check_installation

# اجرای migrations
python manage.py migrate

# اجرای سرور
python manage.py runserver
```
