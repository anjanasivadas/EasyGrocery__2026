from django.urls import path
from AdminApp import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add_category/', views.add_category, name='add_category'),
    path('save_category/', views.save_category, name='save_category'),
    path('edit-category/<int:id>/', views.edit_category, name='edit_category'),
    path('view-category/', views.view_category, name='view_category'),
    path('delete-category/<int:id>/', views.delete_category, name='delete_category'),

    path('add_products/', views.add_products, name='add_products'),
    path('save_products/', views.save_products, name='save_products'),
    path('view_products/', views.view_products, name='view_products'),
    path('edit_product/<int:id>/', views.edit_product, name='edit_product'),
    path('delete_product/<int:id>/', views.delete_product, name='delete_product'),

    path('admin_loginpage/', views.admin_loginpage, name='admin_loginpage'),
    path('admin_login/', views.admin_login, name='admin_login'),
    path('admin_logout/', views.admin_logout, name='admin_logout'),
]