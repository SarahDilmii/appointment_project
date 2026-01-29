from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "desired_datetime", "status", "user", "created_at")
    list_filter = ("status", "desired_datetime", "created_at")
    search_fields = ("name", "email", "reason", "user__username")
    ordering = ("-created_at",)
    list_editable = ("status",)  # ✅ changer status مباشرة من الجدول
