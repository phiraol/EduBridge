"""
Serializers for user authentication and management.
"""

from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import TeacherProfile, AdminProfile

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for user basic information.
    """
    
    full_name = serializers.SerializerMethodField()
    role_display = serializers.CharField(source='get_role_display', read_only=True)
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'full_name', 'role', 'role_display',
            'phone', 'school_name', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_full_name(self, obj):
        return obj.get_full_name()


class TeacherProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for teacher profile information.
    """
    
    user = UserSerializer(read_only=True)
    resource_count = serializers.SerializerMethodField()
    
    class Meta:
        model = TeacherProfile
        fields = [
            'user', 'bio', 'qualification', 'experience_years',
            'verification_status', 'total_uploads', 'resource_count',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'total_uploads']
    
    def get_resource_count(self, obj):
        return obj.user.uploaded_resources.count()


class AdminProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for admin profile information.
    """
    
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = AdminProfile
        fields = ['user', 'department', 'permissions', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class TeacherRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer for teacher registration.
    """
    
    password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
        min_length=8
    )
    password2 = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )
    
    class Meta:
        model = User
        fields = [
            'first_name', 'last_name', 'email', 'username',
            'password', 'password2', 'phone', 'school_name'
        ]
    
    def validate(self, data):
        """Validate password match."""
        if data.get('password') != data.get('password2'):
            raise serializers.ValidationError({'password': 'Passwords do not match.'})
        return data
    
    def validate_email(self, value):
        """Validate email uniqueness."""
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError('This email is already registered.')
        return value
    
    def validate_username(self, value):
        """Validate username uniqueness."""
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError('This username is already taken.')
        return value
    
    def create(self, validated_data):
        """Create new teacher user."""
        validated_data.pop('password2')
        password = validated_data.pop('password')
        
        user = User.objects.create_user(
            role='teacher',
            **validated_data
        )
        user.set_password(password)
        user.save()
        
        # Create teacher profile
        TeacherProfile.objects.create(user=user)
        
        return user


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Custom JWT token serializer with additional user information.
    """
    
    def validate(self, attrs):
        """Add user info to token."""
        data = super().validate(attrs)
        user = self.user
        
        data['user'] = {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'full_name': user.get_full_name(),
            'role': user.role,
            'school_name': user.school_name,
        }
        
        return data


class PasswordChangeSerializer(serializers.Serializer):
    """
    Serializer for changing password.
    """
    
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, min_length=8)
    new_password2 = serializers.CharField(write_only=True, min_length=8)
    
    def validate(self, data):
        if data['new_password'] != data['new_password2']:
            raise serializers.ValidationError({'new_password': 'Passwords do not match.'})
        return data


class UserUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating user information.
    """
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'phone', 'school_name']
