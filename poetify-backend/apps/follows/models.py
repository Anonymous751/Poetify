from django.db import models
from django.contrib.auth import get_user_model
# Create your models here.

User = get_user_model()   # ← IMPORTANT

# -------------------- FOLLOWING SYSTEM --------------------
class Follow(models.Model):
    follower = models.ForeignKey(User, on_delete=models.CASCADE, related_name='following')
    following = models.ForeignKey(User, on_delete=models.CASCADE, related_name='followers')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('follower', 'following')
