from django.views.generic import ListView, CreateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Prescription
from .forms import PrescriptionForm


class PrescriptionListView(LoginRequiredMixin, ListView):
    model = Prescription
    template_name = "prescriptions/prescription_list.html"
    context_object_name = "prescriptions"

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, "patient"):
            return user.patient.prescriptions.select_related("doctor").order_by("-prescription_date")
        elif hasattr(user, "doctor"):
            return user.doctor.prescriptions.select_related("patient").order_by("-prescription_date")
        return Prescription.objects.all().select_related("patient", "doctor").order_by("-prescription_date")


class PrescriptionCreateView(LoginRequiredMixin, CreateView):
    model = Prescription
    form_class = PrescriptionForm
    template_name = "prescriptions/prescription_form.html"
    success_url = reverse_lazy("prescriptions:list")


class PrescriptionDetailView(LoginRequiredMixin, DetailView):
    model = Prescription
    template_name = "prescriptions/prescription_detail.html"
    context_object_name = "prescription"
