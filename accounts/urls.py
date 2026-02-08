from django.contrib import admin
from django.urls import path
from . import views

app_name='accounts'

urlpatterns = [
    path('', views.index, name='index'),
    path('login', views.login, name='login'),
    path('logout', views.logout, name='logout'),
    path('customerregister', views.customerregister, name='customerregister'),
    path('vendorregistration', views.vendorregistration, name='vendorregistration'),
    path('customerhome', views.customerhome, name='customerhome'),
    path('adminhome', views.adminhome, name='adminhome'),
]