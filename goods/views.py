


 # или импортируй модель, которая используется для товара

import random
from django.shortcuts import render, redirect
from goods.models import Categories, Products, Contact
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator

from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.template.loader import render_to_string
from django.http import JsonResponse


def goods(request):

    products = list(Products.objects.all())
    random.shuffle(products)

    paginator = Paginator(products, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number) 
    categories = Categories.objects.filter(parent__isnull=True)

    context ={
        'page_obj': page_obj,
        'categories': categories,
        'title': 'glavnaya'
    }
    

    return render (request, 'goods/index.html', context)


def goods_ajax(request):
    if 'shuffled_ids' not in request.session:
        product_ids = list(Products.objects.values_list('id', flat=True))
        random.shuffle(product_ids)
        request.session['shuffled_ids'] = product_ids
    else:
        product_ids = request.session['shuffled_ids']

    products_dict = {p.id: p for p in Products.objects.filter(id__in=product_ids)}
    sorted_products = [products_dict[pid] for pid in product_ids if pid in products_dict]

    paginator = Paginator(sorted_products, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    html = ''
    for product in page_obj:
        html += render_to_string('goods/partials/product_card.html', {'product': product}, request=request)

    return JsonResponse({
        'html': html,
        'has_next': page_obj.has_next()
    })


def ajax_products(request):
    category_slug = request.GET.get('category')
    subcategory_slug = request.GET.get('subcategory')
    page = request.GET.get('page')

    # Категория и ключ сессии
    if subcategory_slug:
        subcategory = get_object_or_404(Categories, slug=subcategory_slug, parent__isnull=False)
        products_qs = Products.objects.filter(category=subcategory)
        session_key = f'shuffled_ids_sub_{subcategory_slug}'
    elif category_slug:
        category = get_object_or_404(Categories, slug=category_slug, parent__isnull=True)
        subcategories = category.subcategories.all()
        products_qs = Products.objects.filter(category__in=[category] + list(subcategories))
        session_key = f'shuffled_ids_cat_{category_slug}'
    else:
        products_qs = Products.objects.all()
        session_key = 'shuffled_ids_all'

    available_ids = list(products_qs.values_list('id', flat=True))

    # Перегенерировать только если page отсутствует или = 1
    if page in [None, '', '1']:
        product_ids = available_ids.copy()
        random.shuffle(product_ids)
        request.session[session_key] = product_ids
    else:
        product_ids = request.session.get(session_key, available_ids)
        product_ids = [pid for pid in product_ids if pid in available_ids]

    # Сортировка по сохранённому порядку
    products_dict = {p.id: p for p in Products.objects.filter(id__in=product_ids)}
    sorted_products = [products_dict[pid] for pid in product_ids if pid in products_dict]

    paginator = Paginator(sorted_products, 10)
    if int(page or 1) > paginator.num_pages:
        return JsonResponse({'html': '', 'has_next': False})

    page_obj = paginator.get_page(page)

    html = ''
    for product in page_obj:
        html += render_to_string('goods/partials/product_card.html', {'product': product}, request=request)

    return JsonResponse({
        'html': html,
        'has_next': page_obj.has_next()
    })

def food(request):

    category = Categories.objects.filter(id=1).first()
    subcategories = category.subcategories.all()
    goods_food = list(Products.objects.filter(category__in=[category]+ list(subcategories)))
    random.shuffle(goods_food)
    paginator = Paginator(goods_food, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

                                
    context = {
        'category': category,
        'subcategories': subcategories,
        'page_obj': page_obj,
        'title': 'producti'
    }

    return render (request, 'goods/food.html', context)


def sub_food(request,subcategory_slug):

  
    subcategory = get_object_or_404(Categories,slug=subcategory_slug, parent__isnull=False)
    prducts = list(Products.objects.filter(category=subcategory))
    random.shuffle(prducts)
    paginator = Paginator(prducts,10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    category = Categories.objects.filter(id=1).first()
    subcategories = category.subcategories.all()
   

    context = {
        'subcategory': subcategory,
        'page_obj':page_obj,
        'subcategories': subcategories,
        'title': 'podkategoriya produkti'

    }
    return render (request, 'goods/sub_food.html', context)


def houm(request):

    category = Categories.objects.filter(id=3).first()
    subcategoriess = category.subcategories.all()
    goods_food = list(Products.objects.filter(category__in=[category]+ list(subcategoriess)))
    random.shuffle(goods_food)
    paginator = Paginator(goods_food, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

                                            
    

    context = {
        'category': category,
        'subcategoriess': subcategoriess,
        'page_obj': page_obj,
        'title': 'hoztovari'
    }

    return render (request, 'goods/houm_goods.html', context)



def product_detail(request,pk):
    product_det = get_object_or_404(Products,pk=pk)

    context = {
        "product_det": product_det,
        'title': product_det.name
    }

    return render(request,"goods/product_detail.html", context)


def sub_houm(request,subcategory_slug):

  
    subcategory = get_object_or_404(Categories,slug=subcategory_slug, parent__isnull=False)
    prducts = list(Products.objects.filter(category=subcategory))
    random.shuffle(prducts)
    paginator = Paginator(prducts,10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    category = Categories.objects.filter(id=3).first()
    houm_subcategories = category.subcategories.all()
   

    context = {
        'subcategory': subcategory,
        'page_obj':page_obj,
        'houm_subcategories': houm_subcategories,
        'title': 'podkotegoriya hoztovari'

    }
    return render (request, 'goods/sub_houm.html', context)


def contact(request):

    product = Contact.objects.all()

    context = {
        'product': product

    }
    return render(request, 'goods/contact.html', context)


def search(request):
    query = request.GET.get('q')
    results = []
    if query:
        results = Products.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query)
        ).distinct()
    return render(request, 'goods/search_results.html', {
        'query': query,
        'results': results,
        'title': f'Поиск: {query}'
    })
