"""
Serializers for educational resources.
"""

from rest_framework import serializers
from .models import Grade, Subject, Resource, ResourceTag, ResourceDownload


class GradeSerializer(serializers.ModelSerializer):
    """
    Serializer for grades.
    """
    
    grade_display = serializers.CharField(source='get_grade_number_display', read_only=True)
    resource_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Grade
        fields = ['id', 'grade_number', 'grade_display', 'description', 'resource_count']
        read_only_fields = ['grade_display']
    
    def get_resource_count(self, obj):
        return obj.resources.filter(is_approved=True).count()


class SubjectSerializer(serializers.ModelSerializer):
    """
    Serializer for subjects.
    """
    
    subject_display = serializers.CharField(source='get_name_display', read_only=True)
    resource_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Subject
        fields = ['id', 'name', 'subject_display', 'description', 'icon', 'resource_count']
        read_only_fields = ['subject_display']
    
    def get_resource_count(self, obj):
        return obj.resources.filter(is_approved=True).count()


class ResourceTagSerializer(serializers.ModelSerializer):
    """
    Serializer for resource tags.
    """
    
    class Meta:
        model = ResourceTag
        fields = ['id', 'tag']


class ResourceDownloadSerializer(serializers.ModelSerializer):
    """
    Serializer for resource downloads (analytics).
    """
    
    class Meta:
        model = ResourceDownload
        fields = ['id', 'downloaded_at']
        read_only_fields = ['downloaded_at']


class ResourceListSerializer(serializers.ModelSerializer):
    """
    Serializer for resource listing (simplified).
    """
    
    grade_display = serializers.CharField(source='grade.get_grade_number_display', read_only=True)
    subject_display = serializers.CharField(source='subject.get_name_display', read_only=True)
    resource_type_display = serializers.CharField(source='get_resource_type_display', read_only=True)
    teacher_name = serializers.CharField(source='uploaded_by.get_full_name', read_only=True)
    
    class Meta:
        model = Resource
        fields = [
            'id', 'title', 'grade', 'grade_display', 'subject', 'subject_display',
            'resource_type', 'resource_type_display', 'pages', 'teacher_name',
            'view_count', 'download_count', 'is_featured', 'created_at'
        ]
        read_only_fields = [
            'id', 'view_count', 'download_count', 'created_at',
            'grade_display', 'subject_display', 'resource_type_display', 'teacher_name'
        ]


class ResourceDetailSerializer(serializers.ModelSerializer):
    """
    Serializer for detailed resource information.
    """
    
    grade_display = serializers.CharField(source='grade.get_grade_number_display', read_only=True)
    subject_display = serializers.CharField(source='subject.get_name_display', read_only=True)
    resource_type_display = serializers.CharField(source='get_resource_type_display', read_only=True)
    language_display = serializers.CharField(source='get_language_display', read_only=True)
    teacher_name = serializers.CharField(source='uploaded_by.get_full_name', read_only=True)
    teacher_email = serializers.CharField(source='uploaded_by.email', read_only=True)
    tags = ResourceTagSerializer(many=True, read_only=True)
    download_count_recent = serializers.SerializerMethodField()
    
    class Meta:
        model = Resource
        fields = [
            'id', 'title', 'description', 'grade', 'grade_display', 'subject', 'subject_display',
            'resource_type', 'resource_type_display', 'language', 'language_display', 'pages',
            'file', 'file_size', 'uploaded_by', 'teacher_name', 'teacher_email', 'author',
            'version', 'is_approved', 'is_featured', 'view_count', 'download_count',
            'download_count_recent', 'tags', 'created_at', 'updated_at', 'published_at'
        ]
        read_only_fields = [
            'id', 'file_size', 'view_count', 'download_count', 'created_at', 'updated_at',
            'grade_display', 'subject_display', 'resource_type_display', 'language_display',
            'teacher_name', 'teacher_email'
        ]
    
    def get_download_count_recent(self, obj):
        """Get download count in last 30 days."""
        from django.utils import timezone
        from datetime import timedelta
        
        thirty_days_ago = timezone.now() - timedelta(days=30)
        return obj.downloads.filter(downloaded_at__gte=thirty_days_ago).count()


class ResourceUploadSerializer(serializers.ModelSerializer):
    """
    Serializer for uploading new resources (teachers only).
    """
    
    tags = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        help_text='List of tags for resource'
    )
    
    class Meta:
        model = Resource
        fields = [
            'title', 'description', 'grade', 'subject', 'resource_type',
            'language', 'file', 'author', 'pages', 'tags'
        ]
    
    def validate_file(self, value):
        """Validate file size and type."""
        from django.core.exceptions import ValidationError
        
        max_size = 104857600  # 100MB
        if value.size > max_size:
            raise serializers.ValidationError('File size exceeds maximum allowed size (100MB).')
        
        allowed_extensions = ['pdf', 'txt', 'doc', 'docx', 'xls', 'xlsx', 'ppt', 'pptx']
        file_ext = value.name.split('.')[-1].lower()
        if file_ext not in allowed_extensions:
            raise serializers.ValidationError(
                f'File type .{file_ext} is not allowed. Allowed types: {", ".join(allowed_extensions)}'
            )
        
        return value
    
    def create(self, validated_data):
        """Create resource and associated tags."""
        tags_data = validated_data.pop('tags', [])
        
        resource = Resource.objects.create(
            uploaded_by=self.context['request'].user,
            **validated_data
        )
        
        # Create tags
        for tag in tags_data:
            ResourceTag.objects.create(resource=resource, tag=tag.strip())
        
        return resource


class ResourceUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating resources (teachers only).
    """
    
    tags = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        help_text='List of tags for resource'
    )
    
    class Meta:
        model = Resource
        fields = [
            'title', 'description', 'grade', 'subject', 'resource_type',
            'language', 'author', 'pages', 'tags'
        ]
    
    def update(self, instance, validated_data):
        """Update resource and tags."""
        tags_data = validated_data.pop('tags', None)
        
        # Update fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        # Update tags if provided
        if tags_data is not None:
            instance.tags.all().delete()
            for tag in tags_data:
                ResourceTag.objects.create(resource=instance, tag=tag.strip())
        
        return instance


class ResourceStatisticsSerializer(serializers.Serializer):
    """
    Serializer for resource statistics.
    """
    
    total_resources = serializers.IntegerField()
    total_downloads = serializers.IntegerField()
    total_views = serializers.IntegerField()
    resources_by_grade = serializers.DictField()
    resources_by_subject = serializers.DictField()
    resources_by_type = serializers.DictField()
    most_downloaded = ResourceListSerializer(many=True)
    recent_uploads = ResourceListSerializer(many=True)
