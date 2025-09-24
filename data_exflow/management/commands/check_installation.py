"""
Management command to check Django Data Exflow installation
"""

from django.core.management.base import BaseCommand
from django.apps import apps
from django.conf import settings


class Command(BaseCommand):
    help = 'Check Django Data Exflow installation and configuration'

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('Django Data Exflow Installation Check')
        )
        self.stdout.write('=' * 50)
        
        # Check if app is installed
        if 'data_exflow' in settings.INSTALLED_APPS:
            self.stdout.write(
                self.style.SUCCESS('✓ data_exflow is in INSTALLED_APPS')
            )
        else:
            self.stdout.write(
                self.style.ERROR('✗ data_exflow is NOT in INSTALLED_APPS')
            )
        
        # Check if models are available
        try:
            from data_exflow.models import ImportExportSession, ImportExportLog, ImportRecord
            self.stdout.write(
                self.style.SUCCESS('✓ Models are properly imported')
            )
        except ImportError as e:
            self.stdout.write(
                self.style.ERROR(f'✗ Error importing models: {e}')
            )
        
        # Check if URLs are configured
        try:
            from django.urls import reverse
            reverse('data_exflow:index')
            self.stdout.write(
                self.style.SUCCESS('✓ URLs are properly configured')
            )
        except Exception as e:
            self.stdout.write(
                self.style.WARNING(f'⚠ URL configuration issue: {e}')
            )
        
        # Check dependencies
        dependencies = [
            ('pandas', 'pandas'),
            ('numpy', 'numpy'),
            ('openpyxl', 'openpyxl'),
        ]
        
        self.stdout.write('\nDependency Check:')
        for package_name, import_name in dependencies:
            try:
                __import__(import_name)
                self.stdout.write(
                    self.style.SUCCESS(f'✓ {package_name} is installed')
                )
            except ImportError:
                self.stdout.write(
                    self.style.ERROR(f'✗ {package_name} is NOT installed')
                )
        
        # Check media settings
        if hasattr(settings, 'MEDIA_ROOT') and settings.MEDIA_ROOT:
            self.stdout.write(
                self.style.SUCCESS(f'✓ MEDIA_ROOT is configured: {settings.MEDIA_ROOT}')
            )
        else:
            self.stdout.write(
                self.style.WARNING('⚠ MEDIA_ROOT is not configured')
            )
        
        self.stdout.write('\n' + '=' * 50)
        self.stdout.write(
            self.style.SUCCESS('Installation check completed!')
        )
