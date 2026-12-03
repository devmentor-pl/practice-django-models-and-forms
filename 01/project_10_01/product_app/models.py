from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.
def price_validator(value):
    if value <= 0:
        raise ValidationError("Cena musi być większa niż 0")
    if value.as_tuple().exponent < -2:
        raise ValidationError("Cena może zawierać maksymalnie 2 miejsca po przecinku")

class Product(models.Model):
    name = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[price_validator])
    in_stock = models.BooleanField(default=True)
    available_until = models.DateField(null=True, blank=True)

    def __str__(self):
        return f'{self.name} - {self.price} zł'
