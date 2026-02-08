from django.contrib import admin
from django.urls import path
from . import views

app_name='customer'

urlpatterns = [
    path('vendor_search',views.vendor_search,name='vendor_search'),
    path('view_products/<int:id>',views.view_products,name='view_products'),
    path('viewbookings',views.viewbookings,name='viewbookings'),
    path('registercomplaint/<int:id>',views.registercomplaint,name='registercomplaint'),
    path('feedback/<int:id>',views.feedback,name='feedback'),
    path('viewmycomplaints',views.viewmycomplaints,name='viewmycomplaints')
    
]