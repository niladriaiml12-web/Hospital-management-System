from django.db import models
from patients.models import Patient


class Bill(models.Model):
    BILL_TYPE_CHOICES = [
        ("CONSULTATION", "Consultation"),
        ("MEDICINE", "Medicine"),
        ("TESTS", "Diagnostic Tests"),
        ("OTHER", "Other"),
    ]

    PAYMENT_STATUS_CHOICES = [
        ("PAID", "Paid"),
        ("PENDING", "Pending"),
        ("PARTIAL", "Partial"),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="bills")
    appointment = models.ForeignKey(
        "appointments.Appointment",
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="bills",
    )
    bill_number = models.CharField(max_length=20, unique=True)
    bill_type = models.CharField(max_length=20, choices=BILL_TYPE_CHOICES)
    description = models.TextField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, editable=False, default=0)
    status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default="PENDING")
    payment_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        self.total_amount = self.amount + self.tax_amount
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Bill {self.bill_number} — {self.patient}"

    STATUS_COLORS = {
        "PAID": "success",
        "PENDING": "warning",
        "PARTIAL": "info",
    }

    def get_status_color(self):
        return self.STATUS_COLORS.get(self.status, "secondary")
