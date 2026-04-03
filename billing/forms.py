from django import forms
from .models import Bill
from patients.models import Patient


class BillForm(forms.ModelForm):
    class Meta:
        model = Bill
        fields = ["patient", "appointment", "bill_type", "description", "amount", "tax_amount", "status", "payment_date"]
        widgets = {
            "patient": forms.Select(attrs={"class": "form-select"}),
            "appointment": forms.Select(attrs={"class": "form-select"}),
            "bill_type": forms.Select(attrs={"class": "form-select"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 2}),
            "amount": forms.NumberInput(attrs={"class": "form-control"}),
            "tax_amount": forms.NumberInput(attrs={"class": "form-control"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "payment_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        }
