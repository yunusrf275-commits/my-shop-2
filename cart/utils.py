
from .models import Cart

def get_or_create_cart(request):
    cart_id = request.session.get("cart_id")
    if cart_id:
        cart = Cart.objects.filter(id=cart_id).first()
        if cart:
            return cart
    # если нет корзины — создаём новую
    cart = Cart.objects.create()
    request.session["cart_id"] = cart.id
    return cart

# def get_or_create_cart(request):
#     session_key = request.session.session_key
#     if not session_key:
#         request.session.create()
#         session_key = request.session.session_key
#     cart, created = Cart.objects.get_or_create(session_key=session_key)
#     return cart
