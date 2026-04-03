from django.db import models
from accounts.models import CustomUser


class Doctor(models.Model):
    SPECIALITY_CHOICES = [
        ("GENERAL", "General Physician"),
        ("CARDIOLOGY", "Cardiology"),
        ("NEUROLOGY", "Neurology"),
        ("ORTHOPEDICS", "Orthopedics"),
        ("PEDIATRICS", "Pediatrics"),
        ("GYNECOLOGY", "Gynecology"),
        ("DERMATOLOGY", "Dermatology"),
        ("ENT", "ENT Specialist"),
        ("OPHTHALMOLOGY", "Ophthalmology"),
        ("PSYCHIATRY", "Psychiatry"),
    ]

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="doctor")
    doctor_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    speciality = models.CharField(max_length=20, choices=SPECIALITY_CHOICES)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2)
    available_days = models.JSONField(default=list)
    available_time_slots = models.JSONField(default=list)
    photo = models.ImageField(upload_to="doctor_images/", blank=True, null=True)
    bio = models.TextField(blank=True)
    experience_years = models.PositiveIntegerField(default=0)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name} — {self.get_speciality_display()}"

    def get_full_name(self):
        return f"Dr. {self.first_name} {self.last_name}"
