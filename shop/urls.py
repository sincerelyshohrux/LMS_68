from django.urls import path
from .views import category_list, product_list_by_category

app_name = 'shop'

urlpatterns = [
    path('categories/', category_list, name='category_list'),
    path('categories/<int:category_id>/', product_list_by_category, name='product_list'),
]