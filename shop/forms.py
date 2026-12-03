from django import forms
from .models import Product, LessonRequest

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields=["name","price","stock"]
        labels = {"name": "Имя", "price": "Цена", "stock": "Кол-во на складе"}

class LessonRequestForm(forms.ModelForm):
    class Meta:
        model = LessonRequest
        fields = ["name", "email", "message"]
        labels = {"name": "Имя", "email": "Email", "message": "Сообщение"}
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
        }