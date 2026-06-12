"""
User models for authentication and role management.
"""

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    """
    Custom user model extending Django's AbstractUser.
    Supports teachers and admin roles.
    """
    
    ROLE_CHOICES = [
        ('teacher', _('Teacher')),
        ('admin', _('Administrator')),
        ('superuser', _('Superuser')),
    ]
    
    email = models.EmailField(unique=True)
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='teacher',
        help_text=_('User role in the system')
    )
    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        help_text=_('Contact phone number')
    )
    school_name = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text=_('Associated school name')
    )
    is_active = models.BooleanField(
        default=True,
        help_text=_('Whether this user account is active')
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_login_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = _('User')
        verbose_name_plural = _('Users')
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['role']),
            models.Index(fields=['is_active']),
        ]
    
    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"
    
    def has_perm_upload(self):
        """Check if user can upload resources."""
        return self.role in ['teacher', 'admin', 'superuser']
    
    def has_perm_manage_teachers(self):
        """Check if user can manage teachers."""
        return self.role in ['admin', 'superuser']


class TeacherProfile(models.Model):
    """
    Extended profile for teachers with additional metadata.
    """
    
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        primary_key=True,
        related_name='teacher_profile'
    )
    bio = models.TextField(
        blank=True,
        null=True,
        help_text=_('Teacher biography')
    )
    qualification = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text=_('Educational qualifications')
    )
    experience_years = models.IntegerField(
        default=0,
        help_text=_('Years of teaching experience')
    )
    verification_status = models.CharField(
        max_length=20,
        choices=[
            ('pending', _('Pending')),
            ('verified', _('Verified')),
            ('rejected', _('Rejected')),
        ],
        default='pending',
        help_text=_('Teacher verification status')
    )
    verified_at = models.DateTimeField(null=True, blank=True)
    total_uploads = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('Teacher Profile')
        verbose_name_plural = _('Teacher Profiles')
    
    def __str__(self):
        return f"Profile: {self.user.get_full_name()}"


class AdminProfile(models.Model):
    """
    Extended profile for administrators.
    """
    
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        primary_key=True,
        related_name='admin_profile'
    )
    department = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text=_('Department or ministry')
    )
    permissions = models.JSONField(
        default=dict,
        blank=True,
        help_text=_('Additional admin permissions')
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('Admin Profile')
        verbose_name_plural = _('Admin Profiles')
    
    def __str__(self):
        return f"Admin: {self.user.get_full_name()}"
