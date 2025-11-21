from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.contrib.auth.base_user import BaseUserManager

# ---------------------------
# Custom User Manager
# ---------------------------
class UserManager(BaseUserManager):

    def create_user(self, username, email, password=None, **extra_fields):
        """
        Create and save a regular user.
        By default, new users are inactive until email activation.
        """
        if not username:
            raise ValueError("Username is required")
        if not email:
            raise ValueError("Email is required")

        # Normalize email
        email = self.normalize_email(email)

        # Create user instance
        user = self.model(username=username, email=email, **extra_fields)

        # Set hashed password
        user.set_password(password)

        # Save to DB
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email, password=None, **extra_fields):
        """
        Create and save a superuser.
        Superusers are active by default (can login immediately).
        """
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)  # Active immediately

        return self.create_user(username, email, password, **extra_fields)


# ---------------------------
# Custom User Model
# ---------------------------
class User(AbstractBaseUser, PermissionsMixin):
    """
    Custom User model for Poetify.
    Handles username, email, name, permissions, and activation.
    """
    
    ROLE_CHOICES = [
        ("user", "User"),
        ("admin", "Admin"),
        ("moderator", "Moderator"),
    ]

    # ---------- Basic fields ----------
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)
    
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="user"
    )

    # ---------- Permissions ----------
    is_active = models.BooleanField(default=False)  # New users inactive until activation
    is_staff = models.BooleanField(default=False)

    # ---------- Timestamps ----------
    created_at = models.DateTimeField(auto_now_add=True)

    # ---------- Manager ----------
    objects = UserManager()

    # Field used for login
    USERNAME_FIELD = "username"

    # Required when creating superuser via CLI
    REQUIRED_FIELDS = ["email"]

    def __str__(self):
        return self.username
