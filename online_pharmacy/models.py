from django.db import models
from accounts.models import CustomUser as User


class Category(models.Model):
    title = models.CharField()

    def __str__(self):
        return self.title
    
    class Meta:
        db_table = 'category'
        managed = True
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'


class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    category = models.ForeignKey('Category',related_name='products_category', on_delete=models.CASCADE)    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.price} - {self.image}"
    
    class Meta:
        db_table = "products"
        managed = True
        verbose_name = "Product"
        verbose_name_plural = "Products"


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.product} - {self.quantity}"

    class Meta:
        db_table = "carts"
        managed = True
        verbose_name = "Cart"
        verbose_name_plural = "Carts"


class Order(models.Model):
    STATUS_CHOICES = [
        ('в обработке', 'В обработке'),
        ('доставлен', 'Доставлен'),
        ('отменен', 'Отменен'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='в обработке')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.total_amount} - {self.status}"
    
    class Meta:
        db_table = "orders"
        managed = True
        verbose_name = "Order"
        verbose_name_plural = "Orders"