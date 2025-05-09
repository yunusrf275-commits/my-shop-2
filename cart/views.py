
#import re
import requests
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from goods.models import Products
from .models import CartItem, Order, OrderItem
from .utils import get_or_create_cart
from .telegram import send_telegram_message
from django.http import JsonResponse
from .forms import CheckoutForm




def view_cart(request):
    cart = get_or_create_cart(request)
    items = cart.items.select_related('product')
    total = sum(item.total_price() for item in items)
    form = CheckoutForm
    return render(request, 'cart/cart.html', {
        'cart': cart,
        'items': items,
        'total': total,
        'form': form,
    })


def add_to_cart(request, product_id):
    cart = get_or_create_cart(request)
    product = get_object_or_404(Products, id=product_id)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
        item.save()
    return redirect('cart:view_cart')


def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    messages.success(request, "Товар удалён из корзины.")
    storage = messages.get_messages(request)
    for _ in storage:
        pass
    return redirect('cart:view_cart')


def update_quantity(request, item_id, action):
    item = get_object_or_404(CartItem, id=item_id)
    if action == 'increase':
        item.quantity += 1
    elif action == 'decrease' and item.quantity > 1:
        item.quantity -= 1
    item.save()
    return redirect('cart:view_cart')

def get_geolocation(ip):
    try:
        response = requests.get(f'https://ipapi.co/{ip}/json/')
        data = response.json()
        return f"{data.get('city')}, {data.get('region')}, {data.get('country_name')}"
    except:
        return "Geolokatsiya aniqlanmadi"

def get_geolocation_by_ip(request):
    ip = request.META.get('HTTP_X_FORWARDED_FOR')
    if ip:
        ip = ip.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')

    try:
        response = requests.get(f'https://ipapi.co/{ip}/json/', timeout=3)
        data = response.json()
        city = data.get('city', '')
        region = data.get('region', '')
        country = data.get('country_name', '')
        if city or region or country:
            return f"{city}, {region}, {country}"
        return "Geolokatsiya aniqlanmadi"
    except:
        return "Geolokatsiya aniqlanmadi"

def checkout(request):
    cart = get_or_create_cart(request)
    items = cart.items.select_related('product')
    total = sum(item.total_price() for item in items)

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            payment_method = request.POST.get('payment_method')
            phone = form.cleaned_data['phone']
            comment = form.cleaned_data['comment']

            if not items:
                messages.warning(request, "Savatcha bo'sh.")
                return redirect('cart:view_cart')

            message = "<b>Yangi buyurtma:</b>\n\n"
            for item in items:
                message += f"{item.product.name} — {item.quantity} dona = {item.total_price():.2f} so'm  №{item.product.id}\n"
            message += f"\n<b>Jami:</b> {total:.2f} so'm"
            message += f"\n<b>Telefon:</b> {phone}"
            message += f"\n<b>Способ оплаты:</b> {payment_method}"
            if comment:
                message += f"\n<b>Izoh:</b> {comment}"
                message += f"\n<b>Комментарий:</b> {comment}"
            ip = get_geolocation(request)
            location = get_geolocation(ip)
            message += f"\n<b>Geolokatsiya:</b> {location}"
            print("Telegram success:")
              

            success = send_telegram_message(message)
            if success:
                order = Order.objects.create(phone=phone, comment=comment)
                for item in items:
                    OrderItem.objects.create(
                        order=order,
                        product=item.product,
                        quantity=item.quantity,
                        price=item.product.discounted_price() if item.product.discount else item.product.price
                    )
                cart.items.all().delete()
                messages.success(request, "Buyurtma Telegram'ga yuborildi!")
                storage = messages.get_messages(request)
                for _ in storage:
                    pass
                return redirect('goods:goods')
            else:
                messages.error(request, "Buyurtma yuborilmadi. Qayta urinib ko'ring.")
                storage = messages.get_messages(request)
                for _ in storage:
                    pass
        else:
            messages.error(request, "Iltimos, to`g`ri ma`lumotlarni kiriting.")
            storage = messages.get_messages(request)
            for _ in storage:
                pass
    else:
        form = CheckoutForm()

    return render(request, 'cart/cart.html', {
        'cart': cart,
        'items': items,
        'total': total,
        'form': form
    })



def cart_info(request):
    cart = get_or_create_cart(request)
    items = cart.items.all()
    total_qty = sum(item.quantity for item in items)
    total_sum = sum(item.total_price() for item in items)
    return JsonResponse({'qty': total_qty, 'sum': float(total_sum)})
