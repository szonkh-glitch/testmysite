from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Category(models.Model):
    category_name = models.CharField(max_length=30, unique=True)
    def __str__(self):
        return self.category_name

class Product(models.Model):
    product_name = models.CharField(max_length=100)
    product_price = models.PositiveIntegerField()
    phone_number = PhoneNumberField()
    description = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    product_type = models.BooleanField()
    image = models.ImageField(null=True, blank=True)

    def __str__(self):
        return self.product_name