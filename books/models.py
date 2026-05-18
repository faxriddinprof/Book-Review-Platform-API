from django.db import models
from users.models import User
# Create your models here.


class BookCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name



class Book(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    categories = models.ManyToManyField(BookCategory, related_name='books')
    title = models.CharField(max_length=200)
    image = models.FileField(upload_to='book_images/', null=True, blank=True)
    description = models.TextField()
    published_date = models.DateField()
    rating = models.IntegerField()
    comment = models.TextField()
    view_count = models.IntegerField(default=0)

    def __str__(self):
        return self.title
