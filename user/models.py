from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=255, blank=False)
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to="avatar/", default="default.jpg", blank=True)
    is_verified = models.BooleanField(default=False)
    verification_token = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.username
    
    def like_post(self):
        pass