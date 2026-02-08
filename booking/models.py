from django.db import models
from accounts.models import *
from vendor.models import Product
# Create your models here.

class Booking(models.Model):
    CUSTOMER =models.ForeignKey(Customer, on_delete=models.CASCADE)
    VENDOR =models.ForeignKey(Vendor, on_delete=models.CASCADE)
    PRODUCT =models.ForeignKey(Product, on_delete=models.CASCADE)
    event_date = models.DateField()
    status = models.CharField(
        max_length=20,
        default='PENDING'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('PRODUCT', 'event_date')

    def __str__(self):
        return f"{self.CUSTOMER} - {self.PRODUCT} - {self.status}"
