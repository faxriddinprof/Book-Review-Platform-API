from django.db import models

# Create your models here.


class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    image = models.FileField(upload_to='profile_images/', null=True, blank=True)


    def __str__(self):
        return self.username