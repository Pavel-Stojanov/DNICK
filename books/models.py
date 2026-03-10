from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Genre(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True,null=True)
    is_popular = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Author(models.Model):
    EXPERIENCE = [
        ('BEGINNER','Почетник'),
        ('PROFESSIONAL','Професионалец'),
        ('ESTABLISHED','Етаблиран автор'),
    ]
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    biography = models.TextField
    experience_level = models.CharField(max_length=20,choices=EXPERIENCE)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author,on_delete=models.CASCADE,related_name='books')
    summary = models.TextField
    genre = models.ForeignKey(Genre,on_delete=models.CASCADE,related_name='books')
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    cover_image = models.ImageField(upload_to='book_covers/')
    rental_price = models.DecimalField(max_digits=6,decimal_places=2)
    available_copies = models.PositiveIntegerField

    def __str__(self):
        return self.title