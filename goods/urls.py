

from django.urls import path

from .import views

app_name = 'goods'

urlpatterns = [
    path('', views.goods, name='goods'),
    path('search/', views.search, name='search'),
    path('category/<slug:slug>/', views.category_view, name='category'),
    path('subcategory/<slug:slug>/', views.subcategory_view, name='subcategory'),
    # path('food/',views.food, name='food'),
    # path('food/<slug:subcategory_slug>/',views.sub_food, name='sub_food'), 
    # path('houm/', views.houm, name='houm'),
    # path('houm/<slug:subcategory_slug>/',views.sub_houm, name='sub_houm'), 
    path('contact/', views.contact, name='contact'),
    path('product_detail/<int:pk>/',views.product_detail, name='product_detail'),
    path('ajax/goods/', views.goods_ajax, name='goods_ajax'),
    path('ajax/products/', views.ajax_products, name='ajax_products'),


]