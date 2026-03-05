from django.urls import path
from WebApp import views

urlpatterns = [
    path('Home/', views.Home, name='Home'),
    path('About/', views.About, name='About'),
    path('Our_Products/', views.all_products, name='All_Products'),
    path('filtered_products/<cat_name>/',views.filtered_products, name='filtered_products'),
    path('single_product/<int:product_id>/', views.single_item, name='Single_Product'),
    path('contact/',views.contact,name= 'Contact'),
    path('service/',views.service,name = 'Service'),
]