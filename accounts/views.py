from django.shortcuts import render, redirect
from django.views.generic import TemplateView, CreateView
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView as DjangoLoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.utils import timezone

from .forms import CustomAuthenticationForm, PatientRegisterForm, DoctorRegisterForm
from .models import CustomUser
from patients.models import Patient
from doctors.models import Doctor


class CustomLoginView(DjangoLoginView):
    template_name = "accounts/login.html"
    authentication_form = CustomAuthenticationForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("accounts:dashboard")


class PatientRegisterView(CreateView):
    template_name = "accounts/patient_register.html"
    form_class = PatientRegisterForm
    success_url = reverse_lazy("accounts:dashboard")

    def form_valid(self, form):
        user = form.save(commit=False)
        user.user_type = "PATIENT"
        user.save()
        # Build patient_id
        patient_id = f"PAT-{user.id:04d}"
        Patient.objects.create(
            user=user,
            patient_id=patient_id,
            first_name=form.cleaned_data["first_name"],
            last_name=form.cleaned_data["last_name"],
            email=form.cleaned_data["email"],
            phone=form.cleaned_data["phone"],
            date_of_birth=form.cleaned_data["date_of_birth"],
            gender=form.cleaned_data["gender"],
            blood_group=form.cleaned_data["blood_group"],
            address=form.cleaned_data["address"],
            emergency_contact=form.cleaned_data["emergency_contact"],
        )
        login(self.request, user)
        return redirect(self.success_url)


class DoctorRegisterView(CreateView):
    template_name = "accounts/doctor_register.html"
    form_class = DoctorRegisterForm
    success_url = reverse_lazy("accounts:dashboard")

    def form_valid(self, form):
        user = form.save(commit=False)
        user.user_type = "DOCTOR"
        user.save()
        doctor_id = f"DOC-{user.id:04d}"
        Doctor.objects.create(
            user=user,
            doctor_id=doctor_id,
            first_name=form.cleaned_data["first_name"],
            last_name=form.cleaned_data["last_name"],
            email=form.cleaned_data["email"],
            phone=form.cleaned_data["phone"],
            speciality=form.cleaned_data["speciality"],
            consultation_fee=form.cleaned_data["consultation_fee"],
            bio=form.cleaned_data.get("bio", ""),
            experience_years=form.cleaned_data.get("experience_years", 0),
        )
        login(self.request, user)
        return redirect(self.success_url)


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "dashboard/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        today = timezone.now().date()

        # Global stats for admin view
        from patients.models import Patient
        from doctors.models import Doctor
        from appointments.models import Appointment
        from billing.models import Bill

        context["total_patients"] = Patient.objects.count()
        context["total_doctors"] = Doctor.objects.count()
        context["today_appointments"] = Appointment.objects.filter(appointment_date=today).count()
        context["pending_bills"] = Bill.objects.filter(status="PENDING").count()
        context["recent_appointments"] = Appointment.objects.select_related("patient", "doctor").order_by("-created_at")[:5]
        context["recent_patients"] = Patient.objects.order_by("-date_registered")[:5]

        if hasattr(user, "patient"):
            context["my_appointments"] = user.patient.appointments.order_by("-appointment_date")[:5]
            context["my_bills"] = user.patient.bills.order_by("-created_at")[:5]
            context["my_prescriptions"] = user.patient.prescriptions.order_by("-prescription_date")[:5]

        if hasattr(user, "doctor"):
            context["doctor_appointments"] = user.doctor.appointments.filter(appointment_date=today)
            context["upcoming_appointments"] = user.doctor.appointments.filter(
                appointment_date__gte=today, status="CONFIRMED"
            ).order_by("appointment_date")[:5]

        return context


class CustomLogoutView(LoginRequiredMixin, TemplateView):
    def get(self, request, *args, **kwargs):
        logout(request)
        return redirect("/")
