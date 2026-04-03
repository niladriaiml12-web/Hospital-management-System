from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("doctor_id", "first_name", "last_name", "speciality", "consultation_fee", "is_available")
    list_filter = ("speciality", "is_available")
    search_fields = ("doctor_id", "first_name", "last_name")
