from django.db import models
from django.conf import settings

# Create your models here.
class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Post(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posts")
    caption = models.TextField(blank=True)
    data_created = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to="posts_images/") 
    
    tags = models.ManyToManyField(Tag, blank=True, related_name="posts")
    likes = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="liked_posts", blank=True)

    def get_likes_count(self):
        return self.likes.count()

    def add_tag(self, tag_name):
        tag, created = Tag.objects.get_or_create(name=tag_name)
        self.tags.add(tag)
        self.save()


