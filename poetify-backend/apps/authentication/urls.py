from django.urls import path
from .views import RegisterView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # Register a new user
    path('register/', RegisterView.as_view(), name='register'),

    # Login (obtain access and refresh tokens)
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    # Refresh access token
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
