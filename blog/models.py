
from django.db import models
from django.contrib.auth.models import User

CATEGORY_CHOICES = [
    ('Health', 'Health'),
    ('Lifestyle', 'Lifestyle'),
    ('Experience', 'Real Life Experience'),
    ('Commentary', 'Commentary'),
]

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='Health')
    body = models.TextField()
    image = models.ImageField(upload_to='posts/', blank=True, null=True)
    video = models.FileField(upload_to='post_videos/', blank=True, null=True, help_text="Upload a short exercise or diet video")
    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=True)
    def __str__(self):
        return self.title

class Advert(models.Model):
    client_name = models.CharField(max_length=100)
    banner = models.ImageField(upload_to='adverts/')
    link = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    expires = models.DateField()
    def __str__(self):
        return self.client_name
