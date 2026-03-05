from django.shortcuts import render,redirect, get_object_or_404
from AdminApp.models import CategoryDb, ProductDb
from django.utils.datastructures import MultiValueDictKeyError
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

# Create your views here.

def dashboard(request):
    return render(request,'dashboard.html')

def add_category(request):
    return render(request,'Add_Category.html')
def save_category(request):
    if request.method == 'POST':
        category_name = request.POST.get('category_name')
        description = request.POST.get('description')
        try:
            image = request.FILES['image']
        except MultiValueDictKeyError:
            image = None

        CategoryDb.objects.create(
            Category_Name=category_name,
            Description=description,
            image=image
        )
        return redirect('view_category')
def view_category(request):
    categories = CategoryDb.objects.all()
    return render(request, 'View_Category.html', {'categories': categories})


def edit_category(request, id):
    category = get_object_or_404(CategoryDb, id=id)
    if request.method == "POST":
        category.Category_Name = request.POST.get('category_name')
        category.Description = request.POST.get('description')

        # Correct field name
        if 'image' in request.FILES:
            category.image = request.FILES['image']

        category.save()
        return redirect('view_category')
    return render(request, 'Edit_Category.html', {'category': category})


def delete_category(request, id):
    category = get_object_or_404(CategoryDb, id=id)
    category.delete()
    return redirect('view_category')


def add_products(request):
    categories = CategoryDb.objects.all()
    if request.method == 'POST':
        category_id = request.POST.get('category')
        if not category_id:
            return render(
                request,
                'Add_Products.html',
                {'categories': categories, 'error': 'Please select a category'}
            )
        category = get_object_or_404(CategoryDb, id=category_id)
        product = ProductDb(
            Category=category,
            Product_Name=request.POST.get('Product_Name'),
            Price=request.POST.get('Price'),
            Description=request.POST.get('Description'),
            Product_Image=request.FILES.get('Product_Image')
        )
        product.save()
        return redirect('view_products')
    return render(request, 'Add_Products.html', {'categories': categories})

def save_products(request):
    if request.method == 'POST':
        category_id = request.POST.get('category_id')
        product_name = request.POST.get('product_name')
        product_price = request.POST.get('product_price')
        description = request.POST.get('description')
        try:
            product_image = request.FILES['product_image']
        except MultiValueDictKeyError:
            product_image = None

        category = get_object_or_404(CategoryDb, id=int(category_id))
        ProductDb.objects.create(
            Category=category,
            Product_Name=product_name,
            Price=product_price,
            Description=description,
            Product_Image=product_image
        )
        return redirect('view_products')

def edit_product(request, id):
    product = get_object_or_404(ProductDb, id=id)
    categories = CategoryDb.objects.all()

    if request.method == 'POST':
        product.Product_Name = request.POST.get('Product_Name')
        product.Price = request.POST.get('Price')
        product.Description = request.POST.get('Description')

        category_id = request.POST.get('category')
        if category_id:
            product.Category = get_object_or_404(CategoryDb, id=int(category_id))

        if 'Product_Image' in request.FILES:
            product.Product_Image = request.FILES['Product_Image']

        product.save()
        return redirect('view_products')

    return render(request, 'Edit_Products.html', {'product': product, 'categories': categories})


def delete_product(request, id):
    product = get_object_or_404(ProductDb, id=id)
    product.delete()
    return redirect('view_products')


def view_products(request):
    products = ProductDb.objects.all()
    return render(request, 'View_Products.html', {'products': products})
def admin_loginpage(request):
    return render(request,'Admin_login.html')
def admin_login(request):
    if admin_loginpage(request):
        uname = request.POST.get('username')
        pswd = request.POST.get('password')
        if User.objects.filter(username__contains=uname).exists():
            user = authenticate(username=uname, password=pswd)
            if user is not None:
                login(request, user)
                # This is for display user's name
                request.session['username'] = uname
                request.session['password'] = pswd
                return redirect(dashboard)
            else:
                print("Invalid details..!")
                return redirect(admin_loginpage)
        else:
            print("User not found..!")
            return redirect(admin_loginpage)


def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_loginpage)