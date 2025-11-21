from django.contrib import admin
from .models import Profile

# Registering the Profile model in Django Admin
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    """
    Custom admin settings for the Profile model.
    This allows you to manage user profiles in the admin dashboard.
    """

    # Columns displayed in the Profile list page
    list_display = (
        "id",
        "user",               # Shows username (because __str__ returns username)
        "bio",
        "location",
        "is_verified_poet",
        "created_at",
    )

    # Fields that appear when editing a profile
    # You can rearrange these as needed
    fields = (
        "user",
        "bio",
        "avatar",
        "location",
        "website",
        "is_verified_poet",
        "created_at",
    )

    # created_at is auto_now_add → not editable → must be read-only
    readonly_fields = ("created_at",)

    # Add search option in admin
    search_fields = ("user__username", "location")

    # Ordering of the list
    ordering = ("id",)
