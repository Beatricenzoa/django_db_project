from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect, get_list_or_404, get_object_or_404

from myapp.models import Product
from myapp.my_forms import ProductForm

@login_required
# Create your views here.
def home(request):
    products = Product.objects.all()  # select * from products
    # for product in products:
    #     print(product.name)
    return render(request, 'home.html', {"products": products})

@login_required
def add(request):
    if request.method == 'POST':
        form = ProductForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, f"{form.cleaned_data['name']} added successfully")
            return redirect('home')
    else:
        form = ProductForm()
    return render(request, 'add.html', {'form': form})
    # Product.objects.create(name="Unga", code="012098765", price=350.0, cost=300.0,category="Food")

@login_required
def edit_product(request,id):
    product = Product.objects.get(id=id)
    if request.method == 'POST':
        form = ProductForm(request.POST,request.FILES ,instance=product)
        if form.is_valid():
            form.save()
            messages.success(request,f"{product.name} updated successfully")
            return redirect('home')
    else:
        form = ProductForm(instance=product)
    return render(request, 'edit.html', {'form': form})

@login_required
def delete_product(request, id):
    product = Product.objects.get(id= id)#select * from product where id = id
    product.delete()
    messages.warning(request,f"{product.name} deleted successfully")
    return redirect('home')

@login_required
def details(request, id):
    product = get_object_or_404(Product, id = id)
    return render(request, 'details.html', {"product": product})


def signup(request):
    return None


def signin(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            messages.success(request,f"{user.username} Successfully logged in")
            return redirect('home')
        else:
            form = AuthenticationForm()
    return render(request,'registration/login.html',{'form':form})

@login_required
def signout(request):
    if request.method == 'POST':
        login(request)
    return redirect('login')
