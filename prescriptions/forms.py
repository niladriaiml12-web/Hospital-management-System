from django import forms
from .models import Prescription


class PrescriptionForm(forms.ModelForm):
    # Simple comma-separated text fields that get converted to JSON
    medicine_names = forms.CharField(
        label="Medicine Names (comma separated)",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Paracetamol, Amoxicillin"}),
    )
    medicine_dosages = forms.CharField(
        label="Dosages (comma separated)",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "500mg, 250mg"}),
    )
    medicine_frequencies = forms.CharField(
        label="Frequencies (comma separated)",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "3x/day, 2x/day"}),
    )

    class Meta:
        model = Prescription
        fields = ["patient", "doctor", "appointment", "prescription_date",
                  "instructions", "duration", "follow_up_date", "is_collected"]
        widgets = {
            "patient": forms.Select(attrs={"class": "form-select"}),
            "doctor": forms.Select(attrs={"class": "form-select"}),
            "appointment": forms.Select(attrs={"class": "form-select"}),
            "prescription_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "instructions": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
            "duration": forms.TextInput(attrs={"class": "form-control", "placeholder": "5 days"}),
            "follow_up_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "is_collected": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }

    def save(self, commit=True):
        instance = super().save(commit=False)
        names = [n.strip() for n in self.cleaned_data.get("medicine_names", "").split(",")]
        dosages = [d.strip() for d in self.cleaned_data.get("medicine_dosages", "").split(",")]
        frequencies = [f.strip() for f in self.cleaned_data.get("medicine_frequencies", "").split(",")]
        instance.medicines = [
            {"name": n, "dosage": dosages[i] if i < len(dosages) else "", "frequency": frequencies[i] if i < len(frequencies) else ""}
            for i, n in enumerate(names) if n
        ]
        if commit:
            instance.save()
        return instance
