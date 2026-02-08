from django.contrib import admin
from django.urls import path
from . import views

app_name='vendor'

urlpatterns = [
    path('home/',views.vendor_profile,name='home'),
    path('vendoredit/<int:id>',views.vendoredit,name='vendoredit'),
    path('addproduct',views.addproduct,name='addproduct'),
    path('myproducts',views.myproducts,name='myproducts'),
    path('editproduct/<int:id>', views.editproduct, name='editproduct'),
    path('deleteproduct/<int:id>',views.deleteproduct,name='deleteproduct'),
    path('vendor_booking',views.vendor_booking,name='vendor_booking'),
    path('viewfeedback',views.viewfeedback,name='viewfeedback')
]