from django.shortcuts import render, get_object_or_404
from .models import Category, Product

# CATEGORY LIST
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'shop/category_list.html', {
        'categories': categories
    })


# PRODUCT LIST (CATEGORY BO‘YICHA)
def product_list_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)

    return render(request, 'shop/product_list.html', {
        'category': category,
        'products': products
    })