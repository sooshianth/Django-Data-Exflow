#!/usr/bin/env python
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8') as f:
            return f.read()
    return "Django Data Exflow - A powerful Django application for data import/export with Persian language support"

# Read requirements
def read_requirements():
    requirements_path = os.path.join(os.path.dirname(__file__), 'requirements.txt')
    if os.path.exists(requirements_path):
        with open(requirements_path, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip() and not line.startswith('#')]
    return [
        'Django>=3.2',
        'pandas>=1.3.0',
        'numpy>=1.21.0',
        'openpyxl>=3.0.0',
    ]

setup(
    name='django-data-exflow',
    version='1.0.0',
    description='A powerful Django application for data import/export with Persian language support',
    long_description=read_readme(),
    long_description_content_type='text/markdown',
    author='Your Name',  # تغییر دهید
    author_email='your.email@example.com',  # تغییر دهید
    url='https://github.com/your-username/django-data-exflow',  # تغییر دهید
    packages=find_packages(),
    include_package_data=True,
    package_data={
        'data_exflow': [
            'templates/data_exflow/*.html',
            'static/css/*.css',
            'static/js/*.js',
            'static/img/*',
            'migrations/*.py',
            'templatetags/*.py',
        ],
    },
    install_requires=read_requirements(),
    python_requires='>=3.8',
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Environment :: Web Environment',
        'Framework :: Django',
        'Framework :: Django :: 3.2',
        'Framework :: Django :: 4.0',
        'Framework :: Django :: 4.1',
        'Framework :: Django :: 4.2',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Topic :: Internet :: WWW/HTTP',
        'Topic :: Internet :: WWW/HTTP :: Dynamic Content',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: Office/Business',
        'Topic :: Text Processing',
    ],
    keywords='django data import export excel csv persian farsi',
    project_urls={
        'Bug Reports': 'https://github.com/your-username/django-data-exflow/issues',
        'Source': 'https://github.com/your-username/django-data-exflow',
        'Documentation': 'https://github.com/your-username/django-data-exflow/wiki',
    },
    zip_safe=False,
)
