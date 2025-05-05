
from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    readonly_fields = ('product', 'quantity', 'price')
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'phone', 'created_at')
    search_fields = ('phone',)
    list_filter = ('created_at',)
    ordering = ('-created_at',)
    readonly_fields = ('phone', 'comment', 'created_at')
    inlines = [OrderItemInline]


# from .models import Order, OrderItem

# class OrderItemInline(admin.TabularInline):
#     model = OrderItem
#     readonly_fields = ('product', 'quantity', 'price')
#     extra = 0

# @admin.register(Order)
# class OrderAdmin(admin.ModelAdmin):
#     list_display = ('id', 'phone', 'created_at')
#     inlines = [OrderItemInline]
#     readonly_fields = ('phone', 'comment', 'created_at')


