from django.db import models

# Create your models here.
class ProductItem(models.Model):
    PRODUCT_TYPE = [
        ('E', 'ELECTRONIC'),
        ('C', 'CLOTHES'),
        ('H', 'HOUSEHOLD'),
    ]

    name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='image/')
    description = models.TextField(default='')
    type = models.CharField(max_length=1, choices=PRODUCT_TYPE)

    def __str__(self):
        return self.name
