# -------------------- IMPORTS --------------------
# DefaultRouter automatically creates URL routes for ViewSets
from rest_framework.routers import DefaultRouter  

# Import your ProfileViewSet from views.py
from .views import ProfileViewSet  


# -------------------- ROUTER SETUP --------------------
# Create a router object that will generate the URLs for the ViewSet
router = DefaultRouter()

# Register the ViewSet with a URL prefix
"""
router.register(prefix, ViewSet, basename)

prefix    → The URL path segment (ex: /profiles/)
ViewSet   → The ViewSet class handling the logic
basename  → Used internally for naming URL routes
"""
router.register(r'profiles', ProfileViewSet, basename='profile')


# -------------------- URLPATTERNS --------------------
# router.urls generates:
#   - /profiles/              → list, create
#   - /profiles/<id>/         → retrieve, update, delete
#
# urlpatterns contains all automatically generated ViewSet routes.
urlpatterns = router.urls
