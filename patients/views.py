from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Patient, MedicalHistory
from django import forms


class PatientListView(LoginRequiredMixin, ListView):
    model = Patient
    template_name = "patients/patient_list.html"
    context_object_name = "patients"
    paginate_by = 10


class PatientDetailView(LoginRequiredMixin, DetailView):
    model = Patient
    template_name = "patients/patient_detail.html"
    context_object_name = "patient"
    slug_field = "patient_id"
    slug_url_kwarg = "patient_id"


class MedicalHistoryCreateView(LoginRequiredMixin, CreateView):
    model = MedicalHistory
    template_name = "patients/medical_history_form.html"
    fields = ["diagnosis", "treatment", "allergies", "chronic_conditions"]

    def get_success_url(self):
        return reverse_lazy("patients:detail", kwargs={"patient_id": self.kwargs["patient_id"]})

    def form_valid(self, form):
        patient = Patient.objects.get(patient_id=self.kwargs["patient_id"])
        form.instance.patient = patient
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["patient"] = Patient.objects.get(patient_id=self.kwargs["patient_id"])
        # Apply Bootstrap classes
        for field in context["form"].fields.values():
            field.widget.attrs.update({"class": "form-control"})
        return context
