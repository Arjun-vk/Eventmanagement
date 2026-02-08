from django.db import models
from accounts.models import *
from booking.models import *
# Create your models here.


class Complaint(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('rejected', 'Rejected'),
    )
    CUSTOMER =models.ForeignKey(Customer,on_delete=models.CASCADE)
    VENDOR =models.ForeignKey(Vendor,on_delete=models.CASCADE)
    BOOKING =models.OneToOneField(Booking,on_delete=models.CASCADE,related_name='complaint')
    created_at = models.DateTimeField(auto_now_add=True)
    description =models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return self.description
    

class Feedback(models.Model):
    CUSTOMER =models.ForeignKey(Customer,on_delete=models.CASCADE)
    VENDOR =models.ForeignKey(Vendor,on_delete=models.CASCADE)
    BOOKINGS =models.OneToOneField(Booking,on_delete=models.CASCADE,related_name='feedback')    
    rating = models.PositiveIntegerField(default=1)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.comment
    


    
    