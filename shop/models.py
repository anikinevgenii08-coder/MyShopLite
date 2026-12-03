from django.core.validators import MinValueValidator, MinLengthValidator
from django.db import models

class Product(models.Model):
    name=models.CharField(max_length=80, validators=[MinLengthValidator(2)])
    price=models.DecimalField(max_digits=10,decimal_places=2,validators=[MinValueValidator(0)])
    stock=models.PositiveIntegerField(default=0)
    is_active=models.BooleanField(default=True)

    def clean_name(self):
        name = self.cleaned_data["name"]
        if name == None:
            raise models.ValidationError("Поле обязательно для заполнения!")
        for i in name:
            if i.isdigit():
                raise models.ValidationError("Имя не должно содержать числа!")
        return name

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