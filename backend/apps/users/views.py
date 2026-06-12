"""
Views for user authentication and management.
"""

from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import get_user_model
from django.utils import timezone
from .models import TeacherProfile, AdminProfile
from .serializers import (
    UserSerializer, TeacherProfileSerializer, AdminProfileSerializer,
    TeacherRegistrationSerializer, CustomTokenObtainPairSerializer,
    PasswordChangeSerializer, UserUpdateSerializer
)

User = get_user_model()


class CustomTokenObtainPairView(TokenObtainPairView):
    """
    Custom token obtain view with additional user information.
    """
    serializer_class = CustomTokenObtainPairSerializer


class TeacherRegistrationView(viewsets.ModelViewSet):
    """
    Handle teacher registration and profile management.
    """
    
    queryset = User.objects.filter(role='teacher')
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return TeacherRegistrationSerializer
        return UserSerializer
    
    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def register(self, request):
        """Register a new teacher."""
        serializer = TeacherRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {'message': 'Registration successful. Please login.'},
            status=status.HTTP_201_CREATED
        )


class TeacherProfileViewSet(viewsets.ModelViewSet):
    """
    Handle teacher profile viewing and updating.
    """
    
    queryset = TeacherProfile.objects.all()
    serializer_class = TeacherProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Filter by current user if not admin."""
        if self.request.user.role == 'admin':
            return TeacherProfile.objects.all()
        return TeacherProfile.objects.filter(user=self.request.user)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def my_profile(self, request):
        """Get current teacher's profile."""
        try:
            profile = request.user.teacher_profile
            serializer = self.get_serializer(profile)
            return Response(serializer.data)
        except TeacherProfile.DoesNotExist:
            return Response(
                {'error': 'Teacher profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class CurrentUserView(viewsets.ViewSet):
    """
    Get current authenticated user information.
    """
    
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def me(self, request):
        """Get current user information."""
        serializer = UserSerializer(request.user)
        return Response(serializer.data)
    
    @action(detail=False, methods=['put', 'patch'], permission_classes=[permissions.IsAuthenticated])
    def update_profile(self, request):
        """Update current user profile."""
        serializer = UserUpdateSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def change_password(self, request):
        """Change current user password."""
        serializer = PasswordChangeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = request.user
        if not user.check_password(serializer.validated_data['old_password']):
            return Response(
                {'old_password': 'Incorrect password.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user.set_password(serializer.validated_data['new_password'])
        user.save()
        
        return Response({'message': 'Password changed successfully.'})
    
    @action(detail=False, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def logout(self, request):
        """Logout current user."""
        # Update last login time
        request.user.last_login_at = timezone.now()
        request.user.save()
        return Response({'message': 'Logout successful.'})


class AdminProfileViewSet(viewsets.ModelViewSet):
    """
    Handle admin profile management.
    """
    
    queryset = AdminProfile.objects.all()
    serializer_class = AdminProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Only admins can view admin profiles."""
        if self.request.user.role not in ['admin', 'superuser']:
            return AdminProfile.objects.none()
        return AdminProfile.objects.all()
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def my_profile(self, request):
        """Get current admin's profile."""
        if request.user.role not in ['admin', 'superuser']:
            return Response(
                {'error': 'Not authorized'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        try:
            profile = request.user.admin_profile
            serializer = self.get_serializer(profile)
            return Response(serializer.data)
        except AdminProfile.DoesNotExist:
            return Response(
                {'error': 'Admin profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )
