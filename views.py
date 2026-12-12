import random
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Guard, Booking

def home(request):
    guards = Guard.objects.all()
    return render(request, "securityapp/home.html", {"guards": guards})

def book_guard(request):
    if request.method == "POST":
        booking = Booking.objects.create(
            customer_name=request.POST.get("customer_name", "").strip(),
            phone=request.POST.get("phone", "").strip(),
            address=request.POST.get("address", "").strip(),
            booking_number=str(random.randint(10000000, 99999999)),
        )
        messages.success(request, f"Booking submitted. Your booking number is {booking.booking_number}.")
        return redirect("home")
    return render(request, "securityapp/book_guard.html")

def check_booking(request):
    booking = None
    if request.method == "POST":
        number = request.POST.get("booking_number", "").strip()
        booking = Booking.objects.filter(booking_number=number).first()
        if booking is None:
            messages.error(request, "Booking number not found.")
    return render(request, "securityapp/check_booking.html", {"booking": booking})

def admin_login(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username"),
            password=request.POST.get("password"),
        )
        if user is not None and user.is_staff:
            login(request, user)
            return redirect("dashboard")
        messages.error(request, "Invalid admin username or password.")
    return render(request, "securityapp/admin_login.html")

@login_required
def admin_logout(request):
    logout(request)
    return redirect("home")

@login_required
def dashboard(request):
    context = {
        "guards": Guard.objects.count(),
        "total_bookings": Booking.objects.count(),
        "pending": Booking.objects.filter(status="Pending").count(),
        "bookings": Booking.objects.order_by("-created_at"),
        "booking_guard_options": Guard.objects.all(),
    }
    return render(request, "securityapp/dashboard.html", context)

@login_required
def guard_list(request):
    return render(request, "securityapp/guard_list.html", {"guards": Guard.objects.all()})

@login_required
def add_guard(request):
    if request.method == "POST":
        Guard.objects.create(
            name=request.POST.get("name", "").strip(),
            phone=request.POST.get("phone", "").strip(),
            address=request.POST.get("address", "").strip(),
            experience=request.POST.get("experience") or 0,
        )
        messages.success(request, "Security guard added successfully.")
        return redirect("guard_list")
    return render(request, "securityapp/add_guard.html")

@login_required
def update_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    if request.method == "POST":
        booking.status = request.POST.get("status", booking.status)
        guard_id = request.POST.get("guard")
        booking.guard = Guard.objects.filter(id=guard_id).first() if guard_id else None
        booking.save()
        messages.success(request, "Booking updated.")
    return redirect("dashboard")
