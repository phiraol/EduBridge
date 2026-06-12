"""
URL configuration for users app.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    CustomTokenObtainPairView, TeacherRegistrationView, TeacherProfileViewSet,
    CurrentUserView, AdminProfileViewSet
)

router = DefaultRouter()
router.register(r'teachers', TeacherRegistrationView, basename='teacher')
router.register(r'profiles', TeacherProfileViewSet, basename='profile')
router.register(r'admin-profiles', AdminProfileViewSet, basename='admin-profile')

urlpatterns = [
    # JWT Authentication
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Current User
    path('me/', CurrentUserView.as_view({'get': 'me'}), name='current-user'),
    path('me/update/', CurrentUserView.as_view({'put': 'update_profile', 'patch': 'update_profile'}), name='update-profile'),
    path('me/change-password/', CurrentUserView.as_view({'post': 'change_password'}), name='change-password'),
    path('logout/', CurrentUserView.as_view({'post': 'logout'}), name='logout'),
    
    # Routers
    path('', include(router.urls)),
]
