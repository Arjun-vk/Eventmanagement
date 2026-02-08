from django.contrib import admin
from django.urls import path
from . import views

app_name='booking'


urlpatterns = [
    path('create/<int:product_id>/', views.createbooking, name='createbooking'),
    path('payment/', views.payment_page, name='payment'),
    path('payment-success/', views.payment_success, name='payment_success'),
]