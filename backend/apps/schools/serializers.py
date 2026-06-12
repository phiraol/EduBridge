"""
Serializers for school management.
"""

from rest_framework import serializers
from .models import School, SchoolConfiguration


class SchoolSerializer(serializers.ModelSerializer):
    """Serializer for School model."""
    
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    deployment_type_display = serializers.CharField(source='get_deployment_type_display', read_only=True)
    resource_count = serializers.SerializerMethodField()
    
    class Meta:
        model = School
        fields = [
            'id', 'name', 'code', 'description', 'region', 'woreda', 'kebele', 'address',
            'phone', 'email', 'principal_name', 'principal_email', 'total_students',
            'total_teachers', 'computer_lab_count', 'computers_available', 'status',
            'status_display', 'deployment_type', 'deployment_type_display', 'is_online',
            'bandwidth_mbps', 'resource_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'status_display', 'deployment_type_display']
    
    def get_resource_count(self, obj):
        """Get resource count for this school."""
        from apps.resources.models import Resource
        # This assumes resources are associated with a school somehow
        return Resource.objects.filter(is_approved=True).count()


class SchoolConfigurationSerializer(serializers.ModelSerializer):
    """Serializer for SchoolConfiguration model."""
    
    school = SchoolSerializer(read_only=True)
    
    class Meta:
        model = SchoolConfiguration
        fields = [
            'school', 'enable_offline_mode', 'enable_discussions', 'enable_quizzes',
            'max_file_upload_size_mb', 'maintenance_window', 'language', 'logo_url',
            'primary_color', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']
