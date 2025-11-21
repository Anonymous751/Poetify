from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NotificationViewSet, ReportViewSet, ActivityLogViewSet

# -------------------- DRF ROUTER --------------------
router = DefaultRouter()

# -------------------- Notification endpoints --------------------
router.register(
    r'notifications',           # URL prefix: /notifications/
    NotificationViewSet,        # ViewSet class
    basename='notification'     # base name for reverse URL lookups
)
# Endpoints generated:
# GET    /notifications/       → list all notifications for the logged-in user
# GET    /notifications/{id}/  → retrieve a single notification
# (Read-only because ReadOnlyModelViewSet)

# -------------------- Report endpoints --------------------
router.register(
    r'reports',
    ReportViewSet,
    basename='report'
)
# Endpoints generated:
# GET    /reports/            → list all reports
# POST   /reports/            → create a new report
# GET    /reports/{id}/       → retrieve a single report
# PUT    /reports/{id}/       → update a report
# PATCH  /reports/{id}/       → partial update
# DELETE /reports/{id}/       → delete a report

# -------------------- Activity Log endpoints --------------------
router.register(
    r'activity-logs',
    ActivityLogViewSet,
    basename='activitylog'
)
# Endpoints generated:
# GET    /activity-logs/       → list all activity logs for the logged-in user
# GET    /activity-logs/{id}/  → retrieve a single activity log
# (Read-only because ReadOnlyModelViewSet)

# -------------------- URL PATTERNS --------------------
urlpatterns = [
    path('', include(router.urls)),  # Include all router-generated endpoints
]
