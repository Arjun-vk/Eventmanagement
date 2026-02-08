from django.shortcuts import render,redirect
from accounts.models import Vendor
from booking.models import *
from django.http import  HttpResponse
from . models import *
from customer.models import *
# Create your views here.


def vendor_profile(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect('/login')

    vendor = Vendor.objects.get(id=user_id)
    return render(request, 'vendor/Vendorhome.html', {'data': vendor})


def vendoredit(request,id):
    q1=Vendor.objects.get(id=id)
    if request.method=='POST':
        Cname=request.POST['company_name']
        Owner=request.POST['owner_name']
        Email=request.POST['email']
        Phone=request.POST['phone']
        Address=request.POST['address']
        q1.company_name =Cname
        q1.owner_name =Owner
        q1.email =Email
        q1.phone =Phone
        q1.address =Address
        q1.save()
        return redirect('vendor:home')
    return render(request,'vendor/vendoredit.html',{'data':q1})


def addproduct(request):
    if request.method == 'POST':
        Pname =request.POST['name']
        Image =request.FILES.get('image')
        Rate =request.POST['rate']
        Availability =request.POST['availability']
        Desc =request.POST['description']
        q1 =Product.objects.create(name=Pname,image=Image,rate=Rate,availability=Availability,description=Desc,VENDOR_id=request.session["user_id"])
        q1.save()
        return redirect('/')
    return render(request,'vendor/addproduct.html')

def myproducts(request):
    q1=Product.objects.filter(VENDOR_id=request.session["user_id"])
    return render(request,'vendor/myproduct.html',{'data':q1})
        
def editproduct(request,id):
    q1=Product.objects.get(id=id)
    if request.method == 'POST':
        q1.name = request.POST['name']
        q1.description = request.POST['description']
        q1.rate = request.POST['rate']
        q1.availability = request.POST['availability']

        if request.FILES.get('image'):
            q1.image = request.FILES['image']

        q1.save()
        return redirect('vendor:myproducts')
    return render(request,'vendor/editproduct.html',{'data':q1})

def deleteproduct(request,id):
    q1=Product.objects.get(id=id)
    q1.delete()
    return redirect('vendor:myproducts')


def vendor_booking(request):
    vendor = Vendor.objects.filter(id=request.session.get('user_id')).first()
    if not vendor:
        return redirect('vendor_login')

    bookings = Booking.objects.filter(
        VENDOR=vendor
    )

    return render(
        request,
        'vendor/viewbooking.html',
        {'bookings': bookings}
    )


def viewfeedback(request):
    q1= Feedback.objects.filter(VENDOR_id=request.session["user_id"])
    return render(request,'vendor/viewfeedback.html',{'data':q1})
