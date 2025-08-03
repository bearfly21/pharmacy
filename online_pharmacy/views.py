from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Cart, Order
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model

User = get_user_model()

def home(request):
    return render(request, 'home.html')

#product crud
def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})

# def product_detail(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     return render(request, 'product_detail.html', {'product': product})

# def product_create(request):
#     if request.method == 'POST':
#         Product.objects.create(
#             name=request.POST['name'],
#             description=request.POST['description'],
#             price=request.POST['price'],
#             quantity=request.POST['quantity'],
#             image=request.FILES.get('image')
#         )
#         return redirect('product_list')
#     return render(request, 'product.html')

# def product_update(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     if request.method == 'POST':
#         product.name = request.POST['name']
#         product.description = request.POST['description']
#         product.price = request.POST['price']
#         product.quantity = request.POST['quantity']
#         if request.FILES.get('image'):
#             product.image = request.FILES['image']
#         product.save()
#         return redirect('product_detail', pk=product.pk)
#     return render(request, 'product_update.html', {'product': product})

# def product_delete(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     if request.method == 'POST':
#         product.delete()
#         return redirect('product_list')
#     return render(request, 'product_delete.html', {'product': product})


#cart crud
@login_required
def cart_list(request):
    items = Cart.objects.filter(user=request.user)
    return render(request, 'cart_list.html', {'items': items})

@login_required
def cart_add(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    item, created = Cart.objects.get_or_create(user=request.user, product=product)
    if not created:
        item.quantity += 1
    item.save()
    return redirect('cart_list')

@login_required
def cart_update(request, pk):
    item = get_object_or_404(Cart, pk=pk, user=request.user)
    if request.method == 'POST':
        item.quantity = int(request.POST['quantity'])
        item.save()
        return redirect('cart_list')
    return render(request, 'cart_update.html', {'item': item})

@login_required
def cart_delete(request, pk):
    item = get_object_or_404(Cart, pk=pk, user=request.user)
    if request.method == 'POST':
        item.delete()
        return redirect('cart_list')
    return render(request, 'cart_delete.html', {'item': item})

#order crud
@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'order_list.html', {'orders': orders})

@login_required
def order_create(request):
    cart_items = Cart.objects.filter(user=request.user)
    total = sum(item.product.price * item.quantity for item in cart_items)

    if cart_items.exists():
        order = Order.objects.create(user=request.user, total_amount=total)
        for item in cart_items:
            item.product.quantity -= item.quantity
            item.product.save()
            item.delete()
        return redirect('order_list')
    return redirect('cart_list')