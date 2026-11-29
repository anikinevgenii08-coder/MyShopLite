from django.urls import path
from . import views

app_name = "shop"
urlpatterns = [
    path("", views.products, name="products"),
    path("products/", views.products, name="products"),
    path("products/new/", views.products_create, name="products_create"),
    path("products/<int:pk>/", views.product_detail, name="product_detail"),
    path("request/",views.request, name="request"),
    path("thanks/", views.thanks, name="thanks"),
]