from django.contrib import admin
from django.urls import path
from . import views

app_name='adminpanel'

urlpatterns = [
    path('manageuser',views.manageuser,name='manageuser'),
    path('userdelete/<int:id>',views.userdelete,name='userdelete'),
    path('managevendor',views.managevendor,name='managevendor'),
    path('vendordelete/<int:id>',views.vendordelete,name='vendordelete'),
    path('showbookings',views.showbookings,name='showbookings'),
    path('viewproducts/<int:id>',views.viewproducts,name='viewproducts'),
    path('viewcomplaints',views.viewcomplaints,name='viewcomplaints'),
    path('update-complaint-status/<int:id>/', views.update_complaint_status, name='update_complaint_status'),





]