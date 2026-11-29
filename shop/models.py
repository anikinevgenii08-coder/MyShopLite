from django.core.validators import MinValueValidator, MinLengthValidator
from django.db import models

class Product(models.Model):
    name=models.CharField(max_length=80, validators=[MinLengthValidator(2)])
    price=models.DecimalField(max_digits=10,decimal_places=2,validators=[MinValueValidator(0)])
    stock=models.PositiveIntegerField(default=0)
    is_active=models.BooleanField(default=True)
    class Meta:
        constraints=[models.CheckConstraint(condition=models.Q(price__gte=0),name="product_price_nonnegative")]
    def __str__(self):
        return self.name

class LessonRequest(models.Model):
    name=models.CharField(max_length=80, validators=[MinLengthValidator(2)])
    email=models.EmailField(max_length=50)
    message=models.TextField(max_length=300,validators=[MinLengthValidator(20)])
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name