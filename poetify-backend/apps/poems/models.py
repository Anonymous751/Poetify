from django.db import models
from django.contrib.auth import get_user_model
from django.utils.text import slugify

User = get_user_model()

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Poem(models.Model):
    LANGUAGE_CHOICES = (
        ('EN', 'English'),
        ('HI', 'Hindi'),
        ('PN', 'Punjabi'),
    )

    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='poems')
    title = models.CharField(max_length=200)
    content = models.TextField()
    language = models.CharField(max_length=2, choices=LANGUAGE_CHOICES)
    tags = models.ManyToManyField(Tag, blank=True, related_name='poems')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='poems')
    is_published = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    likes_count = models.IntegerField(default=0)
    views_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title



class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    poem = models.ForeignKey(Poem, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'poem')


class Comment(models.Model):
    poem = models.ForeignKey(Poem, on_delete=models.CASCADE, related_name="comments")
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # NOT author
    content = models.TextField()  # NOT text
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user.username}"


class Collection(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='collections')
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class CollectionItem(models.Model):
    collection = models.ForeignKey(Collection, on_delete=models.CASCADE, related_name='items')
    poem = models.ForeignKey(Poem, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)