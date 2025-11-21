from django.db import models
from django.contrib.auth import get_user_model

# Get the currently active User model (default or custom)
User = get_user_model()


class Profile(models.Model):
    # One-to-one relation: every user has exactly one profile
    # CASCADE → if user is deleted, profile is deleted
    # related_name='profile' → you can access profile using user.profile
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')

    # A short bio/about section for the user
    bio = models.TextField(blank=True, null=True)

    # Avatar/profile picture for the user
    # upload_to='avatars/' → saved inside MEDIA_ROOT/avatars/
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    # Optional location field (city, country, etc.)
    location = models.CharField(max_length=100, blank=True, null=True)

    # User’s website or external link (optional)
    website = models.URLField(blank=True, null=True)

    # Mark if the user is a "verified poet" (you can use for badges)
    is_verified_poet = models.BooleanField(default=False)

    # Auto-set when profile is created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # When printed, show the username of the related user
        return self.user.username
