from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.TextField()
    price = models.FloatField()
    in_stock = models.BooleanField()
    def __str__(self):
        return f'{self.name}'
