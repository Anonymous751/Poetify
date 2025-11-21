
from django.contrib import admin
from django.urls import include, path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/", include("apps.poems.urls")), # Poems
    path('api/', include('apps.users.urls')),        # Users & Profiles
    path('api/', include('apps.follows.urls')),    # Follows
    path('api/', include('apps.authentication.urls')),    # Authentication
    
    # Djoser Authentication
    path('auth/', include('djoser.urls')),                  # register, reset password, etc.
    path('auth/', include('djoser.urls.jwt')),              # login, refresh jwt
]



