"""
URL configuration for resources app.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    GradeViewSet, SubjectViewSet, ResourceViewSet, ResourceTagViewSet,
    TeacherResourcesViewSet
)

router = DefaultRouter()
router.register(r'grades', GradeViewSet, basename='grade')
router.register(r'subjects', SubjectViewSet, basename='subject')
router.register(r'resources', ResourceViewSet, basename='resource')
router.register(r'tags', ResourceTagViewSet, basename='tag')
router.register(r'my-resources', TeacherResourcesViewSet, basename='my-resource')

urlpatterns = [
    path('', include(router.urls)),
]
