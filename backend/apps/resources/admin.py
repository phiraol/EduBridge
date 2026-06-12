"""
Admin configuration for resources app.
"""

from django.contrib import admin
from .models import Grade, Subject, Resource, ResourceTag, ResourceDownload


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    """Admin for Grade model."""
    list_display = ['grade_number', 'resource_count', 'created_at']
    readonly_fields = ['created_at']
    
    def resource_count(self, obj):
        return obj.resources.filter(is_approved=True).count()
    resource_count.short_description = 'Approved Resources'


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    """Admin for Subject model."""
    list_display = ['get_name_display', 'resource_count', 'created_at']
    readonly_fields = ['created_at']
    
    def resource_count(self, obj):
        return obj.resources.filter(is_approved=True).count()
    resource_count.short_description = 'Approved Resources'


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    """Admin for Resource model."""
    list_display = ['title', 'grade', 'subject', 'resource_type', 'is_approved', 'is_featured', 'view_count', 'download_count', 'created_at']
    list_filter = ['is_approved', 'is_featured', 'resource_type', 'grade', 'subject', 'created_at']
    search_fields = ['title', 'description', 'author']
    readonly_fields = ['file_size', 'view_count', 'download_count', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'author')
        }),
        ('Classification', {
            'fields': ('grade', 'subject', 'resource_type', 'language')
        }),
        ('File Information', {
            'fields': ('file', 'file_size', 'pages')
        }),
        ('Metadata', {
            'fields': ('version', 'uploaded_by')
        }),
        ('Status', {
            'fields': ('is_approved', 'is_featured')
        }),
        ('Statistics', {
            'fields': ('view_count', 'download_count')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'published_at')
        }),
    )
    
    readonly_fields = ['file_size', 'view_count', 'download_count', 'created_at', 'updated_at']


@admin.register(ResourceTag)
class ResourceTagAdmin(admin.ModelAdmin):
    """Admin for ResourceTag model."""
    list_display = ['resource', 'tag']
    search_fields = ['resource__title', 'tag']
    list_filter = ['tag']


@admin.register(ResourceDownload)
class ResourceDownloadAdmin(admin.ModelAdmin):
    """Admin for ResourceDownload model."""
    list_display = ['resource', 'downloaded_at', 'ip_address']
    list_filter = ['downloaded_at']
    search_fields = ['resource__title', 'ip_address']
    readonly_fields = ['downloaded_at']
    date_hierarchy = 'downloaded_at'
