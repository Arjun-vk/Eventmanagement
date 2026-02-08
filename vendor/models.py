from django.db import models
from accounts.models import *
# Create your models here.

class Product(models.Model):
    VENDOR = models.ForeignKey(Vendor, on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    image = models.ImageField(upload_to='product/')
    rate = models.DecimalField(max_digits=10, decimal_places=2)
    availability = models.BooleanField(default=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name