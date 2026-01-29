from django import forms
from django.utils import timezone
from datetime import datetime, time as dt_time
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["name", "email", "service", "reason", "desired_datetime"]
        widgets = {
            "desired_datetime": forms.DateTimeInput(attrs={
                "type": "datetime-local",
                "class": "form-control"
            }),
            "reason": forms.Textarea(attrs={
                "rows": 4,
                "class": "form-control",
                "placeholder": "Please provide details about your appointment request..."
            }),
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Your full name"
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "your.email@example.com"
            }),
            "service": forms.Select(attrs={
                "class": "form-control"
            })
        }

    def clean_desired_datetime(self):
        dt = self.cleaned_data["desired_datetime"]
        now = timezone.now()

        # Pas dans le passé
        if dt < now:
            raise forms.ValidationError("Appointment time cannot be in the past.")

        # Pas le weekend
        if dt.weekday() in (5, 6):  # 5=Samedi, 6=Dimanche
            raise forms.ValidationError("Appointments are not available on weekends.")

        # Heures de bureau (9h-17h)
        hour = dt.hour
        if hour < 9 or hour >= 17:
            raise forms.ValidationError("Appointments are only available between 9 AM and 5 PM.")

        # Pas dans les 2 heures
        if dt < now + timezone.timedelta(hours=2):
            raise forms.ValidationError("Appointments must be scheduled at least 2 hours in advance.")

        return dt

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise forms.ValidationError("Email is required.")

        # Validation basique d'email
        if '@' not in email or '.' not in email.split('@')[-1]:
            raise forms.ValidationError("Please enter a valid email address.")

        return email