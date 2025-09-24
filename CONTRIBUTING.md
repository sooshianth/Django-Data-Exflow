# Django Data Exflow

## Development Setup

### Prerequisites
- Python 3.8+
- Django 3.2+
- Git

### Setup for Development

1. Clone the repository:
```bash
git clone https://github.com/your-username/django-data-exflow.git
cd django-data-exflow
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install development dependencies:
```bash
pip install -r requirements.txt
pip install -e .
```

4. Run tests:
```bash
python manage.py test
```

### Building the Package

1. Install build tools:
```bash
pip install build twine
```

2. Build the package:
```bash
python -m build
```

3. Upload to PyPI (test):
```bash
python -m twine upload --repository testpypi dist/*
```

4. Upload to PyPI (production):
```bash
python -m twine upload dist/*
```

### Version Management

Update version in:
- `setup.py`
- `__init__.py`
- `README.md` (if needed)

### Testing

Run the test suite:
```bash
python manage.py test data_exflow
```

### Code Quality

Format code:
```bash
black data_exflow/
isort data_exflow/
```

Lint code:
```bash
flake8 data_exflow/
pylint data_exflow/
```
