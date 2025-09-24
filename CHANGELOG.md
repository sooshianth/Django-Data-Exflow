# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-01-XX

### Added
- Initial release of Django Data Exflow
- Comprehensive data import functionality for Excel (.xlsx, .xls) and CSV files
- Data export functionality with field selection
- Persian language support throughout the interface
- Field mapping and validation system
- Data preview and inline editing capabilities
- Import rollback functionality
- Role-based access control (admin, logistics_manager)
- Comprehensive logging and audit trail
- API endpoints for model and field information
- Sample file generation for import templates
- Dashboard with statistics and charts
- Support for Django 3.2+ and Python 3.8+

### Features
- Import data from Excel and CSV files with field mapping
- Export data to Excel and CSV formats
- Validate data before import with detailed error reporting
- Preview and edit data before processing
- Rollback import operations
- Persian date support
- ForeignKey field handling with automatic lookup
- Choices field validation
- File size and type validation
- Session-based processing with locking mechanism
- Comprehensive logging system
- Dashboard with usage statistics
- API endpoints for programmatic access

### Security
- User authentication required for all operations
- Role-based access control
- File type and size validation
- Input sanitization and validation
- Protection against SQL injection
- Content type validation for model access

### Dependencies
- Django >= 3.2
- pandas >= 1.3.0
- numpy >= 1.21.0
- openpyxl >= 3.0.0
