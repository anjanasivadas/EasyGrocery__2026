from django.shortcuts import render
from AdminApp.models import CategoryDb, ProductDb

# Create your views here.
def Home(request):
    categories = CategoryDb.objects.all()
    latest_products = ProductDb.objects.order_by('-id')[:8]
    return render(request, 'Home.html', {
        'categories': categories,
        'latest_products': latest_products})
def About(request):
    categories = CategoryDb.objects.all()
    return render(request, 'About.html', {'categories': categories})
def all_products(request):
    categories = CategoryDb.objects.all()
    products = ProductDb.objects.all()
    latest_products = ProductDb.objects.order_by('-id')[:3]
    return render(request, 'All_Products.html',{
        'categories':categories,
        'products':products,
        'latest_products':latest_products
    })
def filtered_products(request, cat_name):
    products_filtered = ProductDb.objects.filter(Category__Category_Name=cat_name)
    return render(request, 'Filtered_Products.html',{
        'products_filtered':products_filtered
    })
def single_item(request, product_id):
    product = ProductDb.objects.get(id=product_id)
    return render(request, 'single_Item.html', {'product': product})

def contact(request):
    return render(request,'Contact.html')

def service(request):
    return render(request,'Services.html')