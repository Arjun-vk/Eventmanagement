from django.shortcuts import render,redirect
from django.http import  HttpResponse
from . models import *
from accounts.models import *
from vendor.models import *
from booking.models import *
from django.utils import timezone
from django.contrib import messages
# Create your views here.

def vendor_search(request):
    vendors=Vendor.objects.all()
    services=Service.objects.all()

    service_id =request.GET.get('service')
    city =request.GET.get('city')

    if service_id:
        vendors = vendors.filter(SERVICE_id=service_id)

    if city:
        vendors = vendors.filter(city__icontains=city)


    combine={
        'vendors': vendors,
        'services': services
    }
    
    return render(request, 'customer/vendorsearch.html', combine)


def view_products(request,id):
    q1 =Product.objects.filter(VENDOR_id=id)
    return render(request,'customer/viewproduct.html',{'data':q1})

def viewbookings(request):

    # 🔐 Check login
    if "user_id" not in request.session:
        return redirect('/login')

    # ✅ Get logged-in customer
    customer_id = request.session["user_id"]
    customer = Customer.objects.get(id=customer_id)

    # ✅ Get bookings of this customer
    q1 = Booking.objects.filter(CUSTOMER=customer).select_related(
        'VENDOR', 'PRODUCT'
    )

    return render(request, 'customer/viewbookings.html', {
        'data': q1
    })


def registercomplaint(request, id):
    q1 = Booking.objects.get(id=id)

    # 🔐 Check login/ownership
    if q1.CUSTOMER.id != request.session.get("user_id"):
        return HttpResponse("Unauthorized", status=403)
    
    # ⚠️ Check if complaint exists and trigger browser alert
    if Complaint.objects.filter(BOOKING=q1).exists():
        return HttpResponse('''
            <script type="text/javascript">
                alert("Complaint already registered for this booking.");
                window.location.href = "/customer/viewbookings";
            </script>
        ''')
    
    # ✅ Process new complaint
    if request.method == 'POST':
        Complaint.objects.create(
            CUSTOMER=q1.CUSTOMER,
            VENDOR=q1.VENDOR,
            BOOKING=q1,
            description=request.POST['description']
        )
        return redirect('customer:viewbookings')

    return render(request, 'customer/registercomplaint.html', {'data': q1})

def feedback(request,id):
    q1 =Booking.objects.get(id=id)

    if q1.CUSTOMER.id != request.session["user_id"]:
        return HttpResponse("Unauthorized", status=403)
    
    if Feedback.objects.filter(BOOKINGS=q1).exists():
        return HttpResponse('''
            <script type="text/javascript">
                alert("Feedback already registered for this booking.");
                window.location.href = "/customer/viewbookings";
            </script>
        ''')
    
    if q1.event_date > timezone.now().date():
        return HttpResponse('''
            <script type="text/javascript">
                alert("You can submit feedback only after the event date");
                window.location.href = "/customer/viewbookings";
            </script>
        ''')
    
    if request.method == 'POST':
        Rating =request.POST['rating']
        Comment =request.POST['comment']

        Feedback.objects.create(CUSTOMER=q1.CUSTOMER,VENDOR=q1.VENDOR,BOOKINGS=q1,rating=Rating,comment=Comment)
        return redirect('customer:viewbookings')
    return render(request,'customer/feedback.html',{'data':q1})


def viewmycomplaints(request):
    q1 =Complaint.objects.filter(VENDOR_id=request.session["user_id"])
    return render(request,'customer/viewmycomplaints.html',{'data':q1})