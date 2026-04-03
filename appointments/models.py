from django.db import models
from django.utils import timezone
from patients.models import Patient
from doctors.models import Doctor


class Appointment(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("CONFIRMED", "Confirmed"),
        ("CANCELLED", "Cancelled"),
        ("COMPLETED", "Completed"),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="appointments")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="appointments")
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="PENDING")
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ["doctor", "appointment_date", "appointment_time"]
        ordering = ["-appointment_date", "-appointment_time"]

    def __str__(self):
        return f"{self.patient} → {self.doctor} on {self.appointment_date}"

    STATUS_COLORS = {
        "PENDING": "warning",
        "CONFIRMED": "info",
        "COMPLETED": "success",
        "CANCELLED": "danger",
    }

    def get_status_color(self):
        return self.STATUS_COLORS.get(self.status, "secondary")
