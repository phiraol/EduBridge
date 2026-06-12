"""
Admin configuration for users app.
"""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, TeacherProfile, AdminProfile


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Custom admin for User model.
    """
    list_display = ['username', 'email', 'get_full_name', 'role', 'is_active', 'created_at']
    list_filter = ['role', 'is_active', 'created_at']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    
    fieldsets = (
        ('Personal Info', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Contact', {'fields': ('phone', 'school_name')}),
        ('Role & Status', {'fields': ('role', 'is_active')}),
        ('Permissions', {'fields': ('is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important Dates', {'fields': ('last_login', 'last_login_at', 'date_joined')}),
    )
    
    readonly_fields = ('last_login_at', 'date_joined', 'created_at', 'updated_at')


@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    """
    Admin for TeacherProfile model.
    """
    list_display = ['get_teacher_name', 'qualification', 'experience_years', 'verification_status', 'total_uploads']
    list_filter = ['verification_status', 'created_at']
    search_fields = ['user__username', 'user__email', 'user__first_name']
    readonly_fields = ['total_uploads', 'created_at', 'updated_at']
    
    def get_teacher_name(self, obj):
        return obj.user.get_full_name()
    get_teacher_name.short_description = 'Teacher Name'


@admin.register(AdminProfile)
class AdminProfileAdmin(admin.ModelAdmin):
    """
    Admin for AdminProfile model.
    """
    list_display = ['get_admin_name', 'department', 'created_at']
    search_fields = ['user__username', 'user__email']
    readonly_fields = ['created_at', 'updated_at']
    
    def get_admin_name(self, obj):
        return obj.user.get_full_name()
    get_admin_name.short_description = 'Admin Name'
