"""
School models for managing school information.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _


class School(models.Model):
    """
    School information and settings.
    """
    
    STATUS_CHOICES = [
        ('active', _('Active')),
        ('inactive', _('Inactive')),
        ('trial', _('Trial')),
    ]
    
    name = models.CharField(
        max_length=255,
        unique=True,
        help_text=_('School name')
    )
    code = models.CharField(
        max_length=50,
        unique=True,
        help_text=_('School code or identifier')
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text=_('School description')
    )
    
    # Location
    region = models.CharField(
        max_length=100,
        default='Wollega Zone',
        help_text=_('Region/Zone')
    )
    woreda = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text=_('District/Woreda')
    )
    kebele = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text=_('Sub-district/Kebele')
    )
    address = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text=_('Physical address')
    )
    
    # Contact Information
    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        help_text=_('School phone number')
    )
    email = models.EmailField(
        blank=True,
        null=True,
        help_text=_('School email')
    )
    principal_name = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text=_('Principal name')
    )
    principal_email = models.EmailField(
        blank=True,
        null=True,
        help_text=_('Principal email')
    )
    
    # Statistics
    total_students = models.IntegerField(
        default=0,
        help_text=_('Total student count')
    )
    total_teachers = models.IntegerField(
        default=0,
        help_text=_('Total teacher count')
    )
    computer_lab_count = models.IntegerField(
        default=1,
        help_text=_('Number of computer labs')
    )
    computers_available = models.IntegerField(
        default=0,
        help_text=_('Number of computers')
    )
    
    # Deployment
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='trial',
        help_text=_('School status')
    )
    deployment_type = models.CharField(
        max_length=50,
        choices=[
            ('local', _('Local Server')),
            ('cloud', _('Cloud Deployment')),
            ('hybrid', _('Hybrid')),
        ],
        default='local',
        help_text=_('Deployment type')
    )
    is_online = models.BooleanField(
        default=True,
        help_text=_('Whether school has internet access')
    )
    bandwidth_mbps = models.IntegerField(
        default=0,
        help_text=_('Bandwidth in Mbps (0 = unknown)')
    )
    
    # Subscription
    trial_expires_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_('Trial expiration date')
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    activated_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_('When school was activated')
    )
    
    class Meta:
        ordering = ['name']
        verbose_name = _('School')
        verbose_name_plural = _('Schools')
        indexes = [
            models.Index(fields=['code']),
            models.Index(fields=['status']),
            models.Index(fields=['region']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.code})"


class SchoolConfiguration(models.Model):
    """
    School-specific configuration and settings.
    """
    
    school = models.OneToOneField(
        School,
        on_delete=models.CASCADE,
        related_name='configuration',
        primary_key=True
    )
    
    # Features
    enable_offline_mode = models.BooleanField(
        default=True,
        help_text=_('Enable offline functionality')
    )
    enable_discussions = models.BooleanField(
        default=False,
        help_text=_('Enable discussion forums')
    )
    enable_quizzes = models.BooleanField(
        default=False,
        help_text=_('Enable practice quizzes')
    )
    
    # Settings
    max_file_upload_size_mb = models.IntegerField(
        default=100,
        help_text=_('Maximum file upload size in MB')
    )
    maintenance_window = models.CharField(
        max_length=50,
        default='22:00-23:00',
        help_text=_('Maintenance window (HH:MM-HH:MM)')
    )
    
    # Localization
    language = models.CharField(
        max_length=50,
        default='english',
        choices=[
            ('english', _('English')),
            ('amharic', _('Amharic')),
            ('oromifa', _('Oromifa')),
        ]
    )
    
    # Branding
    logo_url = models.URLField(
        blank=True,
        null=True,
        help_text=_('School logo URL')
    )
    primary_color = models.CharField(
        max_length=7,
        default='#2563eb',
        help_text=_('Primary brand color (hex)')
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('School Configuration')
        verbose_name_plural = _('School Configurations')
    
    def __str__(self):
        return f"Config: {self.school.name}"
