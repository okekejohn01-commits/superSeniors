from django.db import models
from django.contrib.auth.models import User

class PremiumProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_premium = models.BooleanField(default=False)
    paid_on = models.DateTimeField(null=True, blank=True)
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.user.username} - Premium: {self.is_premium}"

class PremiumVideo(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    video_url = models.URLField(help_text="Paste YouTube link here")
    category = models.CharField(max_length=50, choices=[
        ('herbal', 'Herbal Mix Brews'),
        ('exercise', 'Exercise Tips'),
        ('diet', 'Diet & Wellness'),
    ], default='herbal')

    thumbnail = models.ImageField(upload_to='premium_thumbs/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Consultation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    replied = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=[('pending','Pending'), ('answered','Answered')], default='pending')
    admin_reply = models.TextField(blank=True)
    replied_on = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Consultation from {self.user.username}"