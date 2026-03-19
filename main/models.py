from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('fruits', 'Fruits'),
        ('vegetables', 'Vegetables'),
        ('electronics', 'Electronics'),
        ('fashion', 'Fashion'),
    ]

    slug = models.SlugField(max_length=100, unique=True)
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    image = models.CharField(max_length=255, default='/static/img/fruite-item-5.jpg')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
