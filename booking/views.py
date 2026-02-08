from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Booking
from accounts.models import Customer, Vendor
from vendor.models import Product
from django.db import IntegrityError


def createbooking(request, product_id):
    if request.method == 'POST':
        try:
            customer = Customer.objects.get(id=request.session['user_id'])
        except:
            return HttpResponse("Customer not logged in")

        product = get_object_or_404(Product, id=product_id)
        event_date = request.POST.get('event_date')

        if not event_date:
            return HttpResponse("Event date is required")

        # ❌ DO NOT CREATE BOOKING HERE
        # ✔ Store data temporarily in session
        request.session['booking_data'] = {
            'customer_id': customer.id,
            'product_id': product.id,
            'vendor_id': product.VENDOR.id,
            'event_date': event_date
        }

        return redirect('booking:payment')


def payment_page(request):
    data = request.session.get('booking_data')

    if not data:
        return redirect('customer:home')

    product = Product.objects.get(id=data['product_id'])

    return render(request, 'customer/payment.html', {
        'product': product,
        'event_date': data['event_date']
    })


def payment_success(request):
    data = request.session.get('booking_data')

    if not data:
        return redirect('customer:home')

    try:
        booking = Booking.objects.create(
            CUSTOMER=Customer.objects.get(id=data['customer_id']),
            PRODUCT=Product.objects.get(id=data['product_id']),
            VENDOR=Vendor.objects.get(id=data['vendor_id']),
            event_date=data['event_date'],
            status='CONFIRMED'
        )
    except IntegrityError:
        return render(request, 'customer/bookingfailed.html')

    # clear session after success
    del request.session['booking_data']

    return render(request, 'customer/paymentsuccess.html', {
        'booking': booking
    })


