from django.db import models

# Create your models here.

class Products(models.Model):
    productname = models.CharField(max_length=200)
    quantity = models.IntegerField()
    price = models.IntegerField()
    description = models.TextField()









