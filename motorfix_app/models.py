from django.db import models

# Choices for vehicle type
VEHICLE_TYPE_CHOICES = [
    ('sedan', 'Sedan'),
    ('hatchback', 'Hatchback'),
    ('suv', 'SUV'),
    ('coupe', 'Coupe'),
    ('convertible', 'Convertible'),
    ('pickup', 'Pickup Truck'),
    ('minivan', 'Minivan/MPV'),
]

# Choices for booking status
STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('confirmed', 'Confirmed'),
    ('completed', 'Completed'),
    ('cancelled', 'Cancelled'),
]

class Mechanic(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    specialty = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

# Optional: Keep this for managing vehicle makes/models dynamically
class Vehicle(models.Model):
    make = models.CharField(max_length=50)   # e.g., Toyota
    model = models.CharField(max_length=50)  # e.g., Corolla
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPE_CHOICES, blank=True)

    def __str__(self):
        return f"{self.make} {self.model}"

class Booking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    vehicle_make = models.CharField(max_length=50, blank=True)  # e.g., Toyota, Ford
    vehicle_model = models.CharField(max_length=50)
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPE_CHOICES, blank=True)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    mechanic = models.ForeignKey(Mechanic, on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking by {self.name} for {self.service.name} ({self.vehicle_model})"
