from django.db import models

# Create your models here.

class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=128)
    user_type=models.CharField(max_length=50)

    def __str__(self):
        return self.username
    

class Customer(models.Model):
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE,related_name='customer')
    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=10)
    email=models.EmailField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Service(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name
    
class Vendor(models.Model):
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
    SERVICE = models.ForeignKey(Service, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=150)
    owner_name = models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=100)
    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6
    )
    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.company_name
