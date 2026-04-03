from django.db import models
from django.utils import timezone
from patients.models import Patient
from doctors.models import Doctor


class Prescription(models.Model):
    appointment = models.ForeignKey(
        "appointments.Appointment",
        on_delete=models.CASCADE,
        related_name="prescriptions",
        null=True, blank=True,
    )
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="prescriptions")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="prescriptions")
    prescription_date = models.DateField(default=timezone.now)
    medicines = models.JSONField(
        default=list,
        help_text='[{"name": "Med", "dosage": "500mg", "frequency": "3x/day"}]',
    )
    instructions = models.TextField()
    duration = models.CharField(max_length=50)
    follow_up_date = models.DateField(blank=True, null=True)
    is_collected = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-prescription_date"]

    def __str__(self):
        return f"Rx for {self.patient} by {self.doctor} — {self.prescription_date}"
