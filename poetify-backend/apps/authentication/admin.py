from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


# Registering the custom User model inside Django Admin
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Custom admin configuration for our Custom User model.
    Extends Django's BaseUserAdmin so that password hashing,
    permissions, and built-in admin features continue working properly.
    """

    # -----------------------------
    # Columns displayed in admin list page
    # -----------------------------
    list_display = (
        "id",
        "username",
        "email",
        "is_staff",
        "is_active",
        "created_at",    # Read-only but safe to display in list
    )

    # -----------------------------
    # Make non-editable fields visible (readonly)
    # created_at = auto_now_add → cannot be edited
    # -----------------------------
    readonly_fields = ("created_at",)

    # -----------------------------
    # Fields shown in the User edit page
    # Grouped in sections (fieldsets)
    # -----------------------------
    fieldsets = (
        # Main identity fields
        (None, {
            "fields": ("username", "email", "password")
        }),

        # Optional personal details
        ("Personal Info", {
            "fields": ("first_name", "last_name")
        }),

        # Permissions and access control
        ("Permissions", {
            "fields": ("is_active", "is_staff", "is_superuser")
        }),

        # Read-only system created date
        ("Important Dates", {
            "fields": ("created_at",)   # Works because it's in readonly_fields
        }),
    )

    # -----------------------------
    # Fields shown when creating a NEW user in admin
    # Django uses password1/password2 for hashing
    # -----------------------------
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("username", "email", "password1", "password2"),
        }),
    )

    # Enable search by these fields
    search_fields = ("username", "email")

    # Default ordering of user list
    ordering = ("id",)

