from django.db import models
from users.models import User
# Create your models here.


class Book(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    published_date = models.DateField()
    rating = models.IntegerField()
    comment = models.TextField()

    def __str__(self):
        return self.title
