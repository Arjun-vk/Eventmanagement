from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.db.models import OuterRef, Subquery, Count
from .models import ChatRoom, Message
from accounts.models import *


# Create your views here.

def vendor_inbox(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("vendor_login")

    rooms = ChatRoom.objects.filter(vendor_id=user_id)

    inbox_data = []
    for room in rooms:
        unread_count = Message.objects.filter(
            room=room,
            sender_type="customer",
            is_read=False
        ).count()

        inbox_data.append({
            "room": room,
            "unread": unread_count
        })

    return render(request, "chat/vendor_inbox.html", {
        "data": inbox_data
    })

def user_inbox(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("customer_login")

    rooms = ChatRoom.objects.filter(customer_id=user_id)

    inbox_data = []
    for room in rooms:
        unread_count = Message.objects.filter(
            room=room,
            sender_type="vendor",
            is_read=False
        ).count()

        inbox_data.append({
            "room": room,
            "unread": unread_count
        })

    return render(request, "chat/customer_inbox.html", {
        "data": inbox_data
    })

def chat_room(request, id):
    user_id = request.session.get("user_id")
    lid = request.session.get("lid")

    if not user_id or not lid:
        return redirect("accounts:login")

    room = get_object_or_404(ChatRoom, id=id)
    messages = Message.objects.filter(room=room).order_by("timestamp")

    login_user = Login.objects.get(id=lid)

    # 🔐 Authorization + role detection
    if login_user.user_type == "customer":
        if room.customer_id != user_id:
            return redirect("chat:user_inbox")

        # mark vendor messages as read
        Message.objects.filter(
            room=room,
            sender_type="vendor",
            is_read=False
        ).update(is_read=True)

        sender = "customer"
        current_role = "customer"

    elif login_user.user_type == "vendor":
        if room.vendor_id != user_id:
            return redirect("chat:vendor_inbox")

        # mark customer messages as read
        Message.objects.filter(
            room=room,
            sender_type="customer",
            is_read=False
        ).update(is_read=True)

        sender = "vendor"
        current_role = "vendor"

    else:
        return redirect("accounts:login")

    # ✉️ Send message
    if request.method == "POST":
        text = request.POST.get("message", "").strip()
        if text:
            Message.objects.create(
                room=room,
                sender_type=sender,
                message=text
            )
        return redirect("chat:chat_room", id=room.id)

    return render(request, "chat/chat_room.html", {
        "room": room,
        "messages": messages,
        "current_role": current_role,   # ✅ THIS FIXES YOUR UI PROBLEM
    })


def start_chat(request, id):
    user_id = request.session.get("user_id")
    lid = request.session.get("lid")

    if not user_id or not lid:
        return redirect("accounts:login")

    login_user = Login.objects.get(id=lid)

    if login_user.user_type != "customer":
        return redirect("accounts:login")

    vendor = get_object_or_404(Vendor, id=id)

    room, created = ChatRoom.objects.get_or_create(
        customer_id=user_id,
        vendor_id=vendor.id
    )

    return redirect("chat:chat_room", id=room.id)