from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True,null=True)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Company(models.Model):
    COMPANY_SIZE = [
        ('SMALL','Small'),
        ('MEDIUM','Medium'),
        ('LARGE','Large')
    ]
    name = models.CharField(max_length=150)
    date_founded = models.DateField
    company_size = models.CharField(max_length=10,choices=COMPANY_SIZE)

    def __str__(self):
        return self.name

class Supplement(models.Model):
    name = models.CharField(max_length=200)
    company = models.ForeignKey(Company,on_delete=models.CASCADE,related_name='supplements')
    description = models.TextField
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name="supplements")
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    image = models.ImageField(upload_to='supplement_images/')
    price = models.DecimalField(max_digits=10,decimal_places=2)
    quantity = models.PositiveIntegerField

    def __str__(self):
        return self.name

