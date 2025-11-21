from rest_framework import serializers
from django.contrib.auth import get_user_model

# Get the custom User model dynamically
User = get_user_model()


# =====================================================================================
# USER SERIALIZER
# -------------------------------------------------------------------------------------
# This serializer is used by Djoser for:
#   - /auth/users/me/            → current logged-in user
#   - /auth/users/<id>/          → user detail (if allowed)
#
# It returns basic user information. Sensitive fields like password are excluded.
# =====================================================================================
class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for returning user information.
    Used in 'current user', 'user detail', etc.
    """

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "role",        # ← Added role field
            "is_active",
            "is_staff",
        ]

        # These fields should not be editable by clients
        read_only_fields = ["id", "is_active", "is_staff", "role"]



# =====================================================================================
# USER REGISTRATION SERIALIZER
# -------------------------------------------------------------------------------------
# This serializer handles user registration.
# Djoser will call this serializer automatically for:
#       POST /auth/users/
#
# It accepts:
#   - username
#   - email
#   - first_name
#   - last_name
#   - password
#   - re_password      → confirmation field, not stored in DB
#
# It validates that both passwords match before creating a user.
# =====================================================================================
class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer used for user registration.
    Adds a re_password field for confirming password.
    """

    # Extra field for password confirmation (not part of User model)
    re_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "first_name",
            "last_name",
            "password",
            "re_password",
        ]

        # Hide password in responses
        extra_kwargs = {
            "password": {"write_only": True},
        }

    def validate(self, attrs):
        """
        Ensure password and re_password match.
        """
        if attrs["password"] != attrs["re_password"]:
            raise serializers.ValidationError("Passwords do not match.")
        return attrs

    def create(self, validated_data):
        """
        Create a new user using Django's create_user() method.
        - Remove re_password since it's not in the model.
        - User model defaults (e.g., role="user") apply automatically.
        """
        validated_data.pop("re_password")

        # Use custom manager to handle password hashing & defaults
        user = User.objects.create_user(**validated_data)
        return user
