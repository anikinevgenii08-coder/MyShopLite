from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm

def products(request):
    products = Product.objects.filter(
        is_active=True, stock__gt=0
    ).order_by("price", "pk")
    return render(request, "shop/products.html", {"products": products})

def products_create(request):
    if request.method == "POST":
        form=ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("shop:products")
    else:
        form=ProductForm()
    return render(request,"shop/product_form.html",{"form":form})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request,"shop/product_detail.html",{"product": product})


def request(request):
    pass
def thanks(request):
    pass
