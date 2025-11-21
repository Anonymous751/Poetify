from django.db import models
from django.contrib.auth import get_user_model
from apps.poems.models import Poem 
from django.db.models import JSONField

User = get_user_model() 

# Create your models here.
class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=150)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    ref_poem = models.ForeignKey(Poem, on_delete=models.SET_NULL, null=True, blank=True)
    ref_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='sent_notifications')

class Report(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Reviewed', 'Reviewed'),
    )

    reported_by = models.ForeignKey(User, on_delete=models.CASCADE)
    poem = models.ForeignKey('poems.Poem', on_delete=models.CASCADE)
    reason = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')


# -------------------- ACTIVITY LOGS --------------------
class ActivityLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action_type = models.CharField(max_length=100)
    metadata = JSONField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)