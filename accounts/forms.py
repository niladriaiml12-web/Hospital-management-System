from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser
from patients.models import Patient
from doctors.models import Doctor


class CustomAuthenticationForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Username"})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Password"})
    )


class PatientRegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={"class": "form-control"}))
    last_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={"class": "form-control"}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={"class": "form-control"}))
    phone = forms.CharField(max_length=15, widget=forms.TextInput(attrs={"class": "form-control"}))
    date_of_birth = forms.DateField(widget=forms.DateInput(attrs={"class": "form-control", "type": "date"}))
    gender = forms.ChoiceField(
        choices=Patient.GENDER_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    blood_group = forms.ChoiceField(
        choices=Patient.BLOOD_GROUP_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    address = forms.CharField(widget=forms.Textarea(attrs={"class": "form-control", "rows": 2}))
    emergency_contact = forms.CharField(max_length=15, widget=forms.TextInput(attrs={"class": "form-control"}))

    class Meta:
        model = CustomUser
        fields = (
            "username", "first_name", "last_name", "email", "phone",
            "date_of_birth", "gender", "blood_group", "address",
            "emergency_contact", "password1", "password2",
        )
        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].widget.attrs.update({"class": "form-control"})
        self.fields["password2"].widget.attrs.update({"class": "form-control"})


class DoctorRegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={"class": "form-control"}))
    last_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={"class": "form-control"}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={"class": "form-control"}))
    phone = forms.CharField(max_length=15, widget=forms.TextInput(attrs={"class": "form-control"}))
    speciality = forms.ChoiceField(
        choices=Doctor.SPECIALITY_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    consultation_fee = forms.DecimalField(
        max_digits=10, decimal_places=2,
        widget=forms.NumberInput(attrs={"class": "form-control"}),
    )
    bio = forms.CharField(required=False, widget=forms.Textarea(attrs={"class": "form-control", "rows": 3}))
    experience_years = forms.IntegerField(
        min_value=0, widget=forms.NumberInput(attrs={"class": "form-control"})
    )

    class Meta:
        model = CustomUser
        fields = (
            "username", "first_name", "last_name", "email", "phone",
            "speciality", "consultation_fee", "bio", "experience_years",
            "password1", "password2",
        )
        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].widget.attrs.update({"class": "form-control"})
        self.fields["password2"].widget.attrs.update({"class": "form-control"})
