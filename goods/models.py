

from django.db import models
from django.urls import reverse
from django.utils.text import slugify
import itertools


class Categories(models.Model):
    name = models.CharField(max_length=150, verbose_name='Название')
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True, verbose_name='URL')

    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        related_name='subcategories',
        blank=True,
        null=True,
        verbose_name='Родительская категория'
    )

    class Meta:
        db_table = 'category'
        verbose_name = 'Категорию'
        verbose_name_plural = 'Категории'
        ordering = ('name',)
        unique_together = ('parent', 'name')  # добавь это, если хочешь одинаковые имена в разных родителях

    def __str__(self):
        if self.parent:
            return f'{self.parent} -> {self.name}'
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            num = 1
            while Categories.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base_slug}-{num}'
                num += 1
            self.slug = slug
        super().save(*args, **kwargs)


class Products(models.Model):
    name = models.CharField(max_length=150, verbose_name='Название')
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True, verbose_name='URL')
    description = models.TextField(blank=True, null=True, verbose_name='Описание')
    image = models.ImageField(upload_to='goods_images', blank=True, null=True, verbose_name='Изображение')
    price = models.DecimalField(default=0, max_digits=20, decimal_places=2, verbose_name='Цена')
    discount = models.DecimalField(default=0, max_digits=10, decimal_places=1, blank=True, null=True, verbose_name='Скидка в %')
    category = models.ForeignKey(to='Categories', on_delete=models.CASCADE, verbose_name='Категория')

    class Meta:
        db_table = 'product'
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        ordering = ('name',)

    def save(self, *args, **kwargs):
        base_slug = slugify(self.name)
        slug = base_slug
        num = 1
        while Products.objects.filter(slug=slug).exclude(pk=self.pk).exists():
            slug = f"{base_slug}-{num}"
            num += 1
            self.slug = slug
        super().save(*args, **kwargs)



    def discounted_price(self):
        if self.discount:
            return self.price - (self.price * self.discount / 100)
        return self.price
    def __str__(self):
        return self.name

    # def total_images_count(self):
    #     count = self.images.count()
    #     if self.image:
    #         count += 1
    #     return count


class Productimage(models.Model):
    product = models.ForeignKey(Products,related_name="images",on_delete=models.CASCADE)
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True, verbose_name='URL')
    image = models.ImageField(upload_to="products_images")



    class Meta:
        db_table = 'products_images'
        verbose_name = 'karta tovara'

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
