from django.contrib import admin
from .models import Mechanic, Service, Vehicle, Booking

admin.site.register(Mechanic)
admin.site.register(Service)
admin.site.register(Vehicle)
admin.site.register(Booking)
