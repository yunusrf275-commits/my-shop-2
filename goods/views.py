


 # или импортируй модель, которая используется для товара

import random
from django.shortcuts import render, redirect
from goods.models import Categories, Products, Contact
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator

from django.contrib import messages
from django.db.models import Q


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


# from django.shortcuts import get_object_or_404
# from goods.models import Categories, Products
# from django.core.paginator import Paginator
# import random

# def category_view(request, category_slug):
#     category = get_object_or_404(Categories, slug=category_slug, parent__isnull=True)
#     subcategories = category.subcategories.all()
    
#     products = Products.objects.filter(category__in=[category] + list(subcategories))
#     random.shuffle(list(products))

#     paginator = Paginator(products, 20)
#     page_number = request.GET.get('page')
#     page_obj = paginator.get_page(page_number)

#     context = {
#         'category': category,
#         'subcategories': subcategories,
#         'page_obj': page_obj,
#         'categories': Categories.objects.filter(parent__isnull=True),  # для выпадающего меню
#         'title': category.name
#     }

#     return render(request, 'goods/category.html', context)