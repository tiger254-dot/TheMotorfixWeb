from django import forms
from .models import Booking, Mechanic, VEHICLE_TYPE_CHOICES

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            'name',
            'email',
            'phone',
            'vehicle_make',
            'vehicle_model',
            'vehicle_type',
            'service',
            'mechanic',
            'date'
        ]
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'vehicle_type': forms.Select(choices=VEHICLE_TYPE_CHOICES),
        }

    mechanic = forms.ModelChoiceField(
        queryset=Mechanic.objects.all(),
        required=False,
        empty_label="Select a mechanic (optional)"
    )
