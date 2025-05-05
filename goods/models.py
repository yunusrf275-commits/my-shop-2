

from django.db import models
from django.urls import reverse
from django.utils.text import slugify



class Categories(models.Model):
    name = models.CharField(max_length=150, unique=True, verbose_name='Название')
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True, verbose_name='URL')
    # Добавляем поле для родительской категории
    parent = models.ForeignKey('self', on_delete=models.CASCADE, related_name='subcategories',
        blank=True,
        null=True,
        verbose_name='Родительская категория'
    )

    class Meta:
        db_table = 'category'
        verbose_name = 'Категорию'
        verbose_name_plural = 'Категории'
        ordering = ('name',) 
        

    # def __str__(self):
    #     return self.name
    def str(self):
        if self.parent:
            return f'{self.parent} -> {self.name}'
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
   
    
        # # Исправлена опечатка: вместо str -> str
        # if self.parent:
        #     return f'{self.parent} -> {self.name}'
        # return self.name
    


class Products(models.Model):
    name = models.CharField(max_length=150, unique=True, verbose_name='Название')
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True, verbose_name='URL')
    description = models.TextField(blank=True, null=True, verbose_name='Описание')
    image = models.ImageField(upload_to='goods_images', blank=True, null=True, verbose_name='Изображение')
    price = models.DecimalField(default=0.00, max_digits=15, decimal_places=2, verbose_name='Цена')
    discount = models.DecimalField(default=0.00, max_digits=10, decimal_places=1, blank=True, null=True, verbose_name='Скидка в %')
    category = models.ForeignKey(to=Categories, on_delete=models.CASCADE, verbose_name='Категория')


    class Meta:
        db_table = 'product'
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        ordering = ('name',) 
    

    def __str__(self):
        return self.name
   

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    
    def discounted_price(self):
        if self.discount:
            return self.price - (self.price*self.discount/100)
        return self.price
    
    
class Productimage(models.Model):
    product = models.ForeignKey(Products,related_name="images",on_delete=models.CASCADE)
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True, verbose_name='URL')
    image = models.ImageField(upload_to="products_images")
   


    class Meta:
        db_table = 'products_images'
        verbose_name = 'karta tovara'
        

    # def str(self):
    #     return self.slug
    def __str__(self):
        return self.slug or f"ProductImage #{self.id}"

    


class Contact(models.Model):
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True, verbose_name='URL')
    email = models.EmailField(verbose_name='Email', blank=True, null=True)
    address = models.TextField(verbose_name='Адрес', blank=True, null=True)

    class Meta:
        db_table = 'contact'
        verbose_name = 'Контактная информация'
        verbose_name_plural = 'Контактная информация'
        

    def __str__(self):
        return f'Контакты: {self.slug}'
    
    from django.utils.text import slugify

# def save(self, *args, **kwargs):
#     if not self.slug:
#         self.slug = slugify(self.name)
#     super().save(*args, **kwargs)