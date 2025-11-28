from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from .forms import BookingForm
from .models import Mechanic, Booking, Vehicle
from django.contrib.auth.models import User

# Home page
def home(request):
    mechanics = Mechanic.objects.all()  # fetch all mechanics
    return render(request, "motorfix_app/home.html", {"mechanics": mechanics})

# Services page
def services(request):
    return render(request, "motorfix_app/services.html")

# About page
def about(request):
    return render(request, "motorfix_app/about.html")

# Contact page
def contact(request):
    return render(request, "motorfix_app/contact.html")

# Book a service
def book_service(request, mechanic_id=None):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()  # Save booking to DB
            return redirect('booking_success', booking_id=booking.id)  # Redirect to success page
    else:
        form = BookingForm()
        if mechanic_id:
            try:
                mechanic = Mechanic.objects.get(id=mechanic_id)
                form.fields['mechanic'].initial = mechanic
            except Mechanic.DoesNotExist:
                pass

    # Get distinct vehicle makes for dropdown (if you want dynamic makes)
    vehicles = Vehicle.objects.values('make').distinct()
    return render(request, "motorfix_app/book_service.html", {"form": form, "vehicles": vehicles})

# Booking success page
def booking_success(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, "motorfix_app/booking_success.html", {"booking": booking})

# Manage bookings (for admin or staff)
def manage_bookings(request):
    bookings = Booking.objects.all()
    return render(request, "motorfix_app/manage_bookings.html", {"bookings": bookings})

# View users (for admin)
def view_users(request):
    users = User.objects.all()
    return render(request, "motorfix_app/view_users.html", {"users": users})

# AJAX: Get vehicle models for a given make
def get_vehicle_models(request):
    make = request.GET.get('make')
    models_list = list(Vehicle.objects.filter(make=make).values('id', 'model'))
    return JsonResponse(models_list, safe=False)

# AJAX: Get available mechanics for selected date
def get_available_mechanics(request):
    date = request.GET.get('date')
    booked_mechanics = Booking.objects.filter(date=date).values_list('mechanic_id', flat=True)
    available_mechanics = Mechanic.objects.exclude(id__in=booked_mechanics).values('id', 'name')
    return JsonResponse(list(available_mechanics), safe=False)
