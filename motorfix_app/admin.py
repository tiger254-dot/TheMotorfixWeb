from django.contrib import admin
from django.utils.html import format_html
from .models import Mechanic, Service, Vehicle, Booking


# ✨ Function to create Edit/Delete action buttons
def action_buttons(obj):
    return format_html(
        '<a class="button" href="{}">Edit</a>&nbsp;'
        '<a class="button" style="color:red;" href="{}/delete/">Delete</a>',
        f"/admin/motorfix_app/{obj.__class__.__name__.lower()}/{obj.id}/change/",
        f"/admin/motorfix_app/{obj.__class__.__name__.lower()}/{obj.id}"
    )

action_buttons.short_description = "Actions"


# -------------------------
#  MECHANIC ADMIN
# -------------------------
@admin.register(Mechanic)
class MechanicAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'specialty', action_buttons)
    search_fields = ('name', 'specialty')
    list_filter = ('specialty',)


# -------------------------
#  SERVICE ADMIN
# -------------------------
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', action_buttons)
    search_fields = ('name',)
    list_filter = ('price',)


# -------------------------
#  VEHICLE ADMIN
# -------------------------
@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('id', 'make', 'model', 'vehicle_type', action_buttons)
    search_fields = ('make', 'model')
    list_filter = ('vehicle_type', 'make')


# -------------------------
#  BOOKING ADMIN
# -------------------------
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'email',
        'phone',
        'vehicle_make',
        'vehicle_model',
        'vehicle_type',
        'service',
        'mechanic',
        'date',
        'status',
        'created_at',
        action_buttons,
    )

    list_filter = ('status', 'date', 'service', 'mechanic', 'vehicle_type')
    search_fields = ('name', 'email', 'phone', 'vehicle_make', 'vehicle_model')
    ordering = ('-created_at',)

    class Media:
        css = {
            'all': ('admin/css/custom_admin.css',)
        }
