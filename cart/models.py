

from django.db import models
from goods.models import Products

class Cart(models.Model):
    session_key = models.CharField(max_length=40)
    created_at = models.DateTimeField(auto_now_add=True)

    def str(self):
        return f"Cart {self.id}"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def str(self):
        return f"{self.quantity} x {self.product.name}"

    def total_price(self):
        price = self.product.discounted_price() if self.product.discount else self.product.price
        return self.quantity * price
    
class Order(models.Model):
    phone = models.CharField(max_length=30)
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def str(self):
        return f"Заказ #{self.id} — {self.phone}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Products, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def total(self):
        return self.quantity * self.price

    def str(self):
        return f"{self.product.name} №{self.product.id }— {self.quantity} шт."