from django.contrib import admin
from .models import Patient, MedicalHistory


class MedicalHistoryInline(admin.TabularInline):
    model = MedicalHistory
    extra = 0


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("patient_id", "first_name", "last_name", "email", "phone", "blood_group", "is_active")
    list_filter = ("gender", "blood_group", "is_active")
    search_fields = ("patient_id", "first_name", "last_name", "email")
    inlines = [MedicalHistoryInline]


@admin.register(MedicalHistory)
class MedicalHistoryAdmin(admin.ModelAdmin):
    list_display = ("patient", "diagnosis", "date_recorded")
    list_filter = ("date_recorded",)
