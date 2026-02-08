from django.shortcuts import render,redirect
from accounts.models import *
from vendor.models import *
from booking.models import *
from customer.models import *
# Create your views here.

def manageuser(request):
    q1 =Customer.objects.all()
    return render(request,'admin/manageuser.html',{'data':q1})

def userdelete(request,id):
    q1=Customer.objects.get(id=id)
    q1.delete()
    return redirect('adminpanel:manageuser')

def managevendor(request):
    q1=Vendor.objects.all()
    return render(request,'admin/managevendor.html',{'data':q1})

def vendordelete(request,id):
    q1=Vendor.objects.get(id=id)
    q1.delete()
    return redirect('adminpanel:managevendor')

def showbookings(request):
    q1 = Booking.objects.select_related(
        'CUSTOMER', 'VENDOR', 'PRODUCT'
    ).all()
    return render(request, 'admin/showbookings.html', {'data': q1})

def viewproducts(request,id):
    q1=Product.objects.filter(VENDOR_id=id)
    return render (request,'admin/viewproducts.html',{'data':q1})

def viewcomplaints(request):
    q1= Complaint.objects.all()
    return render (request,'admin/viewcomplaints.html',{'data':q1})

def update_complaint_status(request,id):
    q1=Complaint.objects.get(id=id)

    if request.method == 'POST':
        q1.status = request.POST['status']
        q1.save()
        return redirect('adminpanel:viewcomplaints')