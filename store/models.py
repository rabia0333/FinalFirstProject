from itertools import product

from phonenumber_field.modelfields import PhoneNumberField
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator,MaxValueValidator

class UserProfile(AbstractUser):
    age =models.PositiveSmallIntegerField(validators=[MinValueValidator(18),
                                                    MaxValueValidator(70)],
                                        null=True,blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    avatar = models.ImageField(upload_to='user_images', null=True, blank=True)
    StatusChoices = (
    ('gold', 'gold'),
    ('silver','silver'),
    ('bronze', 'bronze'),
    ('simple', 'simple'),)
    status = models.CharField(max_length=30, choices=StatusChoices, default='simple')
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name},{self.last_name}'


class Category(models.Model):
    category_image = models.ImageField(upload_to='category_photo')
    category_name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.category_name

class Subcategory(models.Model):
    subcategory_name = models.CharField(max_length=30)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.subcategory_name

class Product(models.Model):
    subcategory =models.ForeignKey(Subcategory, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100)
    price = models.PositiveSmallIntegerField()
    article_number = models.PositiveSmallIntegerField(unique=True, verbose_name='Артикул')
    description =models.TextField()
    product_type = models.BooleanField()
    video = models.FileField(upload_to='product_videos', null=True, blank=True)
    created_date= models.DateField(auto_now_add=True)

    def __str__(self):
        return self.product_name

class ProductImage(models.Model):
        image = models.ImageField(upload_to='product_images')
        product =models.ForeignKey(Product, on_delete=models.CASCADE)
        def __str__(self):
            return f'{self.product}, {self.image}'


class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    stars = models.PositiveSmallIntegerField(choices=[(i,str(i)) for i in range(1,6)])
    comment = models.TextField()
    create_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, {self.product}, {self.stars}'

class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

class CartItem(models.Model):
     cart = models.ForeignKey(Cart,on_delete=models.CASCADE)
     product = models.ForeignKey(Product, on_delete=models.CASCADE)
     quantity = models.PositiveSmallIntegerField(default=1)
