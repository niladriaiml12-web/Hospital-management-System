from django.contrib import admin
from .models import Prescription


@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "doctor", "prescription_date", "duration", "is_collected")
    list_filter = ("is_collected", "prescription_date")
    search_fields = ("patient__first_name", "doctor__first_name")
