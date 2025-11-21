from .models import Profile
from rest_framework import serializers
from apps.authentication.serializers import UserSerializer

class ProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for Profile model.
    Used to view or update profile information.
    """

    # Show user information inside profile
    user = UserSerializer(read_only=True)

    class Meta:
        model = Profile
        fields = [
            "user",
            "bio",
            "avatar",
            "location",
            "website",
            "is_verified_poet",
            "created_at",
        ]
        read_only_fields = ["is_verified_poet", "created_at"]