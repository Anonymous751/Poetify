import os
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = "Create default admin user if not exists"

    def handle(self, *args, **kwargs):

        username = os.getenv("ADMIN_USER", "admin")
        password = os.getenv("ADMIN_PASS", "Admin@123")
        email = os.getenv("ADMIN_EMAIL", "admin@example.com")

        # If admin already exists, skip
        if User.objects.filter(username=username).exists():
            self.stdout.write(self.style.WARNING(
                f"Admin User'{username}' already exists."
            ))
            return

        # Create admin
        User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
        )

        self.stdout.write(self.style.SUCCESS(
            f"Admin '{username}' created successfully!"
        ))
