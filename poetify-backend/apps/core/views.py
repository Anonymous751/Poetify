# -------------------- IMPORTS --------------------
from django.shortcuts import render  # Optional: used if you need to render HTML templates
from rest_framework import viewsets, permissions, status  # DRF classes for building APIs
from .models import Notification, Report, ActivityLog  # Import your database models
from .serializers import NotificationSerializer, ReportSerializer, ActivityLogSerializer  # Import serializers to convert models to JSON


# -------------------- NOTIFICATION VIEWSET --------------------
class NotificationViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoints for Notifications.
    - Only READ operations are allowed (no create, update, delete).
    - Users can only see their own notifications.
    """
    queryset = Notification.objects.all().order_by('-created_at')  # Fetch all notifications, newest first
    serializer_class = NotificationSerializer  # Serializer defines how model data is converted to JSON
    permission_classes = [permissions.IsAuthenticated]  # Only logged-in users can access

    def get_queryset(self):
        """
        Override the default queryset to return only notifications
        belonging to the logged-in user.
        """
        return self.queryset.filter(user=self.request.user)  # Filter by current user


# -------------------- REPORT VIEWSET --------------------
class ReportViewSet(viewsets.ModelViewSet):
    """
    API endpoints for Reports.
    - Full CRUD is allowed: Create, Retrieve, Update, Delete.
    - Only authenticated users can access.
    """
    queryset = Report.objects.all().order_by('-created_at')  # All reports, newest first
    serializer_class = ReportSerializer
    permission_classes = [permissions.IsAuthenticated]  # Only logged-in users can access

    # No get_queryset override here, all reports are visible to authenticated users
    # You could filter by user if needed (e.g., return only reports created by the user)


# -------------------- ACTIVITY LOG VIEWSET --------------------
class ActivityLogViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoints for Activity Logs.
    - Only READ operations are allowed.
    - Users can only see their own activity logs.
    """
    queryset = ActivityLog.objects.all().order_by('-created_at')  # Fetch all activity logs, newest first
    serializer_class = ActivityLogSerializer
    permission_classes = [permissions.IsAuthenticated]  # Only logged-in users can access

    def get_queryset(self):
        """
        Filter the queryset to return only logs for the current user.
        """
        return self.queryset.filter(user=self.request.user)
