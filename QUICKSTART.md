# Django Data Exflow

## Quick Start Guide

### Installation

```bash
pip install django-data-exflow
```

### Basic Setup

1. Add to `INSTALLED_APPS`:
```python
INSTALLED_APPS = [
    # ... other apps
    'data_exflow',
]
```

2. Add URL patterns:
```python
urlpatterns = [
    path('data-exflow/', include('data_exflow.urls')),
]
```

3. Run migrations:
```bash
python manage.py migrate
```

4. Access the interface:
```
http://localhost:8000/data-exflow/
```

### Usage

#### Import Data
1. Go to Import page
2. Select a model
3. Upload Excel/CSV file
4. Map fields
5. Validate and process

#### Export Data
1. Go to Export page
2. Select models and fields
3. Choose format (Excel/CSV)
4. Download file

### Configuration

#### Media Settings
```python
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_URL = '/media/'
```

#### Cache Settings (for session locking)
```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

### API Endpoints

- `GET /data-exflow/api/models/` - List available models
- `GET /data-exflow/api/model-fields/{app_label}/{model_name}/` - Get model fields
- `POST /data-exflow/api/edit-cell/{session_id}/` - Edit cell in preview
- `GET /data-exflow/import/sample-file/` - Download sample file

### Requirements

- Python 3.8+
- Django 3.2+
- pandas
- numpy
- openpyxl

### Support

- Documentation: [GitHub Wiki](https://github.com/your-username/django-data-exflow/wiki)
- Issues: [GitHub Issues](https://github.com/your-username/django-data-exflow/issues)
- License: MIT
