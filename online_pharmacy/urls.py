
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    # Products
    path('products/', views.product_list, name='product_list'),
    # path('products/<int:pk>/', views.product_detail, name='product_detail'),
    # path('products/create/', views.product_create, name='product_create'),
    # path('products/<int:pk>/edit/', views.product_update, name='product_update'),
    # path('products/<int:pk>/delete/', views.product_delete, name='product_delete'),

    # Cart
    path('cart/', views.cart_list, name='cart_list'),
    path('cart/add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('cart/<int:pk>/edit/', views.cart_update, name='cart_update'),
    path('cart/<int:pk>/delete/', views.cart_delete, name='cart_delete'),

    # Orders
    path('orders/', views.order_list, name='order_list'),
    path('orders/create/', views.order_create, name='order_create'),

]
