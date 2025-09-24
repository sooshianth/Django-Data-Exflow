# راهنمای انتشار پکیج روی PyPI

## مرحله 1: آماده‌سازی

### 1.1 نصب ابزارهای مورد نیاز
```bash
pip install --upgrade pip setuptools wheel twine
```

### 1.2 به‌روزرسانی اطلاعات پکیج
در فایل `setup.py` اطلاعات زیر را تغییر دهید:
- `author`: نام شما
- `author_email`: ایمیل شما
- `url`: آدرس GitHub repository شما

## مرحله 2: ساخت پکیج

### 2.1 ساخت پکیج با setuptools
```bash
python setup.py sdist bdist_wheel
```

### 2.2 یا استفاده از build (اگر نصب شد)
```bash
python -m build
```

## مرحله 3: تست پکیج

### 3.1 آپلود به TestPyPI (توصیه شده)
```bash
# ابتدا در TestPyPI حساب بسازید: https://test.pypi.org/
twine upload --repository testpypi dist/*
```

### 3.2 تست نصب از TestPyPI
```bash
pip install --index-url https://test.pypi.org/simple/ django-data-exflow
```

## مرحله 4: انتشار نهایی

### 4.1 آپلود به PyPI اصلی
```bash
# ابتدا در PyPI حساب بسازید: https://pypi.org/
twine upload dist/*
```

### 4.2 تست نصب نهایی
```bash
pip install django-data-exflow
```

## نکات مهم:

1. **نام پکیج**: نام `django-data-exflow` ممکن است قبلاً استفاده شده باشد. نام منحصر به فرد انتخاب کنید.

2. **ورژن**: هر بار که تغییر می‌دهید، ورژن را افزایش دهید.

3. **README**: فایل README.md باید کامل و واضح باشد.

4. **LICENSE**: مطمئن شوید فایل LICENSE موجود است.

## دستورات کامل:

```bash
# 1. نصب ابزارها
pip install --upgrade pip setuptools wheel twine

# 2. ساخت پکیج
python setup.py sdist bdist_wheel

# 3. تست محلی
twine check dist/*

# 4. آپلود به TestPyPI
twine upload --repository testpypi dist/*

# 5. آپلود به PyPI اصلی
twine upload dist/*
```

## تغییر نام پکیج:

اگر نام پکیج قبلاً استفاده شده، در `setup.py` تغییر دهید:
```python
name='django-data-exflow-yourname',  # نام منحصر به فرد
```
