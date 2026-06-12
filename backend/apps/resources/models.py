"""
Resource models for educational materials.
"""

from django.db import models
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _
from django.core.validators import FileExtensionValidator
import os

User = get_user_model()


class Grade(models.Model):
    """
    Academic grades/levels.
    """
    
    GRADE_CHOICES = [
        (9, _('Grade 9')),
        (10, _('Grade 10')),
        (11, _('Grade 11')),
        (12, _('Grade 12')),
    ]
    
    grade_number = models.IntegerField(
        unique=True,
        choices=GRADE_CHOICES,
        help_text=_('Grade level')
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text=_('Grade description')
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['grade_number']
        verbose_name = _('Grade')
        verbose_name_plural = _('Grades')
    
    def __str__(self):
        return f"Grade {self.grade_number}"


class Subject(models.Model):
    """
    Academic subjects.
    """
    
    SUBJECT_CHOICES = [
        ('mathematics', _('Mathematics')),
        ('physics', _('Physics')),
        ('chemistry', _('Chemistry')),
        ('biology', _('Biology')),
        ('english', _('English')),
        ('history', _('History')),
        ('geography', _('Geography')),
        ('civic', _('Civic Education')),
        ('other', _('Other')),
    ]
    
    name = models.CharField(
        max_length=100,
        unique=True,
        choices=SUBJECT_CHOICES,
        help_text=_('Subject name')
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text=_('Subject description')
    )
    icon = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        help_text=_('Icon identifier for UI')
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = _('Subject')
        verbose_name_plural = _('Subjects')
    
    def __str__(self):
        return self.get_name_display()


class Resource(models.Model):
    """
    Educational resources (textbooks, notes, exams, exercises).
    """
    
    RESOURCE_TYPE_CHOICES = [
        ('textbook', _('Digital Textbook')),
        ('notes', _('Teacher Notes')),
        ('exam', _('Past Examination Paper')),
        ('exercise', _('Practice Exercise')),
        ('guide', _('Study Guide')),
    ]
    
    LANGUAGE_CHOICES = [
        ('amharic', _('Amharic')),
        ('english', _('English')),
        ('oromifa', _('Oromifa')),
    ]
    
    # Basic Information
    title = models.CharField(
        max_length=255,
        help_text=_('Resource title')
    )
    description = models.TextField(
        blank=True,
        null=True,
        help_text=_('Detailed description')
    )
    
    # Classification
    grade = models.ForeignKey(
        Grade,
        on_delete=models.CASCADE,
        related_name='resources',
        help_text=_('Target grade level')
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='resources',
        help_text=_('Subject area')
    )
    resource_type = models.CharField(
        max_length=20,
        choices=RESOURCE_TYPE_CHOICES,
        help_text=_('Type of resource')
    )
    
    # Language and Content
    language = models.CharField(
        max_length=20,
        choices=LANGUAGE_CHOICES,
        default='english',
        help_text=_('Resource language')
    )
    pages = models.IntegerField(
        null=True,
        blank=True,
        help_text=_('Number of pages')
    )
    
    # File Information
    file = models.FileField(
        upload_to='resources/%Y/%m/%d/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'txt', 'doc', 'docx'])],
        help_text=_('Resource file (PDF or document)')
    )
    file_size = models.BigIntegerField(
        help_text=_('File size in bytes')
    )
    
    # Metadata
    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='uploaded_resources',
        help_text=_('Teacher who uploaded')
    )
    author = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text=_('Original author/publisher')
    )
    version = models.CharField(
        max_length=50,
        default='1.0',
        help_text=_('Resource version')
    )
    
    # Status and Tracking
    is_approved = models.BooleanField(
        default=False,
        help_text=_('Whether resource is approved for viewing')
    )
    is_featured = models.BooleanField(
        default=False,
        help_text=_('Featured resource on dashboard')
    )
    download_count = models.IntegerField(
        default=0,
        help_text=_('Number of times downloaded')
    )
    view_count = models.IntegerField(
        default=0,
        help_text=_('Number of times viewed')
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_('When resource was published')
    )
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = _('Resource')
        verbose_name_plural = _('Resources')
        indexes = [
            models.Index(fields=['grade', 'subject']),
            models.Index(fields=['resource_type']),
            models.Index(fields=['is_approved']),
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return f"{self.title} - Grade {self.grade.grade_number} {self.subject.get_name_display()}"
    
    def save(self, *args, **kwargs):
        """Calculate file size on save."""
        if self.file:
            self.file_size = self.file.size
        super().save(*args, **kwargs)
    
    def get_file_extension(self):
        """Get file extension."""
        return os.path.splitext(self.file.name)[1][1:].lower()


class ResourceTag(models.Model):
    """
    Tags for better resource organization and search.
    """
    
    resource = models.ForeignKey(
        Resource,
        on_delete=models.CASCADE,
        related_name='tags'
    )
    tag = models.CharField(
        max_length=50,
        help_text=_('Tag name')
    )
    
    class Meta:
        unique_together = ('resource', 'tag')
        verbose_name = _('Resource Tag')
        verbose_name_plural = _('Resource Tags')
    
    def __str__(self):
        return f"{self.resource.title} - {self.tag}"


class ResourceDownload(models.Model):
    """
    Track resource downloads for analytics.
    """
    
    resource = models.ForeignKey(
        Resource,
        on_delete=models.CASCADE,
        related_name='downloads'
    )
    downloaded_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
        help_text=_('IP address of downloader (anonymous)')
    )
    user_agent = models.CharField(
        max_length=500,
        blank=True,
        help_text=_('User agent string')
    )
    
    class Meta:
        verbose_name = _('Resource Download')
        verbose_name_plural = _('Resource Downloads')
        ordering = ['-downloaded_at']
        indexes = [
            models.Index(fields=['resource', '-downloaded_at']),
        ]
    
    def __str__(self):
        return f"{self.resource.title} - {self.downloaded_at}"
