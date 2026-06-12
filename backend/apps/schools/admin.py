"""
Admin configuration for schools app.
"""

from django.contrib import admin
from .models import School, SchoolConfiguration


@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    """Admin for School model."""
    list_display = ['name', 'code', 'region', 'status', 'total_students', 'total_teachers', 'created_at']
    list_filter = ['status', 'deployment_type', 'region', 'created_at']
    search_fields = ['name', 'code', 'region', 'principal_name']
    readonly_fields = ['created_at', 'updated_at', 'activated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'code', 'description')
        }),
        ('Location', {
            'fields': ('region', 'woreda', 'kebele', 'address')
        }),
        ('Contact Information', {
            'fields': ('phone', 'email', 'principal_name', 'principal_email')
        }),
        ('Statistics', {
            'fields': ('total_students', 'total_teachers', 'computer_lab_count', 'computers_available')
        }),
        ('Deployment', {
            'fields': ('status', 'deployment_type', 'is_online', 'bandwidth_mbps')
        }),
        ('Subscription', {
            'fields': ('trial_expires_at',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'activated_at')
        }),
    )


@admin.register(SchoolConfiguration)
class SchoolConfigurationAdmin(admin.ModelAdmin):
    """Admin for SchoolConfiguration model."""
    list_display = ['school', 'enable_offline_mode', 'language', 'created_at']
    list_filter = ['enable_offline_mode', 'enable_discussions', 'language', 'created_at']
    search_fields = ['school__name']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('School', {
            'fields': ('school',)
        }),
        ('Features', {
            'fields': ('enable_offline_mode', 'enable_discussions', 'enable_quizzes')
        }),
        ('Settings', {
            'fields': ('max_file_upload_size_mb', 'maintenance_window')
        }),
        ('Localization & Branding', {
            'fields': ('language', 'logo_url', 'primary_color')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
