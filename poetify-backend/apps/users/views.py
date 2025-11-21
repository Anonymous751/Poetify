from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Profile
from .serializers import ProfileSerializer
from rest_framework import serializers

from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Profile
from .serializers import ProfileSerializer

class ProfileViewSet(viewsets.ModelViewSet):
    """
    Profile API:
    - GET /profiles/           → list all profiles (read-only for anonymous)
    - GET /profiles/<id>/      → retrieve a profile (read-only)
    - GET /profiles/me/        → get current user's profile
    - POST /profiles/          → create or update current user's profile (logged-in only)
    - PATCH /profiles/me/      → update current user's profile
    - DELETE /profiles/me/     → delete current user's profile
    """

    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        """
        Automatically sets the logged-in user when creating a profile.
        If a profile exists for the user, updates the existing one.
        """
        user = self.request.user
        profile, created = Profile.objects.get_or_create(user=user)

        if not created:
            serializer.instance = profile

        # Exclude is_verified_poet from user modification
        data = serializer.validated_data.copy()
        data.pop('is_verified_poet', None)
        serializer.save(user=user, **data)

    @action(detail=False, methods=['get', 'patch', 'delete'], permission_classes=[permissions.IsAuthenticated])
    def me(self, request):
        """
        GET /profiles/me/     → return current user's profile
        PATCH /profiles/me/   → update current user's profile
        DELETE /profiles/me/  → delete current user's profile
        """
        profile, _ = Profile.objects.get_or_create(user=request.user)

        if request.method == 'GET':
            serializer = self.get_serializer(profile)
            return Response(serializer.data)

        if request.method == 'PATCH':
            # Copy request data and remove is_verified_poet to prevent changes
            data = request.data.copy()
            data.pop('is_verified_poet', None)

            serializer = self.get_serializer(profile, data=data, partial=True)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data)

        if request.method == 'DELETE':
            profile.delete()
            return Response({"detail": "Profile deleted"}, status=204)

