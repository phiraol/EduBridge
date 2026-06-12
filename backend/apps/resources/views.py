"""
Views for educational resources management.
"""

from rest_framework import viewsets, status, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.utils import timezone
from django.db.models import Q, Count, Sum
from django_filters.rest_framework import DjangoFilterBackend
from .models import Grade, Subject, Resource, ResourceTag, ResourceDownload
from .serializers import (
    GradeSerializer, SubjectSerializer, ResourceListSerializer,
    ResourceDetailSerializer, ResourceUploadSerializer, ResourceUpdateSerializer,
    ResourceStatisticsSerializer, ResourceTagSerializer
)


class GradeViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for grades.
    Students can view all grades without authentication.
    """
    
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None
    
    def get_queryset(self):
        """Get grades with resource count."""
        return Grade.objects.annotate(
            resource_count=Count('resources', filter=Q(resources__is_approved=True))
        )


class SubjectViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for subjects.
    Students can view all subjects without authentication.
    """
    
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None
    
    def get_queryset(self):
        """Get subjects with resource count."""
        return Subject.objects.annotate(
            resource_count=Count('resources', filter=Q(resources__is_approved=True))
        )


class ResourceViewSet(viewsets.ModelViewSet):
    """
    API endpoint for resources.
    
    Students (no auth): Can list, retrieve, and search resources
    Teachers (auth): Can upload, edit, delete their own resources
    Admins (auth): Can manage all resources
    """
    
    queryset = Resource.objects.filter(is_approved=True)
    parser_classes = (MultiPartParser, FormParser)
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['grade', 'subject', 'resource_type', 'language']
    search_fields = ['title', 'description', 'author']
    ordering_fields = ['created_at', 'view_count', 'download_count']
    ordering = ['-created_at']
    permission_classes = [permissions.AllowAny]
    
    def get_serializer_class(self):
        """Use different serializers based on action."""
        if self.action == 'retrieve':
            return ResourceDetailSerializer
        elif self.action == 'create':
            return ResourceUploadSerializer
        elif self.action in ['update', 'partial_update']:
            return ResourceUpdateSerializer
        return ResourceListSerializer
    
    def get_queryset(self):
        """Filter based on user role."""
        if self.request.user.is_authenticated:
            if self.request.user.role in ['admin', 'superuser']:
                # Admins see all resources
                return Resource.objects.all()
            elif self.request.user.role == 'teacher':
                # Teachers see approved resources + their own
                return Resource.objects.filter(
                    Q(is_approved=True) | Q(uploaded_by=self.request.user)
                )
        # Anonymous students see only approved resources
        return Resource.objects.filter(is_approved=True)
    
    def perform_create(self, serializer):
        """Create resource with current user."""
        if not self.request.user.is_authenticated:
            raise permissions.PermissionDenied('Authentication required to upload resources.')
        
        if not self.request.user.has_perm_upload():
            raise permissions.PermissionDenied('Only teachers and admins can upload resources.')
        
        resource = serializer.save()
        
        # Update teacher profile
        if hasattr(self.request.user, 'teacher_profile'):
            self.request.user.teacher_profile.total_uploads += 1
            self.request.user.teacher_profile.save()
    
    def perform_update(self, serializer):
        """Update resource permissions."""
        resource = self.get_object()
        
        if not self.request.user.is_authenticated:
            raise permissions.PermissionDenied('Authentication required.')
        
        if resource.uploaded_by != self.request.user and self.request.user.role not in ['admin', 'superuser']:
            raise permissions.PermissionDenied('You can only edit your own resources.')
        
        serializer.save()
    
    def perform_destroy(self, instance):
        """Delete resource permissions."""
        if not self.request.user.is_authenticated:
            raise permissions.PermissionDenied('Authentication required.')
        
        if instance.uploaded_by != self.request.user and self.request.user.role not in ['admin', 'superuser']:
            raise permissions.PermissionDenied('You can only delete your own resources.')
        
        instance.delete()
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.AllowAny])
    def download(self, request, pk=None):
        """Record resource download."""
        resource = self.get_object()
        
        # Record download
        ResourceDownload.objects.create(
            resource=resource,
            ip_address=self.get_client_ip(request),
            user_agent=request.META.get('HTTP_USER_AGENT', '')
        )
        
        # Increment counter
        resource.download_count += 1
        resource.save()
        
        return Response({
            'status': 'download recorded',
            'resource_id': resource.id,
            'download_count': resource.download_count
        })
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.AllowAny])
    def view(self, request, pk=None):
        """Record resource view."""
        resource = self.get_object()
        resource.view_count += 1
        resource.save()
        return Response({
            'status': 'view recorded',
            'view_count': resource.view_count
        })
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def featured(self, request):
        """Get featured resources."""
        featured = self.get_queryset().filter(is_featured=True)[:10]
        serializer = ResourceListSerializer(featured, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def recent(self, request):
        """Get recently uploaded resources."""
        recent = self.get_queryset()[:20]
        serializer = ResourceListSerializer(recent, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def popular(self, request):
        """Get most popular resources by download count."""
        popular = self.get_queryset().order_by('-download_count')[:10]
        serializer = ResourceListSerializer(popular, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.AllowAny])
    def statistics(self, request):
        """Get resource statistics."""
        resources = self.get_queryset()
        
        stats = {
            'total_resources': resources.count(),
            'total_downloads': resources.aggregate(Sum('download_count'))['download_count__sum'] or 0,
            'total_views': resources.aggregate(Sum('view_count'))['view_count__sum'] or 0,
            'resources_by_grade': dict(
                resources.values('grade__grade_number').annotate(
                    count=Count('id')
                ).values_list('grade__grade_number', 'count')
            ),
            'resources_by_subject': dict(
                resources.values('subject__name').annotate(
                    count=Count('id')
                ).values_list('subject__name', 'count')
            ),
            'resources_by_type': dict(
                resources.values('resource_type').annotate(
                    count=Count('id')
                ).values_list('resource_type', 'count')
            ),
            'most_downloaded': ResourceListSerializer(
                resources.order_by('-download_count')[:5],
                many=True
            ).data,
            'recent_uploads': ResourceListSerializer(
                resources.order_by('-created_at')[:5],
                many=True
            ).data,
        }
        
        return Response(stats)
    
    @staticmethod
    def get_client_ip(request):
        """Get client IP address from request."""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip


class ResourceTagViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for resource tags.
    """
    
    queryset = ResourceTag.objects.all()
    serializer_class = ResourceTagSerializer
    permission_classes = [permissions.AllowAny]
    
    @action(detail=False, methods=['get'])
    def unique_tags(self, request):
        """Get all unique tags."""
        tags = ResourceTag.objects.values_list('tag', flat=True).distinct()
        return Response({'tags': list(tags)})


class TeacherResourcesViewSet(viewsets.ModelViewSet):
    """
    API endpoint for teacher's own resources.
    """
    
    serializer_class = ResourceListSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['grade', 'subject', 'resource_type']
    search_fields = ['title', 'description']
    
    def get_queryset(self):
        """Get current teacher's resources."""
        if self.request.user.role == 'teacher':
            return Resource.objects.filter(uploaded_by=self.request.user)
        elif self.request.user.role in ['admin', 'superuser']:
            return Resource.objects.all()
        return Resource.objects.none()
    
    def perform_create(self, serializer):
        """Create resource for current teacher."""
        if self.request.user.role not in ['teacher', 'admin', 'superuser']:
            raise permissions.PermissionDenied('Only teachers can upload.')
        serializer.save(uploaded_by=self.request.user)
