"""
Views for school management.
"""

from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import School, SchoolConfiguration
from .serializers import SchoolSerializer, SchoolConfigurationSerializer


class SchoolViewSet(viewsets.ModelViewSet):
    """
    API endpoint for schools.
    Admins can manage schools.
    """
    
    queryset = School.objects.all()
    serializer_class = SchoolSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filterset_fields = ['status', 'region', 'deployment_type']
    search_fields = ['name', 'code', 'region']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']
    
    def get_permissions(self):
        """Allow anyone to view schools, only admins to edit."""
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]
    
    def get_queryset(self):
        """Filter based on user role."""
        if self.request.user.is_authenticated and self.request.user.role in ['admin', 'superuser']:
            return School.objects.all()
        # Non-admins only see active schools
        return School.objects.filter(status='active')
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def active_schools(self, request):
        """Get list of active schools."""
        schools = School.objects.filter(status='active')
        serializer = self.get_serializer(schools, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'], permission_classes=[permissions.AllowAny])
    def info(self, request, pk=None):
        """Get detailed school information."""
        school = self.get_object()
        serializer = self.get_serializer(school)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def activate(self, request, pk=None):
        """Activate a school (admin only)."""
        if request.user.role not in ['admin', 'superuser']:
            return Response({'error': 'Permission denied'}, status=403)
        
        school = self.get_object()
        school.status = 'active'
        school.save()
        serializer = self.get_serializer(school)
        return Response(serializer.data)


class SchoolConfigurationViewSet(viewsets.ModelViewSet):
    """
    API endpoint for school configurations.
    """
    
    queryset = SchoolConfiguration.objects.all()
    serializer_class = SchoolConfigurationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """Filter based on user role."""
        if self.request.user.role in ['admin', 'superuser']:
            return SchoolConfiguration.objects.all()
        # Teachers can only view their school's config
        if self.request.user.school_name:
            return SchoolConfiguration.objects.filter(school__name=self.request.user.school_name)
        return SchoolConfiguration.objects.none()
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def default(self, request):
        """Get default configuration."""
        try:
            config = SchoolConfiguration.objects.first()
            serializer = self.get_serializer(config)
            return Response(serializer.data)
        except SchoolConfiguration.DoesNotExist:
            return Response({'error': 'No configuration found'}, status=404)
