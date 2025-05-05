
#import re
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
    return redirect('cart:view_cart')


def update_quantity(request, item_id, action):
    item = get_object_or_404(CartItem, id=item_id)
    if action == 'increase':
        item.quantity += 1
    elif action == 'decrease' and item.quantity > 1:
        item.quantity -= 1
    item.save()
    return redirect('cart:view_cart')


def checkout(request):
    cart = get_or_create_cart(request)
    items = cart.items.select_related('product')
    total = sum(item.total_price() for item in items)

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data['phone']
            comment = form.cleaned_data['comment']

            if not items:
                messages.warning(request, "Savatcha bo'sh.")
                return redirect('cart:view_cart')

            message = "<b>Yangi buyurtma:</b>\n\n"
            for item in items:
                message += f"{item.product.name} — {item.quantity} dona = {item.total_price():.2f} so'm\n"
            message += f"\n<b>Jami:</b> {total:.2f} so'm"
            message += f"\n<b>Telefon:</b> {phone}"
            if comment:
                message += f"\n<b>Izoh:</b> {comment}"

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
                return redirect('goods:goods')
            else:
                messages.error(request, "Buyurtma yuborilmadi. Qayta urinib ko'ring.")
        else:
            messages.error(request, "Iltimos, to`g`ri ma`lumotlarni kiriting.")
    else:
        form = CheckoutForm()

    return render(request, 'cart/cart.html', {
        'cart': cart,
        'items': items,
        'total': total,
        'form': form
    })


# def checkout(request):
#     cart = get_or_create_cart(request)
#     items = cart.items.select_related('product')

#     if request.method == 'POST':
#         payment_method = request.POST.get('payment_method')
#         phone = request.POST.get('phone')
#         comment = request.POST.get('comment')

#         if not phone:
#             messages.error(request, "Введите номер телефона.")
#             return redirect('cart:view_cart')

#         if not items:
#             messages.warning(request, "Корзина пуста")
#             return redirect('cart:view_cart')

#         message = "<b>Новый заказ:</b>\n\n"
#         total = 0

#         for item in items:
#             message += f"{item.product.name} — {item.quantity} шт. = {item.total_price():.2f} сум\n"
#             total += item.total_price()

#         message += f"\n<b>Итого: {total:.2f} сум</b>"
#         message += f"\n<b>Телефон:</b> {phone}"
#         message += f"\n<b>Способ оплаты:</b> {payment_method}"
#         if comment:
#             message += f"\n<b>Комментарий:</b> {comment}"

#         success = send_telegram_message(message)

#         if success:
#             # Сохраняем заказ в базу
#             order = Order.objects.create(phone=phone, comment=comment)
#         for item in items:
#             OrderItem.objects.create(
#         order=order,
#         product=item.product,
#         quantity=item.quantity,
#         price=item.product.discounted_price() if item.product.discount else item.product.price
#     )
#             cart.items.all().delete()
#             messages.success(request, "Заказ отправлен в Telegram!")
#             return redirect('goods:goods')
#         else:
#             messages.error(request, "Не удалось отправить заказ в Telegram.")
#             return redirect('cart:view_cart')

#     messages.error(request, "Заполните форму для оформления заказа.")
#     return redirect('cart:view_cart')



def cart_info(request):
    cart = get_or_create_cart(request)
    items = cart.items.all()
    total_qty = sum(item.quantity for item in items)
    total_sum = sum(item.total_price() for item in items)
    return JsonResponse({'qty': total_qty, 'sum': float(total_sum)})



# from pyexpat.errors import messages
# from django.shortcuts import redirect, get_object_or_404, render
# from goods.models import Products
# from .models import CartItem
# from .utils import get_or_create_cart

# from .telegram import send_telegram_message

# def add_to_cart(request, product_id):
#     cart = get_or_create_cart(request)
#     product = get_object_or_404(Products, id=product_id)
#     item, created = CartItem.objects.get_or_create(cart=cart, product=product)
#     if not created:
#         item.quantity += 1
#         item.save()
#     return redirect('cart:view_cart')


# def view_cart(request):
#     cart = get_or_create_cart(request)
#     items = cart.items.select_related('product')
#     total = sum(item.total_price() for item in items)
#     return render(request, 'cart/cart.html', {
#         'cart': cart,
#         'items': items,
#         'total': total,
#     })

# from django.shortcuts import redirect
# from .telegram import send_telegram_message

# from django.shortcuts import redirect
# from django.contrib import messages
# from .telegram import send_telegram_message
# from .utils import get_or_create_cart

# def checkout(request):
#     cart = get_or_create_cart(request)
#     items = cart.items.select_related('product')

#     if not items:
#         messages.warning(request, "Корзина пуста")
#         return redirect('cart:view_cart')

#     message = "<b>Новый заказ:</b>\n\n"
#     total = 0

#     for item in items:
#         message += f"{item.product.name} — {item.quantity} шт. = {item.total_price():.2f} сум\n"
#         total += item.total_price()

#     message += f"\n<b>Итого: {total:.2f} сум</b>"

#     success = send_telegram_message(message)

#     print("DEBUG:", success, type(success))  # отладка

#     if isinstance(success, bool) and success:
#         cart.items.all().delete()
#         messages.success(request, "Заказ отправлен в Telegram!")
#         return redirect('goods:goods')  # Возврат на главную
#     else:
#         messages.error(request, "Не удалось отправить заказ.")
#         return redirect('cart:view_cart')
    


# from .models import CartItem

# def remove_from_cart(request, item_id):
#     item = CartItem.objects.filter(id=item_id).first()
#     if item:
#         item.delete()
#         messages.success(request, "Товар удалён из корзины.")
#     return redirect('cart:view_cart')


# def update_quantity(request, item_id, action):
#     item = CartItem.objects.filter(id=item_id).first()
#     if item:
#         if action == 'increase':
#             item.quantity += 1
#         elif action == 'decrease' and item.quantity > 1:
#             item.quantity -= 1
#         item.save()
#     return redirect('cart:view_cart')


# def checkout(request):
#     cart = get_or_create_cart(request)
#     items = cart.items.select_related('product')

#     if not items:
#         messages.warning(request, "Корзина пуста")
#         return redirect('cart:view_cart')

#     message = "<b>Новый заказ:</b>\n\n"
#     total = 0

#     for item in items:
#         message += f"{item.product.name} — {item.quantity} шт. = {item.total_price():.2f} сум\n"
#         total += item.total_price()

#     message += f"\n<b>Итого: {total:.2f} сум</b>"

#     success = send_telegram_message(message)  # вот здесь True/False

#     if success:
#         cart.items.all().delete()
#         messages.success(request, "Заказ отправлен в Telegram!")
#         return redirect('goods:goods')  # <--- Возврат на главную
#     else:
#         messages.error(request, "Ошибка при отправке в Telegram")
#         return redirect('cart:view_cart')
# def checkout(request):
#     cart = get_or_create_cart(request)
#     items = cart.items.select_related('product')

#     if not items:
#         messages.warning(request, "Корзина пуста")
#         return redirect('cart:view_cart')

#     message = "<b>Новый заказ:</b>\n\n"
#     total = 0

#     for item in items:
#         name = item.product.name
#         qty = item.quantity
#         price = item.total_price()
#         total += price
#         message += f"{name} — {qty} шт. = {price:.2f} сум\n"

#     message += f"\n<b>Итого: {total:.2f} сум</b>"

#     sent = send_telegram_message(message)

#     if sent:
#         print("Telegram отправка:", sent, type(sent))
#         cart.items.all().delete()
#         messages.success(request, "Заказ отправлен в Telegram!")
#     else:
#         messages.error(request, "Не удалось отправить заказ в Telegram.")

#     return redirect('cart:view_cart')