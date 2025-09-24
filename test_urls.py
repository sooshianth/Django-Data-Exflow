"""
Test URLs for Django Data Exflow
"""

from django.urls import path, include

urlpatterns = [
    path('admin/', include('django.contrib.admin.urls')),
    path('data-exflow/', include('data_exflow.urls')),
]
