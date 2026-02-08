from django.shortcuts import render,redirect
from django.http import  HttpResponse
from . models import *

# Create your views here.

def index(request):
    return render(request,'account/index.html')

def customerregister(request):
    if request.method=='POST':
        Name=request.POST['name']
        Phone=request.POST['phone']
        Email=request.POST['email']
        Password=request.POST['password']
        q1=Login.objects.create(username=Name,password=Password,user_type='customer')
        q1.save()
        q0=Customer.objects.create(name=Name,phone=Phone,email=Email,LOGIN_id=q1.pk)
        q0.save()
        return redirect('/')
    return render(request,'account/register_user.html')


def vendorregistration(request):
    services = Service.objects.all()

    if request.method == 'POST':
        Cname = request.POST['company_name']
        Name = request.POST['owner_name']
        Email = request.POST['email']
        Phone = request.POST['phone']
        Username = request.POST['username']
        Password = request.POST['password']
        service_id = request.POST['service']
        address = request.POST['address']
        city = request.POST['city']
        latitude = request.POST['latitude']
        longitude = request.POST['longitude']

        # Create login
        login = Login.objects.create(
            username=Username,
            password=Password,
            user_type='vendor'
        )

        # Get selected service
        service_obj = Service.objects.get(id=service_id)

        # Create vendor
        Vendor.objects.create(
            LOGIN=login,
            company_name=Cname,
            owner_name=Name,
            email=Email,
            phone=Phone,
            SERVICE=service_obj,
            address=address,
            city=city,
            latitude=latitude,
            longitude=longitude
        )

        return redirect('/login')

    return render(request, 'account/register_vendor.html', {'services': services})


def login(request): 
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        if Login.objects.filter(username=username, password=password).exists():
            user = Login.objects.get(username=username, password=password)
            request.session["lid"] = user.pk

            if user.user_type == 'admin':
                return redirect('accounts:adminhome')

            elif user.user_type == 'customer':
                customer = Customer.objects.get(LOGIN=user.pk)
                request.session["user_id"] = customer.pk
                return redirect('accounts:customerhome')

            elif user.user_type == 'vendor':
                vendor = Vendor.objects.get(LOGIN=user.pk)
                request.session["user_id"] = vendor.pk
                return redirect('vendor:home')

        else:
            return HttpResponse(
                "<script>alert('Username or password incorrect');window.location='/login'</script>"
            )

    return render(request, "account/login.html")

def logout(request):
    request.session.flush()
    return redirect('/login')

def customerhome(request):
    return render(request,'customer/Customerhome.html')



def adminhome(request):
    return render(request,'admin/adminhome.html')