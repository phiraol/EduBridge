"""
URL configuration for schools app.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SchoolViewSet, SchoolConfigurationViewSet

router = DefaultRouter()
router.register(r'schools', SchoolViewSet, basename='school')
router.register(r'configurations', SchoolConfigurationViewSet, basename='configuration')

urlpatterns = [
    path('', include(router.urls)),
]
