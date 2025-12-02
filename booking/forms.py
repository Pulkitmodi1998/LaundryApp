from django import forms
from .models import Booking

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            'full_name', 'email', 'phone',
            'service', 'pickup_date', 'pickup_time',
            'address', 'notes'
        ]
        labels = {
            'phone': 'Mobile Number (UK, e.g. +44...)',
            'pickup_date': 'Preferred Collection Date',
            'pickup_time': 'Preferred Time',
        }
        widgets = {
            'pickup_date': forms.DateInput(attrs={'type': 'date'}),
            'pickup_time': forms.TimeInput(attrs={'type': 'time'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
            'address': forms.Textarea(attrs={'rows': 3}),
        }
