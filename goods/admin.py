


# admin.py
from django.contrib import admin
from .models import Categories, Products, Productimage, Contact
from django.urls import reverse
from django.shortcuts import redirect

class ProductImageInline(admin.TabularInline):
    model = Productimage
    extra = 5
     # 5 пустых полей для загрузки фотографий


@admin.register(Products)
class ProductAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ('name', 'category', 'price', 'id')
    list_filter = ('category',)
    search_fields = ('name', 'category__name')
    ordering = ('category', 'name')
    inlines = [ProductImageInline]

    def changelist_view(self, request, extra_context=None):
        if 'id_search' in request.GET:
            try:
                obj_id = int(request.GET.get('id_search'))
                return redirect(reverse('admin:goods_products_change', args=[obj_id]))
            except (ValueError, Products.DoesNotExist):
                pass  # игнорировать ошибку
        return super().changelist_view(request, extra_context)

# @admin.register(Products)
# class ProductAdmin(admin.ModelAdmin):
#     prepopulated_fields = {'slug': ('name',)}
#     list_display = ('name', 'category', 'price','id',)
#     list_filter = ('category',)
#     search_fields = ('name','id',)
#     ordering = ('category', 'name')
#     inlines = [ProductImageInline]


@admin.register(Productimage)
class ProductimageAdmin(admin.ModelAdmin):
    list_display = ('product', 'image')

@admin.register(Categories)
class CategoriesAdmin(admin.ModelAdmin):
    #prepopulated_fields = {'slug': ('name',)}
    list_display = ('name', 'parent')

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('phone', 'email')
